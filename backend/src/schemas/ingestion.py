from pydantic import BaseModel, ConfigDict, Field
from src.schemas.common import DATA_UNAVAILABLE


class NormalizedEvent(BaseModel):
    model_config = ConfigDict(extra="forbid")

    event_id: str
    minute: int = Field(..., ge=0, le=130)
    second: int = Field(0, ge=0, le=59)
    team_side: str = Field(..., pattern="^(home|away)$")
    team_name: str
    player_name: str
    event_type: str
    x_m: float = Field(..., ge=0.0, le=105.0)
    y_m: float = Field(..., ge=0.0, le=68.0)
    end_x_m: float | None = Field(default=None, ge=0.0, le=105.0)
    end_y_m: float | None = Field(default=None, ge=0.0, le=68.0)
    xg: float | None = Field(default=None, ge=0.0, le=1.0)
    xgot: float | None = Field(default=None, ge=0.0, le=1.0)
    xt: float | None = Field(default=None, ge=-1.0, le=1.0)
    outcome: str = "Complete"
    is_progressive: bool = False
    source_id: str = Field(..., min_length=1)


class PlayerLineupEntry(BaseModel):
    model_config = ConfigDict(extra="forbid")

    player_id: str
    name: str
    team_side: str = Field(..., pattern="^(home|away)$")
    position: str
    shirt_number: int = Field(..., ge=1, le=99)
    starter: bool = True
    minutes_played: int = Field(90, ge=0, le=130)
    sub_on_minute: int | None = None
    sub_off_minute: int | None = None
    avg_x_m: float = Field(..., ge=0.0, le=105.0)
    avg_y_m: float = Field(..., ge=0.0, le=68.0)
    source_id: str


class SquadMemberProfile(BaseModel):
    model_config = ConfigDict(extra="forbid")

    player_id: str
    name: str
    club_name: str
    position: str
    age: int | None = None
    market_value_eur: float | None = None
    contract_expiry: str = DATA_UNAVAILABLE
    weekly_wage_eur: float | None = None
    injury_status: str = "FIT"
    form_rating: float = Field(7.0, ge=0.0, le=10.0)
    disciplinary_flag: str | None = None
    social_sentiment_score: float = Field(0.65, ge=0.0, le=1.0)
    source_id: str


class PressQuote(BaseModel):
    model_config = ConfigDict(extra="forbid")

    quote_id: str
    speaker: str
    role: str
    quote: str
    sentiment: str = "neutral"
    source_id: str


class TransferCandidateSeed(BaseModel):
    model_config = ConfigDict(extra="forbid")

    player_name: str
    current_club: str
    position: str
    age: int
    market_value_eur: float
    weekly_wage_eur: float
    contract_expiry: str
    progressive_passes_per_90: float
    progressive_carries_per_90: float
    ppda_contribution: float
    xg_plus_xa_per_90: float
    injury_history_note: str
    commercial_reach_index: float = Field(..., ge=0.0, le=100.0)
    source_id: str


class MatchBundle(BaseModel):
    model_config = ConfigDict(extra="forbid")

    match_ref: str
    competition: str
    kickoff_utc: str
    home_team: str
    away_team: str
    home_score: int = Field(..., ge=0)
    away_score: int = Field(..., ge=0)
    home_formation_planned: str
    away_formation_planned: str
    home_manager: str
    away_manager: str
    upcoming_opponent: str = DATA_UNAVAILABLE
    upcoming_opponent_weakness: str = DATA_UNAVAILABLE
    club_heritage_summary: str = DATA_UNAVAILABLE
    lineups: list[PlayerLineupEntry] = Field(default_factory=list)
    events: list[NormalizedEvent] = Field(default_factory=list)
    squad_profiles: list[SquadMemberProfile] = Field(default_factory=list)
    press_quotes: list[PressQuote] = Field(default_factory=list)
    transfer_market_pool: list[TransferCandidateSeed] = Field(default_factory=list)
    source_ids: list[str] = Field(default_factory=list)
