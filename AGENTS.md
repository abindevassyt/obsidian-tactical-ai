# AGENTS.md — Football Intelligence & Commercial Strategy AI

Read `.agents/rules/football-guardrails.md` and `PLAN.md` before modifying code.

## Core Mandates
1. **Zero-Hallucination Policy:** Cite `source_id` for every quantitative metric (scores, xG, PPDA, progressive passes, contract expiry, valuations). Output `[DATA UNAVAILABLE]` if missing.
2. **Tactical Vocabulary:** Use `rest defense`, `half-spaces`, `pressing triggers`, `low/mid/high block`, `buildup shape`, `out-of-possession shape`, `progressive carries`, `xT`.
3. **Commercial Grounding:** Tie every sponsorship/branding pitch to verifiable on-pitch data, player archetypes, or documented sentiment; attach a `LOW | MEDIUM | HIGH` Timing & Sentiment Risk badge.
4. **Schema Determinism:** Mirror Python Pydantic v2 schemas (`backend/src/schemas/`) with TypeScript + Zod schemas (`frontend/src/types/`).
5. **Verification Gate:** Run `pytest` and `tsc --noEmit`, and verify rendered UI states in `/browser` before completing any phase.

## Architecture Summary
- **Backend (`/backend`)**: Python 3.11+/3.12+, FastAPI, LangGraph (`tactical_analyst` -> parallel `squad_advisor` + `brand_strategist`), SQLAlchemy async + Alembic, PostgreSQL 16 (`pgvector` + `timescaledb`), Redis 7, Polars/Pandas/Kloppy/Socceraction, YOLOv8/ByteTrack/OpenCV (v2), NumPy Monte Carlo (v2), `python-pptx` & WeasyPrint/ReportLab export.
- **Frontend (`/frontend`)**: Next.js App Router, TypeScript, Tailwind CSS ("Tactical Obsidian" dark theme), D3.js / SVG Pitch Engine, Framer Motion, Lucide Icons, Zod.
