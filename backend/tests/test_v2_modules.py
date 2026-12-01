import json
from pathlib import Path

from src.agents.brand_strategist import run_brand_strategist
from src.agents.squad_advisor import run_squad_advisor
from src.agents.tactical_analyst import run_tactical_analyst
from src.finance.ffp_psr import evaluate_ffp_psr
from src.live_copilot.engine import ingest_live_tick
from src.orchestrator.exporter import export_sponsor_deck_pptx
from src.schemas.common import RiskLevel
from src.schemas.ingestion import MatchBundle
from src.schemas.v2 import FFPScenarioInput, LiveTickRequest, MonteCarloRequest
from src.simulation.monte_carlo import run_monte_carlo_simulation
from src.vision.tracker import analyze_broadcast_clip

FIXTURE_PATH = Path(__file__).parent / "fixtures" / "sample_match_bundle.json"


def test_v2_cv_homography_and_compactness():
    res = analyze_broadcast_clip("northbridge_67min_press.mp4", num_frames=8)
    assert res.frames_processed == 8
    assert res.homography_reprojection_error_m < 0.05
    assert 0.0 < res.avg_vertical_compactness_m < 60.0
    assert len(res.replay_frames) == 8 * 11


def test_v2_monte_carlo_under_500ms_and_ffp_psr():
    sim = run_monte_carlo_simulation(
        MonteCarloRequest(home_xg_mean=1.45, away_xg_mean=1.10, iterations=10000)
    )
    assert sim.iterations == 10000
    assert sim.runtime_ms < 500.0
    assert sim.win_prob_delta > 0.0

    ffp = evaluate_ffp_psr(
        "J. Hato-Vries",
        FFPScenarioInput(
            transfer_fee_eur=34_000_000,
            contract_years=5,
            annual_wage_eur=3_900_000,
            club_annual_revenue_eur=320_000_000,
            current_squad_cost_eur=195_000_000,
        ),
    )
    assert ffp.uefa_70pct_compliant is True
    assert ffp.psr_status == RiskLevel.LOW
    assert "J. Hato-Vries" in ffp.agent_outreach_brief


def test_v2_live_copilot_alerts():
    res30 = ingest_live_tick(LiveTickRequest(match_id="m_live_1", minute=30, home_xt_delta=0.14, away_xt_delta=0.04))
    assert res30["alert"] is not None
    assert "30'" in res30["alert"]["trigger_window"]

    res45 = ingest_live_tick(
        LiveTickRequest(
            match_id="m_live_1",
            minute=45,
            home_xt_delta=0.02,
            away_xt_delta=0.25,
            half_space_overload_zone="left half-space",
        )
    )
    assert res45["alert"] is not None
    assert res45["alert"]["severity"] in {"MEDIUM", "HIGH"}


async def test_v2_pptx_sponsor_deck_export():
    bundle = MatchBundle.model_validate(json.loads(FIXTURE_PATH.read_text(encoding="utf-8")))
    tactical = await run_tactical_analyst(bundle)
    squad = await run_squad_advisor(bundle, tactical)
    brand = await run_brand_strategist(bundle, tactical)
    pptx_bytes = export_sponsor_deck_pptx(tactical, squad, brand)
    assert pptx_bytes[:2] == b"PK"  # Valid ZIP/PPTX container
