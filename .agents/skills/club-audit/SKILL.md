---
name: club-audit
description: Trigger a full end-to-end Football Intelligence & Commercial Strategy audit (tactical breakdown, squad recruitment shortlist, and commercial branding playbook) on a match bundle, match URL, or CSV/JSON event log.
---

# Club Audit Skill

When the user invokes `/club-audit` or asks for a full match, recruitment, and branding audit:

1. **Read Guardrails:** Follow `.agents/rules/football-guardrails.md` strictly (Zero-Hallucination Policy, authentic tactical vocabulary, commercial grounding with `LOW`/`MEDIUM`/`HIGH` risk badges, and `[DATA UNAVAILABLE]` for missing figures).
2. **Ingest Match Context:**
   - If a match file (CSV/JSON) or URL is provided, call `POST /api/ingest/upload` or `POST /api/audit/run` on the backend (`http://localhost:8010`).
   - Otherwise, run against the deterministic fixture `tests/fixtures/sample_match_bundle.json`.
3. **Execute LangGraph Pipeline:**
   - `tactical_analyst` (Node 1) -> `squad_advisor` (Node 2A) + `brand_strategist` (Node 2B) in parallel.
4. **Present Structured Summary & Exports:**
   - Summarize factual metrics (with `source_id` citations), Manager Execution Scorecard, Next-Match XI & top Transfer Targets, and Club/Player/Manager commercial playbooks with Timing & Sentiment Risk badges.
   - Offer one-click export links (`/api/audit/{audit_id}/export?format=md|pdf|pptx`).
