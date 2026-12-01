import pytest

from src.ingestion.embeddings import compute_deterministic_embedding, cosine_similarity
from src.ingestion.file_parser import (
    parse_events_csv,
    parse_press_transcript,
    scale_to_standard_pitch,
)
from src.ingestion.web_connectors import fetch_match_bundle_with_fallback, parse_understat_shots


def test_coordinate_normalization_to_105x68():
    assert scale_to_standard_pitch(100.0, 50.0, "opta") == (105.0, 34.0)
    assert scale_to_standard_pitch(60.0, 40.0, "statsbomb") == (52.5, 34.0)
    assert scale_to_standard_pitch(0.5, 0.5, "understat") == (52.5, 34.0)


def test_csv_event_ingestion_and_press_transcript():
    csv_data = (
        "minute,second,team_side,team_name,player_name,event_type,x,y,end_x,end_y,xg,xt,is_progressive\n"
        "14,22,home,Northbridge FC,R. Mendoza,Pass,40,50,65,30,,0.045,true\n"
        "28,5,away,Albion Athletic,T. Dunk,Shot,88,48,,,0.19,0.06,false\n"
    )
    events = parse_events_csv(csv_data, source_system="opta", source_id="csv_upload_1")
    assert len(events) == 2
    assert events[0].x_m == 42.0
    assert events[0].y_m == 34.0
    assert events[1].xg == 0.19

    transcript = "Mateo Alvarez: Our buildup shape was disciplined in the half-spaces."
    quotes = parse_press_transcript(transcript, source_id="presser_1")
    assert len(quotes) == 1
    assert quotes[0].speaker == "Mateo Alvarez"
    assert quotes[0].sentiment == "positive"


def test_understat_shot_parser():
    shots = [
        {"minute": "67", "X": "0.88", "Y": "0.60", "xG": "0.42", "player": "S. Saka-Diallo", "h_a": "h", "h_team": "Northbridge FC", "result": "Goal"}
    ]
    parsed = parse_understat_shots(shots, home_team="Northbridge FC")
    assert len(parsed) == 1
    assert parsed[0].x_m == 92.4
    assert parsed[0].xg == 0.42


@pytest.mark.asyncio
async def test_offline_fallback_connector_and_embeddings():
    bundle, mode = await fetch_match_bundle_with_fallback(match_ref="PL-2026-NBFC-ALB-014")
    assert mode == "offline_deterministic_fixture"
    assert bundle.home_team == "Northbridge FC"

    v1 = compute_deterministic_embedding("3-2-5 buildup shape in the right half-space")
    v2 = compute_deterministic_embedding("3-2-5 buildup shape in the half-space")
    assert len(v1) == 1536
    assert cosine_similarity(v1, v2) > 0.75
