from pydantic import BaseModel, ConfigDict
from src.schemas.common import RiskLevel


class ClubCampaign(BaseModel):
    model_config = ConfigDict(extra="forbid")

    title: str
    sponsorship_category: str
    digital_matchday_activation: str
    on_pitch_anchor: str
    timing_sentiment_risk: RiskLevel
    risk_rationale: str
    source_id: str


class PlayerCommercialPlaybook(BaseModel):
    model_config = ConfigDict(extra="forbid")

    player_name: str
    brand_archetype: str
    partnership_verticals: list[str]
    on_pitch_viral_hook: str
    timing_sentiment_risk: RiskLevel
    risk_rationale: str
    source_id: str


class ManagerNarrativeAngle(BaseModel):
    model_config = ConfigDict(extra="forbid")

    manager_name: str
    thought_leadership_theme: str
    press_narrative_action: str
    media_channel: str
    timing_sentiment_risk: RiskLevel
    risk_rationale: str
    source_id: str


class BrandPlaybookSchema(BaseModel):
    model_config = ConfigDict(extra="forbid")

    club_name: str
    club_campaigns: list[ClubCampaign]
    player_playbooks: list[PlayerCommercialPlaybook]
    manager_angles: list[ManagerNarrativeAngle]
    data_citations: list[str]
