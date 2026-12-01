import json
from pathlib import Path
import pytest

from src.orchestrator.exporter import export_markdown, export_pdf
from src.orchestrator.graph import build_audit_graph
from src.schemas.ingestion import MatchBundle

FIXTURE_PATH = Path(__file__).parent / "fixtures" / "sample_match_bundle.json"


@pytest.mark.asyncio
async def test_langgraph_sequential_to_parallel_pipeline_and_exports():
    bundle = MatchBundle.model_validate(json.loads(FIXTURE_PATH.read_text(encoding="utf-8")))
    events: list[dict] = []

    async def capture(evt: dict):
        events.append(evt)

    graph = build_audit_graph(on_progress=capture)
    result = await graph.ainvoke(
        {
            "audit_id": "audit-test-001",
            "bundle": bundle,
            "focus_team": "Northbridge FC",
            "transfer_budget_eur": 85_000_000.0,
            "match_analysis": None,
            "squad_advice": None,
            "brand_playbook": None,
            "progress_events": [],
        }
    )

    assert result["match_analysis"] is not None
    assert result["squad_advice"] is not None
    assert result["brand_playbook"] is not None

    nodes_seen = [e["node"] for e in events]
    assert nodes_seen[0] == "tactical_analyst"
    assert "squad_advisor" in nodes_seen
    assert "brand_strategist" in nodes_seen
    assert nodes_seen[-1] == "completed"

    md = export_markdown(result["match_analysis"], result["squad_advice"], result["brand_playbook"])
    assert "Northbridge FC vs Albion Athletic" in md

    pdf_bytes = export_pdf(result["match_analysis"], result["squad_advice"], result["brand_playbook"])
    assert pdf_bytes[:4] == b"%PDF"
