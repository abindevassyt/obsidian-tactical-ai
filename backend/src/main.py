import asyncio
import json
import uuid
from pathlib import Path
from typing import Any

from fastapi import FastAPI, File, Form, HTTPException, UploadFile, WebSocket, WebSocketDisconnect
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import Response, StreamingResponse
from pydantic import BaseModel, Field

from src.config import settings
from src.finance.ffp_psr import evaluate_ffp_psr
from src.ingestion.file_parser import parse_events_csv, parse_press_transcript
from src.ingestion.web_connectors import fetch_match_bundle_with_fallback
from src.live_copilot.engine import ingest_live_tick
from src.orchestrator.exporter import export_markdown, export_pdf, export_sponsor_deck_pptx
from src.orchestrator.graph import build_audit_graph
from src.schemas.ingestion import MatchBundle
from src.schemas.v2 import (
    FFPScenarioInput,
    LiveTickRequest,
    MonteCarloRequest,
    SandboxEvaluateRequest,
    SandboxEvaluateResponse,
)
from src.simulation.monte_carlo import run_monte_carlo_simulation
from src.vision.tracker import analyze_broadcast_clip

app = FastAPI(title=settings.app_name, version="0.2.0")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# In-memory store for fast real-time audits (paired with PostgreSQL/SQLite persistence)
AUDIT_STORE: dict[str, dict[str, Any]] = {}
AUDIT_SUBSCRIBERS: dict[str, list[asyncio.Queue]] = {}


class AuditRunRequest(BaseModel):
    match_ref: str | None = None
    focus_team: str = "Northbridge FC"
    transfer_budget_eur: float = Field(85_000_000.0, ge=0.0)
    bundle: MatchBundle | None = None


@app.get("/health")
async def health() -> dict[str, str]:
    return {"status": "ok", "service": settings.app_name}


@app.get("/api/fixtures/sample-bundle")
async def get_sample_bundle() -> dict[str, Any]:
    bundle, mode = await fetch_match_bundle_with_fallback()
    return {"mode": mode, "bundle": bundle.model_dump()}


@app.post("/api/ingest/upload")
async def ingest_upload(
    events_file: UploadFile | None = File(default=None),
    press_transcript: str = Form(default=""),
    source_system: str = Form(default="metric"),
) -> dict[str, Any]:
    bundle, _ = await fetch_match_bundle_with_fallback()
    if events_file is not None:
        raw = (await events_file.read()).decode("utf-8")
        if events_file.filename and events_file.filename.endswith(".json"):
            bundle = MatchBundle.model_validate(json.loads(raw))
        else:
            bundle.events = parse_events_csv(raw, source_system=source_system, source_id=events_file.filename or "csv_upload")
    if press_transcript.strip():
        bundle.press_quotes.extend(parse_press_transcript(press_transcript, source_id="uploaded_presser"))
    return {"status": "ingested", "bundle": bundle.model_dump()}


async def _broadcast_progress(audit_id: str, evt: dict[str, Any]) -> None:
    if audit_id in AUDIT_STORE:
        AUDIT_STORE[audit_id]["progress"].append(evt)
    for q in AUDIT_SUBSCRIBERS.get(audit_id, []):
        await q.put(evt)


async def _execute_audit(audit_id: str, req: AuditRunRequest) -> None:
    bundle = req.bundle
    mode = "inline_bundle"
    if bundle is None:
        bundle, mode = await fetch_match_bundle_with_fallback(
            match_ref=req.match_ref,
            focus_team=req.focus_team,
        )

    await _broadcast_progress(
        audit_id,
        {"audit_id": audit_id, "node": "ingestion", "status": "done", "detail": f"Loaded match bundle ({mode})"},
    )

    async def on_progress(evt: dict[str, Any]) -> None:
        await _broadcast_progress(audit_id, evt)

    graph = build_audit_graph(on_progress=on_progress)
    result = await graph.ainvoke(
        {
            "audit_id": audit_id,
            "bundle": bundle,
            "focus_team": req.focus_team,
            "transfer_budget_eur": req.transfer_budget_eur,
            "match_analysis": None,
            "squad_advice": None,
            "brand_playbook": None,
            "progress_events": [],
        }
    )

    AUDIT_STORE[audit_id]["status"] = "completed"
    AUDIT_STORE[audit_id]["match_analysis"] = result["match_analysis"]
    AUDIT_STORE[audit_id]["squad_advice"] = result["squad_advice"]
    AUDIT_STORE[audit_id]["brand_playbook"] = result["brand_playbook"]
    AUDIT_STORE[audit_id]["bundle"] = bundle


