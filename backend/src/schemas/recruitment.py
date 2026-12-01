from pydantic import BaseModel, ConfigDict, Field
from src.schemas.common import RiskLevel


class LineupSlot(BaseModel):
    model_config = ConfigDict(extra="forbid")

    player_name: str
    role: str
    x_m: float = Field(..., ge=0.0, le=105.0)
    y_m: float = Field(..., ge=0.0, le=68.0)
    tactical_instruction: str


class NextMatchPlan(BaseModel):
    model_config = ConfigDict(extra="forbid")

    opponent: str
    primary_formation: str
    fallback_formation: str
    starting_xi: list[LineupSlot]
    matchup_exploits: list[str]
    pressing_plan: str
    rest_defense_structure: str


class SquadGap(BaseModel):
    model_config = ConfigDict(extra="forbid")

    position_zone: str
    severity: RiskLevel
    diagnostic: str
    source_id: str


class TransferTarget(BaseModel):
    model_config = ConfigDict(extra="forbid")

    player_name: str
    current_club: str
    position: str
    age: int
    tactical_fit_score: float = Field(..., ge=0.0, le=100.0)
    form_trajectory: str
    contract_expiry: str
    estimated_market_value_eur: float
    weekly_wage_eur: float
    statistical_justification: str
    injury_adaptation_risk: RiskLevel
    risk_notes: str
    commercial_reach_index: float = Field(..., ge=0.0, le=100.0)
    source_id: str


class SquadAdviceSchema(BaseModel):
    model_config = ConfigDict(extra="forbid")

    club_name: str
    transfer_budget_eur: float
    next_match_plan: NextMatchPlan
    squad_gaps: list[SquadGap]
    transfer_targets: list[TransferTarget]
    data_citations: list[str]
