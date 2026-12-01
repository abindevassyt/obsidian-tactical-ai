import uuid
from datetime import date, datetime
from typing import Any

from sqlalchemy import (
    Date,
    DateTime,
    Float,
    ForeignKey,
    Integer,
    JSON,
    String,
    Text,
    func,
)
from sqlalchemy.dialects.postgresql import JSONB
from sqlalchemy.orm import Mapped, mapped_column, relationship

from src.db.session import Base

JSONVariant = JSON().with_variant(JSONB(), "postgresql")

try:
    from pgvector.sqlalchemy import Vector

    EmbeddingVariant = JSON().with_variant(Vector(1536), "postgresql")
except Exception:
    EmbeddingVariant = JSONVariant


def _uuid_str() -> str:
    return str(uuid.uuid4())


class Club(Base):
    __tablename__ = "clubs"

    id: Mapped[str] = mapped_column(String(36), primary_key=True, default=_uuid_str)
    name: Mapped[str] = mapped_column(String(120), unique=True, nullable=False)
    short_code: Mapped[str] = mapped_column(String(10), nullable=False)
    league: Mapped[str] = mapped_column(String(100), nullable=False)
    wage_budget_eur: Mapped[float | None] = mapped_column(Float, nullable=True)
    transfer_budget_eur: Mapped[float | None] = mapped_column(Float, nullable=True)
    heritage_profile: Mapped[dict[str, Any]] = mapped_column(JSONVariant, default=dict)
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now())

    players: Mapped[list["Player"]] = relationship(back_populates="club")
    managers: Mapped[list["Manager"]] = relationship(back_populates="club")


class Player(Base):
    __tablename__ = "players"

    id: Mapped[str] = mapped_column(String(36), primary_key=True, default=_uuid_str)
    club_id: Mapped[str] = mapped_column(ForeignKey("clubs.id"), nullable=False)
    name: Mapped[str] = mapped_column(String(120), nullable=False)
    primary_position: Mapped[str] = mapped_column(String(20), nullable=False)
    age: Mapped[int | None] = mapped_column(Integer, nullable=True)
    market_value_eur: Mapped[float | None] = mapped_column(Float, nullable=True)
    contract_expiry: Mapped[date | None] = mapped_column(Date, nullable=True)
    weekly_wage_eur: Mapped[float | None] = mapped_column(Float, nullable=True)
    injury_status: Mapped[str] = mapped_column(String(64), default="FIT")
    source_id: Mapped[str] = mapped_column(String(120), nullable=False, default="ingested_squad")

    club: Mapped["Club"] = relationship(back_populates="players")


class Manager(Base):
    __tablename__ = "managers"

    id: Mapped[str] = mapped_column(String(36), primary_key=True, default=_uuid_str)
    club_id: Mapped[str] = mapped_column(ForeignKey("clubs.id"), nullable=False)
    name: Mapped[str] = mapped_column(String(120), nullable=False)
    preferred_system: Mapped[str] = mapped_column(String(32), nullable=False)
    tactical_identity: Mapped[dict[str, Any]] = mapped_column(JSONVariant, default=dict)

    club: Mapped["Club"] = relationship(back_populates="managers")


class Match(Base):
    __tablename__ = "matches"

    id: Mapped[str] = mapped_column(String(36), primary_key=True, default=_uuid_str)
    external_ref: Mapped[str] = mapped_column(String(120), unique=True, nullable=False)
    home_club_id: Mapped[str] = mapped_column(ForeignKey("clubs.id"), nullable=False)
    away_club_id: Mapped[str] = mapped_column(ForeignKey("clubs.id"), nullable=False)
    kickoff_utc: Mapped[datetime] = mapped_column(DateTime(timezone=True), nullable=False)
    home_score: Mapped[int] = mapped_column(Integer, nullable=False)
    away_score: Mapped[int] = mapped_column(Integer, nullable=False)
    competition: Mapped[str] = mapped_column(String(120), nullable=False)
    raw_bundle_meta: Mapped[dict[str, Any]] = mapped_column(JSONVariant, default=dict)


class MatchEventTS(Base):
    __tablename__ = "match_events_ts"

    id: Mapped[str] = mapped_column(String(36), primary_key=True, default=_uuid_str)
    match_id: Mapped[str] = mapped_column(ForeignKey("matches.id"), nullable=False, index=True)
    event_time: Mapped[datetime] = mapped_column(DateTime(timezone=True), nullable=False, index=True)
    minute: Mapped[int] = mapped_column(Integer, nullable=False)
    second: Mapped[int] = mapped_column(Integer, nullable=False, default=0)
    team_side: Mapped[str] = mapped_column(String(16), nullable=False)
    player_name: Mapped[str] = mapped_column(String(120), nullable=False)
    event_type: Mapped[str] = mapped_column(String(40), nullable=False)
    x_m: Mapped[float] = mapped_column(Float, nullable=False)
    y_m: Mapped[float] = mapped_column(Float, nullable=False)
    end_x_m: Mapped[float | None] = mapped_column(Float, nullable=True)
    end_y_m: Mapped[float | None] = mapped_column(Float, nullable=True)
    xg: Mapped[float | None] = mapped_column(Float, nullable=True)
    xt: Mapped[float | None] = mapped_column(Float, nullable=True)
    source_id: Mapped[str] = mapped_column(String(120), nullable=False)


class TacticalReport(Base):
    __tablename__ = "tactical_reports"

    id: Mapped[str] = mapped_column(String(36), primary_key=True, default=_uuid_str)
    match_id: Mapped[str] = mapped_column(ForeignKey("matches.id"), nullable=False, index=True)
    audit_id: Mapped[str] = mapped_column(String(36), unique=True, nullable=False, index=True)
    analysis_payload: Mapped[dict[str, Any]] = mapped_column(JSONVariant, nullable=False)
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now())


class TransferShortlist(Base):
    __tablename__ = "transfer_shortlists"

    id: Mapped[str] = mapped_column(String(36), primary_key=True, default=_uuid_str)
    match_id: Mapped[str] = mapped_column(ForeignKey("matches.id"), nullable=False, index=True)
    club_id: Mapped[str] = mapped_column(ForeignKey("clubs.id"), nullable=False)
    audit_id: Mapped[str] = mapped_column(String(36), unique=True, nullable=False, index=True)
    advice_payload: Mapped[dict[str, Any]] = mapped_column(JSONVariant, nullable=False)
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now())


class BrandPlaybook(Base):
    __tablename__ = "brand_playbooks"

    id: Mapped[str] = mapped_column(String(36), primary_key=True, default=_uuid_str)
    match_id: Mapped[str] = mapped_column(ForeignKey("matches.id"), nullable=False, index=True)
    club_id: Mapped[str] = mapped_column(ForeignKey("clubs.id"), nullable=False)
    audit_id: Mapped[str] = mapped_column(String(36), unique=True, nullable=False, index=True)
    playbook_payload: Mapped[dict[str, Any]] = mapped_column(JSONVariant, nullable=False)
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now())


class MediaEmbedding(Base):
    __tablename__ = "media_embeddings"

    id: Mapped[str] = mapped_column(String(36), primary_key=True, default=_uuid_str)
    match_id: Mapped[str] = mapped_column(ForeignKey("matches.id"), nullable=False, index=True)
    source_type: Mapped[str] = mapped_column(String(40), nullable=False)
    source_id: Mapped[str] = mapped_column(String(120), nullable=False)
    content: Mapped[str] = mapped_column(Text, nullable=False)
    embedding_1536: Mapped[Any] = mapped_column(EmbeddingVariant, nullable=False)