@app.post("/api/audit/run")
async def run_audit(req: AuditRunRequest) -> dict[str, Any]:
    audit_id = str(uuid.uuid4())
    AUDIT_STORE[audit_id] = {
        "audit_id": audit_id,
        "status": "running",
        "progress": [],
        "match_analysis": None,
        "squad_advice": None,
        "brand_playbook": None,
    }
    await _execute_audit(audit_id, req)
    return {
        "audit_id": audit_id,
        "status": AUDIT_STORE[audit_id]["status"],
        "match_analysis": AUDIT_STORE[audit_id]["match_analysis"].model_dump(),
        "squad_advice": AUDIT_STORE[audit_id]["squad_advice"].model_dump(),
        "brand_playbook": AUDIT_STORE[audit_id]["brand_playbook"].model_dump(),
        "progress": AUDIT_STORE[audit_id]["progress"],
    }


@app.get("/api/audit/{audit_id}")
async def get_audit(audit_id: str) -> dict[str, Any]:
    record = AUDIT_STORE.get(audit_id)
    if not record:
        raise HTTPException(status_code=404, detail="Audit not found")
    return {
        "audit_id": audit_id,
        "status": record["status"],
        "progress": record["progress"],
        "match_analysis": record["match_analysis"].model_dump() if record["match_analysis"] else None,
        "squad_advice": record["squad_advice"].model_dump() if record["squad_advice"] else None,
        "brand_playbook": record["brand_playbook"].model_dump() if record["brand_playbook"] else None,
    }


@app.get("/api/audit/{audit_id}/stream")
async def stream_audit_sse(audit_id: str):
    if audit_id not in AUDIT_STORE:
        raise HTTPException(status_code=404, detail="Audit not found")

    async def event_gen():
        for evt in AUDIT_STORE[audit_id]["progress"]:
            yield f"data: {json.dumps(evt)}\n\n"

    return StreamingResponse(event_gen(), media_type="text/event-stream")


@app.websocket("/ws/audit/{audit_id}")
async def ws_audit(websocket: WebSocket, audit_id: str):
    await websocket.accept()
    queue: asyncio.Queue = asyncio.Queue()
    AUDIT_SUBSCRIBERS.setdefault(audit_id, []).append(queue)
    try:
        if audit_id in AUDIT_STORE:
            for evt in AUDIT_STORE[audit_id]["progress"]:
                await websocket.send_json(evt)
        while True:
            evt = await queue.get()
            await websocket.send_json(evt)
    except WebSocketDisconnect:
        pass
    finally:
        if audit_id in AUDIT_SUBSCRIBERS and queue in AUDIT_SUBSCRIBERS[audit_id]:
            AUDIT_SUBSCRIBERS[audit_id].remove(queue)


@app.get("/api/audit/{audit_id}/export")
async def export_audit(audit_id: str, format: str = "md"):
    record = AUDIT_STORE.get(audit_id)
    if not record or not record["match_analysis"]:
        raise HTTPException(status_code=404, detail="Completed audit not found")
    tactical = record["match_analysis"]
    squad = record["squad_advice"]
    brand = record["brand_playbook"]

    if format.lower() == "pdf":
        pdf_bytes = export_pdf(tactical, squad, brand)
        return Response(
            content=pdf_bytes,
            media_type="application/pdf",
            headers={"Content-Disposition": f"attachment; filename=audit_{audit_id[:8]}.pdf"},
        )
    if format.lower() == "pptx":
        pptx_bytes = export_sponsor_deck_pptx(tactical, squad, brand)
        return Response(
            content=pptx_bytes,
            media_type="application/vnd.openxmlformats-officedocument.presentationml.presentation",
            headers={"Content-Disposition": f"attachment; filename=sponsor_deck_{audit_id[:8]}.pptx"},
        )
    md_text = export_markdown(tactical, squad, brand)
    return Response(
        content=md_text,
        media_type="text/markdown",
        headers={"Content-Disposition": f"attachment; filename=audit_{audit_id[:8]}.md"},
    )


