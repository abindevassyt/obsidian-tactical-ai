import json
from pathlib import Path
import pytest

from src.agents.brand_strategist import run_brand_strategist
from src.agents.squad_advisor import run_squad_advisor
from src.agents.tactical_analyst import run_tactical_analyst
from src.schemas.common import RiskLevel
from src.schemas.ingestion import MatchBundle

FIXTURE_PATH = Path(__file__).parent / "fixtures" / "sample_match_bundle.json"


@pytest.mark.asyncio
async def test_all_three_agents_against_sample_bundle():
    bundle = MatchBundle.model_validate(json.loads(FIXTURE_PATH.read_text(encoding="utf-8")))

    tactical = await run_tactical_analyst(bundle, focus_team="Northbridge FC")
    assert tactical.focus_team == "Northbridge FC"
    assert tactical.scoreline == "2-1"
    assert float(tactical.factual_metrics.home_xg.value) > 1.0
    assert len(tactical.player_evaluations) >= 11
    assert tactical.manager_audit.manager_name == "Mateo Alvarez"

    squad = await run_squad_advisor(bundle, tactical, transfer_budget_eur=85_000_000.0)
    assert squad.next_match_plan.opponent == "Caledonia United"
    assert len(squad.next_match_plan.starting_xi) == 11
    assert len(squad.squad_gaps) >= 1
    assert len(squad.transfer_targets) >= 3
    assert all(t.estimated_market_value_eur <= 85_000_000.0 for t in squad.transfer_targets)

    brand = await run_brand_strategist(bundle, tactical)
    assert len(brand.club_campaigns) >= 2
    assert len(brand.player_playbooks) >= 4
    larsen = next(p for p in brand.player_playbooks if p.player_name == "V. Larsen")
    assert larsen.timing_sentiment_risk == RiskLevel.HIGH
    saka = next(p for p in brand.player_playbooks if p.player_name == "S. Saka-Diallo")
    assert saka.timing_sentiment_risk == RiskLevel.LOW
