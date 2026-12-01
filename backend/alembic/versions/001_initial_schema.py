"""Initial schema for Football Intelligence & Commercial Strategy AI

Revision ID: 001_initial_schema
Revises:
Create Date: 2026-12-01
"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa
from sqlalchemy.dialects import postgresql

revision: str = "001_initial_schema"
down_revision: Union[str, None] = None
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None

JSONType = sa.JSON().with_variant(postgresql.JSONB(), "postgresql")


def upgrade() -> None:
    op.create_table(
        "clubs",
        sa.Column("id", sa.String(36), primary_key=True),
        sa.Column("name", sa.String(120), unique=True, nullable=False),
        sa.Column("short_code", sa.String(10), nullable=False),
        sa.Column("league", sa.String(100), nullable=False),
        sa.Column("wage_budget_eur", sa.Float(), nullable=True),
        sa.Column("transfer_budget_eur", sa.Float(), nullable=True),
        sa.Column("heritage_profile", JSONType, nullable=False, server_default="{}"),
        sa.Column("created_at", sa.DateTime(timezone=True), server_default=sa.func.now()),
    )

    op.create_table(
        "players",
        sa.Column("id", sa.String(36), primary_key=True),
        sa.Column("club_id", sa.String(36), sa.ForeignKey("clubs.id"), nullable=False),
        sa.Column("name", sa.String(120), nullable=False),
        sa.Column("primary_position", sa.String(20), nullable=False),
        sa.Column("age", sa.Integer(), nullable=True),
        sa.Column("market_value_eur", sa.Float(), nullable=True),
        sa.Column("contract_expiry", sa.Date(), nullable=True),
        sa.Column("weekly_wage_eur", sa.Float(), nullable=True),
        sa.Column("injury_status", sa.String(64), nullable=False, server_default="FIT"),
        sa.Column("source_id", sa.String(120), nullable=False, server_default="ingested_squad"),
    )

    op.create_table(
        "managers",
        sa.Column("id", sa.String(36), primary_key=True),
        sa.Column("club_id", sa.String(36), sa.ForeignKey("clubs.id"), nullable=False),
        sa.Column("name", sa.String(120), nullable=False),
        sa.Column("preferred_system", sa.String(32), nullable=False),
        sa.Column("tactical_identity", JSONType, nullable=False, server_default="{}"),
    )

    op.create_table(
        "matches",
        sa.Column("id", sa.String(36), primary_key=True),
        sa.Column("external_ref", sa.String(120), unique=True, nullable=False),
        sa.Column("home_club_id", sa.String(36), sa.ForeignKey("clubs.id"), nullable=False),
        sa.Column("away_club_id", sa.String(36), sa.ForeignKey("clubs.id"), nullable=False),
        sa.Column("kickoff_utc", sa.DateTime(timezone=True), nullable=False),
        sa.Column("home_score", sa.Integer(), nullable=False),
        sa.Column("away_score", sa.Integer(), nullable=False),
        sa.Column("competition", sa.String(120), nullable=False),
        sa.Column("raw_bundle_meta", JSONType, nullable=False, server_default="{}"),
    )

    op.create_table(
        "match_events_ts",
        sa.Column("id", sa.String(36), primary_key=True),
        sa.Column("match_id", sa.String(36), sa.ForeignKey("matches.id"), nullable=False, index=True),
        sa.Column("event_time", sa.DateTime(timezone=True), nullable=False, index=True),
        sa.Column("minute", sa.Integer(), nullable=False),
        sa.Column("second", sa.Integer(), nullable=False, server_default="0"),
        sa.Column("team_side", sa.String(16), nullable=False),
        sa.Column("player_name", sa.String(120), nullable=False),
        sa.Column("event_type", sa.String(40), nullable=False),
        sa.Column("x_m", sa.Float(), nullable=False),
        sa.Column("y_m", sa.Float(), nullable=False),
        sa.Column("end_x_m", sa.Float(), nullable=True),
        sa.Column("end_y_m", sa.Float(), nullable=True),
        sa.Column("xg", sa.Float(), nullable=True),
        sa.Column("xt", sa.Float(), nullable=True),
        sa.Column("source_id", sa.String(120), nullable=False),
    )

    op.create_table(
        "tactical_reports",
        sa.Column("id", sa.String(36), primary_key=True),
        sa.Column("match_id", sa.String(36), sa.ForeignKey("matches.id"), nullable=False, index=True),
        sa.Column("audit_id", sa.String(36), unique=True, nullable=False, index=True),
        sa.Column("analysis_payload", JSONType, nullable=False),
        sa.Column("created_at", sa.DateTime(timezone=True), server_default=sa.func.now()),
    )

    op.create_table(
        "transfer_shortlists",
        sa.Column("id", sa.String(36), primary_key=True),
        sa.Column("match_id", sa.String(36), sa.ForeignKey("matches.id"), nullable=False, index=True),
        sa.Column("club_id", sa.String(36), sa.ForeignKey("clubs.id"), nullable=False),
        sa.Column("audit_id", sa.String(36), unique=True, nullable=False, index=True),
        sa.Column("advice_payload", JSONType, nullable=False),
        sa.Column("created_at", sa.DateTime(timezone=True), server_default=sa.func.now()),
    )

    op.create_table(
        "brand_playbooks",
        sa.Column("id", sa.String(36), primary_key=True),
        sa.Column("match_id", sa.String(36), sa.ForeignKey("matches.id"), nullable=False, index=True),
        sa.Column("club_id", sa.String(36), sa.ForeignKey("clubs.id"), nullable=False),
        sa.Column("audit_id", sa.String(36), unique=True, nullable=False, index=True),
        sa.Column("playbook_payload", JSONType, nullable=False),
        sa.Column("created_at", sa.DateTime(timezone=True), server_default=sa.func.now()),
    )

    op.create_table(
        "media_embeddings",
        sa.Column("id", sa.String(36), primary_key=True),
        sa.Column("match_id", sa.String(36), sa.ForeignKey("matches.id"), nullable=False, index=True),
        sa.Column("source_type", sa.String(40), nullable=False),
        sa.Column("source_id", sa.String(120), nullable=False),
        sa.Column("content", sa.Text(), nullable=False),
        sa.Column("embedding_1536", JSONType, nullable=False),
    )


def downgrade() -> None:
    op.drop_table("media_embeddings")
    op.drop_table("brand_playbooks")
    op.drop_table("transfer_shortlists")
    op.drop_table("tactical_reports")
    op.drop_table("match_events_ts")
    op.drop_table("matches")
    op.drop_table("managers")
    op.drop_table("players")
    op.drop_table("clubs")
