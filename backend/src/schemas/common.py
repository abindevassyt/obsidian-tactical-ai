from enum import Enum
from pydantic import BaseModel, ConfigDict, Field

DATA_UNAVAILABLE = "[DATA UNAVAILABLE]"


class RiskLevel(str, Enum):
    LOW = "LOW"
    MEDIUM = "MEDIUM"
    HIGH = "HIGH"


class CitedMetric(BaseModel):
    """Any quantitative figure must cite its ingestion source_id."""

    model_config = ConfigDict(extra="forbid")

    label: str
    value: float | int | str = DATA_UNAVAILABLE
    unit: str = ""
    source_id: str = Field(..., min_length=1, description="Verified ingestion source ID")


class PitchCoordinate(BaseModel):
    """Standardized 105.0m x 68.0m pitch coordinate."""

    model_config = ConfigDict(extra="forbid")

    x_m: float = Field(..., ge=0.0, le=105.0)
    y_m: float = Field(..., ge=0.0, le=68.0)
