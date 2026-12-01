import json
from pathlib import Path
import pytest
from pydantic import ValidationError

from src.schemas.common import CitedMetric, DATA_UNAVAILABLE, RiskLevel
from src.schemas.ingestion import MatchBundle

FIXTURE_PATH = Path(__file__).parent / "fixtures" / "sample_match_bundle.json"


def test_cited_metric_defaults_to_data_unavailable():
    metric = CitedMetric(label="PPDA", source_id="opta_feed_pl_014")
    assert metric.value == DATA_UNAVAILABLE
    assert metric.source_id == "opta_feed_pl_014"


def test_cited_metric_forbids_extra_fields():
    with pytest.raises(ValidationError):
        CitedMetric(label="xG", value=1.42, source_id="understat", extra_field="bad")  # type: ignore[call-arg]


def test_sample_match_bundle_schema_valid():
    raw = json.loads(FIXTURE_PATH.read_text(encoding="utf-8"))
    bundle = MatchBundle.model_validate(raw)
    assert bundle.home_team == "Northbridge FC"
    assert len(bundle.lineups) >= 11
    assert len(bundle.events) >= 10
    assert all(0.0 <= e.x_m <= 105.0 and 0.0 <= e.y_m <= 68.0 for e in bundle.events)
    assert RiskLevel.HIGH.value == "HIGH"
