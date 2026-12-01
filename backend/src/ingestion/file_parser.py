import csv
import io
import json
from typing import Any

import polars as pl

from src.schemas.ingestion import (
    MatchBundle,
    NormalizedEvent,
    PressQuote,
)

PITCH_LENGTH_M = 105.0
PITCH_WIDTH_M = 68.0


def scale_to_standard_pitch(
    x: float,
    y: float,
    source_system: str = "metric",
) -> tuple[float, float]:
    """Normalize coordinates from Opta (0-100), StatsBomb (120x80), or Understat (0-1) to 105x68m."""
    sys = source_system.lower()
    if sys == "opta":
        nx = max(0.0, min(105.0, (x / 100.0) * 105.0))
        ny = max(0.0, min(68.0, (y / 100.0) * 68.0))
        return round(nx, 2), round(ny, 2)
    if sys == "statsbomb":
        nx = max(0.0, min(105.0, (x / 120.0) * 105.0))
        ny = max(0.0, min(68.0, (y / 80.0) * 68.0))
        return round(nx, 2), round(ny, 2)
    if sys == "understat":
        nx = max(0.0, min(105.0, x * 105.0))
        ny = max(0.0, min(68.0, y * 68.0))
        return round(nx, 2), round(ny, 2)
    return round(max(0.0, min(105.0, x)), 2), round(max(0.0, min(68.0, y)), 2)


def parse_events_csv(
    csv_text: str,
    source_system: str = "metric",
    source_id: str = "uploaded_csv",
) -> list[NormalizedEvent]:
    """Parse uploaded CSV match event logs into standardized 105x68m NormalizedEvent records."""
    df = pl.read_csv(io.StringIO(csv_text))
    events: list[NormalizedEvent] = []
    for idx, row in enumerate(df.iter_rows(named=True)):
        x_m, y_m = scale_to_standard_pitch(float(row["x"]), float(row["y"]), source_system)
        end_x_m, end_y_m = None, None
        if row.get("end_x") is not None and row.get("end_y") is not None:
            end_x_m, end_y_m = scale_to_standard_pitch(
                float(row["end_x"]), float(row["end_y"]), source_system
            )
        events.append(
            NormalizedEvent(
                event_id=str(row.get("event_id") or f"csv_evt_{idx+1}"),
                minute=int(row["minute"]),
                second=int(row.get("second") or 0),
                team_side=str(row["team_side"]),
                team_name=str(row["team_name"]),
                player_name=str(row["player_name"]),
                event_type=str(row["event_type"]),
                x_m=x_m,
                y_m=y_m,
                end_x_m=end_x_m,
                end_y_m=end_y_m,
                xg=float(row["xg"]) if row.get("xg") not in (None, "") else None,
                xgot=float(row["xgot"]) if row.get("xgot") not in (None, "") else None,
                xt=float(row["xt"]) if row.get("xt") not in (None, "") else None,
                outcome=str(row.get("outcome") or "Complete"),
                is_progressive=bool(row.get("is_progressive", False)),
                source_id=source_id,
            )
        )
    return events


def parse_press_transcript(
    transcript_text: str,
    default_speaker: str = "Manager",
    source_id: str = "press_transcript",
) -> list[PressQuote]:
    """Parse raw post-match press conference transcript lines into structured PressQuote items."""
    quotes: list[PressQuote] = []
    for idx, raw_line in enumerate(transcript_text.splitlines()):
        line = raw_line.strip()
        if not line:
            continue
        speaker = default_speaker
        quote_text = line
        if ":" in line and len(line.split(":", 1)[0]) < 40:
            speaker_part, rest = line.split(":", 1)
            speaker = speaker_part.strip()
            quote_text = rest.strip().strip('"')
        lower = quote_text.lower()
        sentiment = "positive" if any(w in lower for w in ("proud", "compact", "dominant", "disciplined")) else (
            "negative" if any(w in lower for w in ("disappointed", "vulnerable", "sloppy", "frustrated")) else "neutral"
        )
        quotes.append(
            PressQuote(
                quote_id=f"pq_{idx+1}",
                speaker=speaker,
                role="Manager" if "manager" in speaker.lower() or speaker == default_speaker else "Media/Player",
                quote=quote_text,
                sentiment=sentiment,
                source_id=source_id,
            )
        )
    return quotes


def parse_match_bundle_json(raw_json: str | dict[str, Any]) -> MatchBundle:
    """Validate and parse a complete JSON match bundle into MatchBundle."""
    data = json.loads(raw_json) if isinstance(raw_json, str) else raw_json
    return MatchBundle.model_validate(data)
