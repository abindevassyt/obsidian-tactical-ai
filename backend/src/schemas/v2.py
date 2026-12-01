from pydantic import BaseModel, ConfigDict, Field
from src.schemas.common import RiskLevel


class TrackingFramePoint(BaseModel):
    model_config = ConfigDict(extra="forbid")

    frame_idx: int
    timestamp_s: float
    entity_type: str  # home_player | away_player | ball
    track_id: int
    x_m: float = Field(..., ge=0.0, le=105.0)
    y_m: float = Field(..., ge=0.0, le=68.0)


class VisionAnalysisResponse(BaseModel):
    model_config = ConfigDict(extra="forbid")

    clip_name: str
    frames_processed: int
    homography_reprojection_error_m: float
    avg_vertical_compactness_m: float
    avg_horizontal_compactness_m: float
    defensive_line_height_m: float
    detected_pressing_traps: list[str]
    replay_frames: list[TrackingFramePoint]
    source_id: str


class MonteCarloRequest(BaseModel):
    model_config = ConfigDict(extra="forbid")

    home_xg_mean: float = Field(..., ge=0.05, le=5.0)
    away_xg_mean: float = Field(..., ge=0.05, le=5.0)
    recommended_xg_boost: float = Field(0.28, ge=-1.0, le=2.0)
    recommended_xga_reduction: float = Field(0.18, ge=-1.0, le=2.0)
    iterations: int = Field(10000, ge=1000, le=50000)


class MonteCarloOutcome(BaseModel):
    model_config = ConfigDict(extra="forbid")

    win_prob: float
    draw_prob: float
    loss_prob: float
    expected_gf: float
    expected_ga: float
    most_likely_scoreline: str


class FFPScenarioInput(BaseModel):
    model_config = ConfigDict(extra="forbid")

    transfer_fee_eur: float = Field(..., ge=0.0)
    contract_years: int = Field(5, ge=1, le=5)
    annual_wage_eur: float = Field(..., ge=0.0)
    agent_fee_pct: float = Field(0.10, ge=0.0, le=0.25)
    club_annual_revenue_eur: float = Field(320_000_000.0, gt=0.0)
    current_squad_cost_eur: float = Field(195_000_000.0, ge=0.0)


class FFPComplianceResult(BaseModel):
    model_config = ConfigDict(extra="forbid")

    annual_amortization_eur: float
    agent_fee_eur: float
    total_annual_psr_cost_eur: float
    projected_squad_cost_ratio: float
    uefa_70pct_compliant: bool
    psr_status: RiskLevel
    agent_outreach_brief: str


class MonteCarloResponse(BaseModel):
    model_config = ConfigDict(extra="forbid")

    iterations: int
    runtime_ms: float
    baseline: MonteCarloOutcome
    recommended: MonteCarloOutcome
    win_prob_delta: float
    ffp_compliance: FFPComplianceResult | None = None


class LiveTickRequest(BaseModel):
    model_config = ConfigDict(extra="forbid")

    match_id: str
    minute: int = Field(..., ge=0, le=125)
    home_xt_delta: float
    away_xt_delta: float
    half_space_overload_zone: str | None = None


class LiveAlert(BaseModel):
    model_config = ConfigDict(extra="forbid")

    minute: int
    trigger_window: str
    severity: RiskLevel
    bench_alert: str
    media_alert: str
    rolling_5min_xt_diff: float


class SandboxSlot(BaseModel):
    model_config = ConfigDict(extra="forbid")

    player_name: str
    role: str
    x_m: float = Field(..., ge=0.0, le=105.0)
    y_m: float = Field(..., ge=0.0, le=68.0)
    weekly_wage_eur: float = 80_000.0
    xt_contribution: float = 0.14
    commercial_reach_index: float = 65.0


class SandboxEvaluateRequest(BaseModel):
    model_config = ConfigDict(extra="forbid")

    club_name: str
    lineup: list[SandboxSlot]


class SandboxEvaluateResponse(BaseModel):
    model_config = ConfigDict(extra="forbid")

    projected_xt_per_90: float
    vertical_compactness_m: float
    weekly_wage_bill_eur: float
    squad_commercial_reach_avg: float
    chemistry_index: float
    tactical_summary: str
