# GEMINI.md — Project Rules Mirror

This file mirrors `.agents/rules/football-guardrails.md` and `AGENTS.md`:
1. **Anti-Hallucination:** Never invent scores, xG, progressive passes, contract expiry dates, or transfer valuations. Cite an ingested `source_id`, API payload, or verified web search result. Output `[DATA UNAVAILABLE]` if missing.
2. **Tactical Precision:** Use authentic football terminology (`rest defense`, `half-spaces`, `PPDA`, `pressing triggers`, `low/mid/high block`, `buildup shape`, `out-of-possession shape`, `progressive carries`, `xT`).
3. **Commercial Grounding:** Tie all marketing and sponsorship angles to verifiable on-pitch events, player archetypes, or fan sentiment—never generic PR filler. Always include a `LOW`, `MEDIUM`, or `HIGH` Timing & Sentiment Risk badge.
4. **Schema Determinism:** Enforce strict Pydantic v2 models on `/backend` and matching Zod/TypeScript interfaces on `/frontend`.
5. **Verification Gate:** Run `pytest`, `tsc --noEmit`, and `/browser` verification before completing any phase.
