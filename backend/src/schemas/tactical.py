from pydantic import BaseModel, ConfigDict, Field
from src.schemas.common import CitedMetric, DATA_UNAVAILABLE


class AvgPlayerPosition(BaseModel):
    model_config = ConfigDict(extra="forbid")

    player_name: str
    position: str
    shirt_number: int
    team_side: str
    x_m: float = Field(..., ge=0.0, le=105.0)
    y_m: float = Field(..., ge=0.0, le=68.0)


class PassNetworkEdge(BaseModel):
    model_config = ConfigDict(extra="forbid")

    from_player: str
    to_player: str
    pass_count: int = Field(..., ge=1)
    progressive_count: int = Field(0, ge=0)
    source_id: str


class ShotMapPoint(BaseModel):
    model_config = ConfigDict(extra="forbid")

    player_name: str
    team_side: str
    minute: int
    x_m: float
    y_m: float
    xg: float
    xgot: float | None = None
    outcome: str
    source_id: str


class TeamFactualMetrics(BaseModel):
    """Raw factual metrics separated strictly from tactical interpretation."""

    model_config = ConfigDict(extra="forbid")

    home_xg: CitedMetric
    away_xg: CitedMetric
    home_xgot: CitedMetric
    away_xgot: CitedMetric
    home_ppda: CitedMetric
    away_ppda: CitedMetric
    home_progressive_passes: CitedMetric
    away_progressive_passes: CitedMetric
    home_progressive_carries: CitedMetric
    away_progressive_carries: CitedMetric
    home_xt_total: CitedMetric
    away_xt_total: CitedMetric
    defensive_line_height_m: CitedMetric
    vertical_compactness_m: CitedMetric


class TeamTacticalInterpretation(BaseModel):
    model_config = ConfigDict(extra="forbid")

    buildup_shape: str
    out_of_possession_shape: str
    pressing_triggers: list[str]
    half_space_dominance: str
    rest_defense_assessment: str
    transition_efficiency_summary: str


class PlayerTacticalEvaluation(BaseModel):
    model_config = ConfigDict(extra="forbid")

    player_name: str
    position: str
    tactical_role: str
    role_execution_score: float = Field(..., ge=0.0, le=10.0)
    off_ball_movement_grade: str
    positional_discipline_grade: str
    progressive_actions: int = Field(..., ge=0)
    xt_added: float
    key_strengths: list[str]
    tactical_errors: list[str]
    source_id: str


class ManagerAudit(BaseModel):
    model_config = ConfigDict(extra="forbid")

    manager_name: str
    planned_formation: str
    observed_avg_shape: str
    adherence_score: float = Field(..., ge=0.0, le=100.0)
    substitution_impact_summary: str
    tactical_verdict: str
    press_quote_alignment: str = DATA_UNAVAILABLE
    source_id: str


class MatchAnalysisSchema(BaseModel):
    model_config = ConfigDict(extra="forbid")

    match_ref: str
    focus_team: str
    opponent_team: str
    scoreline: str
    factual_metrics: TeamFactualMetrics
    tactical_interpretation: TeamTacticalInterpretation
    player_evaluations: list[PlayerTacticalEvaluation]
    manager_audit: ManagerAudit
    avg_positions: list[AvgPlayerPosition]
    pass_network: list[PassNetworkEdge]
    shot_map: list[ShotMapPoint]
    data_citations: list[str]
