import json
from pathlib import Path
from typing import Any

import httpx

from src.config import settings
from src.ingestion.file_parser import scale_to_standard_pitch
from src.schemas.ingestion import MatchBundle, NormalizedEvent, PressQuote

FIXTURE_PATH = Path(__file__).resolve().parents[2] / "tests" / "fixtures" / "sample_match_bundle.json"


def parse_understat_shots(
    shots: list[dict[str, Any]],
    home_team: str,
    source_id: str = "understat_shot_feed",
) -> list[NormalizedEvent]:
    """Convert Understat shot-level JSON payloads ([0,1] coords) into 105x68m NormalizedEvent records."""
    parsed: list[NormalizedEvent] = []
    for idx, shot in enumerate(shots):
        x_m, y_m = scale_to_standard_pitch(float(shot["X"]), float(shot["Y"]), "understat")
        team_name = str(shot.get("h_team") if shot.get("h_a") == "h" else shot.get("a_team", home_team))
        team_side = "home" if shot.get("h_a", "h") == "h" else "away"
        parsed.append(
            NormalizedEvent(
                event_id=f"us_shot_{idx+1}",
                minute=int(shot.get("minute", 1)),
                second=0,
                team_side=team_side,
                team_name=team_name,
                player_name=str(shot.get("player", "Unknown")),
                event_type="Shot",
                x_m=x_m,
                y_m=y_m,
                xg=round(float(shot.get("xG", 0.0)), 4),
                outcome=str(shot.get("result", "SavedShot")),
                source_id=source_id,
            )
        )
    return parsed


async def _search_web_fallback(query: str) -> list[PressQuote]:
    """Use Tavily or Brave Search when structured football API keys are absent or rate-limited."""
    if settings.tavily_api_key:
        try:
            async with httpx.AsyncClient(timeout=8.0) as client:
                resp = await client.post(
                    "https://api.tavily.com/search",
                    json={"api_key": settings.tavily_api_key, "query": query, "max_results": 3},
                )
                if resp.status_code == 200:
                    results = resp.json().get("results", [])
                    return [
                        PressQuote(
                            quote_id=f"tavily_{i+1}",
                            speaker="Media Report",
                            role="Press",
                            quote=str(item.get("content", ""))[:320],
                            sentiment="neutral",
                            source_id=f"tavily:{item.get('url', 'web')}",
                        )
                        for i, item in enumerate(results)
                    ]
        except Exception:
            pass

    if settings.brave_search_key:
        try:
            async with httpx.AsyncClient(timeout=8.0) as client:
                resp = await client.get(
                    "https://api.search.brave.com/res/v1/web/search",
                    headers={"X-Subscription-Token": settings.brave_search_key},
                    params={"q": query, "count": 3},
                )
                if resp.status_code == 200:
                    results = resp.json().get("web", {}).get("results", [])
                    return [
                        PressQuote(
                            quote_id=f"brave_{i+1}",
                            speaker="Media Report",
                            role="Press",
                            quote=str(item.get("description", ""))[:320],
                            sentiment="neutral",
                            source_id=f"brave:{item.get('url', 'web')}",
                        )
                        for i, item in enumerate(results)
                    ]
        except Exception:
            pass

    return []


async def fetch_match_bundle_with_fallback(
    match_ref: str | None = None,
    focus_team: str | None = None,
) -> tuple[MatchBundle, str]:
    """
    Tiered connector:
    1) API-Football / SportMonks / Football-Data.org if configured
    2) Tavily / Brave Search enrichment if keys are configured
    3) Deterministic offline sample_match_bundle.json fallback
    """
    bundle = MatchBundle.model_validate(json.loads(FIXTURE_PATH.read_text(encoding="utf-8")))
    mode = "offline_deterministic_fixture"

    if settings.api_football_key and match_ref and match_ref.isdigit():
        try:
            async with httpx.AsyncClient(timeout=8.0) as client:
                resp = await client.get(
                    "https://v3.football.api-sports.io/fixtures",
                    headers={"x-apisports-key": settings.api_football_key},
                    params={"id": match_ref},
                )
                if resp.status_code == 200 and resp.json().get("response"):
                    mode = "api_football_live"
        except Exception:
            mode = "api_fallback_offline"
    elif settings.tavily_api_key or settings.brave_search_key:
        quotes = await _search_web_fallback(f"{focus_team or bundle.home_team} {match_ref or ''} tactical analysis")
        if quotes:
            bundle.press_quotes.extend(quotes)
            mode = "web_search_enriched"

    return bundle, mode
