from collections import defaultdict

from src.schemas.common import RiskLevel
from src.schemas.v2 import LiveAlert, LiveTickRequest

# Rolling minute-by-minute xT ledger per match_id
_LIVE_TICKS: dict[str, list[LiveTickRequest]] = defaultdict(list)


def ingest_live_tick(req: LiveTickRequest) -> dict:
    """Ingest a minute-by-minute event tick, compute 5-min rolling xT momentum, and emit 30'/45'/65' alerts."""
    _LIVE_TICKS[req.match_id].append(req)
    recent = [t for t in _LIVE_TICKS[req.match_id] if req.minute - 5 <= t.minute <= req.minute]
    rolling_diff = round(sum(t.home_xt_delta - t.away_xt_delta for t in recent), 3)

    alert: LiveAlert | None = None
    window = (
        "30' Tactical Check" if 28 <= req.minute <= 32 else
        "45' Halftime Brief" if 44 <= req.minute <= 47 else
        "65' Substitution Window" if 63 <= req.minute <= 67 else
        None
    )

    if window or abs(rolling_diff) >= 0.18 or req.half_space_overload_zone:
        severity = RiskLevel.HIGH if rolling_diff < -0.10 else (RiskLevel.MEDIUM if req.half_space_overload_zone else RiskLevel.LOW)
        zone = req.half_space_overload_zone or "right half-space"
        bench_alert = (
            f"[{req.minute}'] Momentum shift ({rolling_diff:+.3f} 5-min xT). "
            f"Opponent overload detected in {zone}; instruct DM to screen Zone 14."
            if severity != RiskLevel.LOW
            else f"[{req.minute}'] Positive xT momentum ({rolling_diff:+.3f}); maintain 3-2-5 half-space press."
        )
        media_alert = (
            f"Pause live aggressive brand push until rest-defense stabilizes ({zone})."
            if severity == RiskLevel.HIGH
            else f"Greenlight live social clip highlighting {zone} xT dominance."
        )
        alert = LiveAlert(
            minute=req.minute,
            trigger_window=window or f"{req.minute}' Momentum Spike",
            severity=severity,
            bench_alert=bench_alert,
            media_alert=media_alert,
            rolling_5min_xt_diff=rolling_diff,
        )

    return {
        "match_id": req.match_id,
        "minute": req.minute,
        "rolling_5min_xt_diff": rolling_diff,
        "alert": alert.model_dump() if alert else None,
    }