# --- v2 Advanced Endpoints ---

LIVE_SUBSCRIBERS: dict[str, list[asyncio.Queue]] = {}


class MonteCarloWithFFPRequest(MonteCarloRequest):
    player_name: str = "J. Hato-Vries"
    ffp: FFPScenarioInput | None = None


@app.post("/api/v2/vision/analyze")
async def v2_vision_analyze(clip_name: str = "northbridge_67min_press.mp4"):
    return analyze_broadcast_clip(clip_name=clip_name).model_dump()


@app.post("/api/v2/simulation/monte-carlo")
async def v2_monte_carlo(req: MonteCarloWithFFPRequest):
    sim = run_monte_carlo_simulation(
        MonteCarloRequest(
            home_xg_mean=req.home_xg_mean,
            away_xg_mean=req.away_xg_mean,
            recommended_xg_boost=req.recommended_xg_boost,
            recommended_xga_reduction=req.recommended_xga_reduction,
            iterations=req.iterations,
        )
    )
    if req.ffp is not None:
        sim.ffp_compliance = evaluate_ffp_psr(req.player_name, req.ffp)
    return sim.model_dump()


@app.post("/api/v2/finance/ffp-psr")
async def v2_ffp_psr(player_name: str, scenario: FFPScenarioInput):
    return evaluate_ffp_psr(player_name, scenario).model_dump()


@app.post("/api/v2/live/tick")
async def v2_live_tick(req: LiveTickRequest):
    payload = ingest_live_tick(req)
    for q in LIVE_SUBSCRIBERS.get(req.match_id, []):
        await q.put(payload)
    return payload


@app.websocket("/ws/live/{match_id}")
async def ws_live_match(websocket: WebSocket, match_id: str):
    await websocket.accept()
    q: asyncio.Queue = asyncio.Queue()
    LIVE_SUBSCRIBERS.setdefault(match_id, []).append(q)
    try:
        while True:
            payload = await q.get()
            await websocket.send_json(payload)
    except WebSocketDisconnect:
        pass
    finally:
        if match_id in LIVE_SUBSCRIBERS and q in LIVE_SUBSCRIBERS[match_id]:
            LIVE_SUBSCRIBERS[match_id].remove(q)


@app.post("/api/v2/sandbox/evaluate")
async def v2_sandbox_evaluate(req: SandboxEvaluateRequest) -> SandboxEvaluateResponse:
    if not req.lineup:
        raise HTTPException(status_code=400, detail="Lineup cannot be empty")
    outfield = [s for s in req.lineup if s.role.upper() != "GK"]
    xs = [s.x_m for s in outfield] or [50.0]
    compactness = round(max(xs) - min(xs), 2)
    projected_xt = round(sum(s.xt_contribution for s in req.lineup), 3)
    wage_bill = round(sum(s.weekly_wage_eur for s in req.lineup), 2)
    comm_avg = round(sum(s.commercial_reach_index for s in req.lineup) / len(req.lineup), 1)
    chemistry = round(max(55.0, min(98.0, 92.0 - max(0.0, compactness - 46.0) * 0.8 + projected_xt * 3.0)), 1)
    return SandboxEvaluateResponse(
        projected_xt_per_90=projected_xt,
        vertical_compactness_m=compactness,
        weekly_wage_bill_eur=wage_bill,
        squad_commercial_reach_avg=comm_avg,
        chemistry_index=chemistry,
        tactical_summary=(
            f"{req.club_name} What-If XI projects {projected_xt:.3f} xT/90 with "
            f"{compactness:.1f}m vertical compactness and {comm_avg:.1f} commercial reach."
        ),
    )


@app.get("/api/v2/export/sponsor-deck/{audit_id}")
async def v2_export_sponsor_deck(audit_id: str):
    record = AUDIT_STORE.get(audit_id)
    if not record or not record["match_analysis"]:
        raise HTTPException(status_code=404, detail="Completed audit not found")
    pptx_bytes = export_sponsor_deck_pptx(
        record["match_analysis"],
        record["squad_advice"],
        record["brand_playbook"],
    )
    return Response(
        content=pptx_bytes,
        media_type="application/vnd.openxmlformats-officedocument.presentationml.presentation",
        headers={"Content-Disposition": f"attachment; filename=sponsor_deck_{audit_id[:8]}.pptx"},
    )
