# Football Intelligence & Commercial Strategy AI — Workspace Guardrails

These rules are mandatory for all agents, scripts, and contributors operating in this repository.

## 1. Zero-Hallucination Policy
- **Never fabricate** match scores, xG, xGOT, PPDA, progressive passes, progressive carries, xT, contract expiry dates, wage figures, or transfer valuations.
- Every quantitative metric in any report, UI card, or exported deck **must cite** a verified `source_id` from an ingested file, external API payload, or verified web search result.
- When a metric, date, or valuation is missing from ingested context, output the exact literal token `[DATA UNAVAILABLE]` rather than estimating or interpolating.

## 2. Tactical Vocabulary Standard
- Use authentic, precise football tactical terminology across all analyses and UI labels:
  - **Out-of-possession**: `low block`, `mid block`, `high block`, `pressing triggers`, `PPDA`, `defensive compactness` (vertical/horizontal in meters), `rest defense`, `pressing traps`.
  - **In-possession**: `buildup shape` (e.g., `3-2-5`, `2-3-5`), `half-spaces` (left/right), `progressive passes`, `progressive carries`, `xT` (Expected Threat), `zone 14`.
  - **Transitions**: `counter-pressing`, `transition efficiency`, `rest defense`.
- Separate **raw factual metrics** from **interpretive tactical commentary** inside all schemas (`MatchAnalysisSchema`).

## 3. Commercial Grounding
- Every club, player, or manager marketing/sponsorship recommendation must link directly to verifiable on-pitch performances, documented player archetypes, club heritage, or verified media/fan sentiment.
- Never output generic PR filler.
- Every commercial recommendation **must** include a `timing_sentiment_risk` badge (`LOW`, `MEDIUM`, or `HIGH`) cross-checked against recent disciplinary events, injuries, and fan sentiment.

## 4. Schema Determinism
- **Backend**: Strict Pydantic v2 models (`model_config = ConfigDict(extra="forbid")` or explicit typed schemas) for all agent outputs, API responses, and ingestion bundles.
- **Frontend**: Mirrored TypeScript interfaces and Zod schemas in `frontend/src/types/` so runtime validation matches backend contracts 1:1.

## 5. Verification Gate
- Never mark a milestone complete without running automated tests (`pytest`, `tsc --noEmit`) and verifying rendered UI states in `/browser` with zero console/network errors.
