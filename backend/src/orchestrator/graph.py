import operator
from typing import Annotated, Any, Awaitable, Callable, TypedDict

from langgraph.graph import END, START, StateGraph

from src.agents.brand_strategist import run_brand_strategist
from src.agents.squad_advisor import run_squad_advisor
from src.agents.tactical_analyst import run_tactical_analyst
from src.schemas.branding import BrandPlaybookSchema
from src.schemas.ingestion import MatchBundle
from src.schemas.recruitment import SquadAdviceSchema
from src.schemas.tactical import MatchAnalysisSchema


class AuditGraphState(TypedDict):
    audit_id: str
    bundle: MatchBundle
    focus_team: str
    transfer_budget_eur: float
    match_analysis: MatchAnalysisSchema | None
    squad_advice: SquadAdviceSchema | None
    brand_playbook: BrandPlaybookSchema | None
    progress_events: Annotated[list[dict[str, Any]], operator.add]


def build_audit_graph(
    on_progress: Callable[[dict[str, Any]], Awaitable[None]] | None = None,
):
    async def _emit(node: str, status: str, detail: str, audit_id: str) -> dict[str, Any]:
        evt = {"audit_id": audit_id, "node": node, "status": status, "detail": detail}
        if on_progress:
            await on_progress(evt)
        return evt

    async def tactical_analyst_node(state: AuditGraphState) -> dict[str, Any]:
        e1 = await _emit("tactical_analyst", "running", "Evaluating team shape, PPDA, xT, players & manager", state["audit_id"])
        analysis = await run_tactical_analyst(state["bundle"], focus_team=state["focus_team"])
        e2 = await _emit("tactical_analyst", "done", f"Completed MatchAnalysisSchema ({analysis.scoreline})", state["audit_id"])
        return {"match_analysis": analysis, "progress_events": [e1, e2]}

    async def squad_advisor_node(state: AuditGraphState) -> dict[str, Any]:
        e1 = await _emit("squad_advisor", "running", "Building next-match XI, squad gaps & transfer shortlist", state["audit_id"])
        assert state["match_analysis"] is not None
        advice = await run_squad_advisor(
            state["bundle"],
            state["match_analysis"],
            transfer_budget_eur=state["transfer_budget_eur"],
        )
        e2 = await _emit("squad_advisor", "done", f"Ranked {len(advice.transfer_targets)} transfer targets", state["audit_id"])
        return {"squad_advice": advice, "progress_events": [e1, e2]}

    async def brand_strategist_node(state: AuditGraphState) -> dict[str, Any]:
        e1 = await _emit("brand_strategist", "running", "Synthesizing club, player & manager commercial playbooks", state["audit_id"])
        assert state["match_analysis"] is not None
        playbook = await run_brand_strategist(state["bundle"], state["match_analysis"])
        e2 = await _emit("brand_strategist", "done", f"Generated {len(playbook.player_playbooks)} player playbooks", state["audit_id"])
        return {"brand_playbook": playbook, "progress_events": [e1, e2]}

    async def finalize_node(state: AuditGraphState) -> dict[str, Any]:
        e1 = await _emit("completed", "done", "Full tactical, recruitment & commercial audit ready", state["audit_id"])
        return {"progress_events": [e1]}

    graph = StateGraph(AuditGraphState)
    graph.add_node("tactical_analyst", tactical_analyst_node)
    graph.add_node("squad_advisor", squad_advisor_node)
    graph.add_node("brand_strategist", brand_strategist_node)
    graph.add_node("finalize", finalize_node)

    graph.add_edge(START, "tactical_analyst")
    graph.add_edge("tactical_analyst", "squad_advisor")
    graph.add_edge("tactical_analyst", "brand_strategist")
    graph.add_edge("squad_advisor", "finalize")
    graph.add_edge("brand_strategist", "finalize")
    graph.add_edge("finalize", END)

    return graph.compile()
