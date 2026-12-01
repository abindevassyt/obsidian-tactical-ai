# PLAN.md — Football Intelligence & Commercial Strategy AI (v1 + v2)

## 1. Monorepo Layout

```text
football-intelligence/
├── .agents/
│   ├── rules/
│   │   └── football-guardrails.md
│   └── skills/
│       └── club-audit/
│           └── SKILL.md
├── AGENTS.md
├── GEMINI.md
├── PLAN.md
├── .env.example
├── docker-compose.yml
├── infra/
│   ├── postgres/
│   │   └── init.sql                 # Enables pgvector + timescaledb extensions
│   └── minio/
├── backend/
│   ├── pyproject.toml
│   ├── alembic.ini
│   ├── alembic/
│   │   ├── env.py
│   │   └── versions/
│   ├── src/
│   │   ├── main.py                  # FastAPI app, REST + WebSocket/SSE routes
│   │   ├── config.py                # Pydantic Settings
│   │   ├── db/
│   │   │   ├── session.py           # Async SQLAlchemy engine + session
│   │   │   └── models.py            # ORM models (9 core tables)
│   │   ├── schemas/                 # Strict Pydantic v2 contracts
│   │   │   ├── common.py
│   │   │   ├── ingestion.py
│   │   │   ├── tactical.py          # MatchAnalysisSchema
│   │   │   ├── recruitment.py       # SquadAdviceSchema
│   │   │   ├── branding.py          # BrandPlaybookSchema
│   │   │   └── v2.py                # CV tracking, Monte Carlo, FFP/PSR, Live Copilot, Sandbox
│   │   ├── ingestion/
│   │   │   ├── file_parser.py       # Kloppy-compatible Opta/StatsBomb/CSV/JSON -> 105x68m
│   │   │   ├── web_connectors.py    # API-Football/SportMonks/Understat + Tavily/Brave fallback
│   │   │   └── embeddings.py        # pgvector press/article chunking & retrieval
│   │   ├── agents/
│   │   │   ├── llm_client.py        # Gemini / deterministic offline structured client
│   │   │   ├── tactical_analyst.py  # Node 1: Team, Player, Manager audit
│   │   │   ├── squad_advisor.py     # Node 2A: Next-match XI, Gaps, Transfer Targets
│   │   │   └── brand_strategist.py  # Node 2B: Club/Player/Manager playbooks + Risk badges
│   │   ├── orchestrator/
│   │   │   ├── graph.py             # LangGraph StateGraph (Node 1 -> parallel 2A & 2B)
│   │   │   └── exporter.py          # Markdown, PDF, and v2 PPTX Sponsor Deck generator
│   │   ├── vision/                  # v2: YOLOv8 + ByteTrack + K-Means + OpenCV homography
│   │   ├── simulation/              # v2: 10,000-run vectorized NumPy Monte Carlo (<500ms)
│   │   ├── finance/                 # v2: FFP/PSR amortization, Squad Cost Ratio, Agent Brief
│   │   └── live_copilot/            # v2: Rolling 5-min xT momentum & 30'/45'/65' alerts
│   └── tests/
│       ├── fixtures/
│       │   └── sample_match_bundle.json
│       ├── test_schemas.py
│       ├── test_ingestion.py
│       ├── test_agents.py
│       ├── test_orchestrator.py
│       └── test_v2_modules.py
└── frontend/
    ├── package.json
    ├── tsconfig.json
    ├── tailwind.config.ts
    └── src/
        ├── app/
        │   ├── layout.tsx
        │   ├── page.tsx             # Tactical Obsidian Command Center
        │   └── globals.css
        ├── types/
        │   └── intelligence.ts      # Mirrored Zod + TypeScript interfaces
        ├── lib/
        │   └── api.ts               # REST + WebSocket/SSE client
        └── components/
            ├── TopCommandBar.tsx
            ├── IngestionSidebar.tsx
            ├── PitchVisualizer.tsx  # Interactive 105x68m SVG Pitch (Formation/Avg/xG/Replay)
            ├── TacticalTab.tsx      # Tab 1: Match & Tactical Breakdown
            ├── RecruitmentTab.tsx   # Tab 2: Tactics, Lineup, Transfers & What-If Sandbox
            ├── BrandingTab.tsx      # Tab 3: Marketing, Branding & Sponsor Deck Export
            └── LiveCopilotDrawer.tsx# v2: Live Matchday Mode & 30'/45'/65' alerts
```

---

## 2. Database ERD (PostgreSQL 16 + `pgvector` + `timescaledb`)

```mermaid
erDiagram
    CLUBS ||--o{ PLAYERS : employs
    CLUBS ||--o{ MANAGERS : employs
    CLUBS ||--o{ MATCHES : plays_home
    CLUBS ||--o{ MATCHES : plays_away
    MATCHES ||--o{ MATCH_EVENTS_TS : logs
    MATCHES ||--o{ TACTICAL_REPORTS : produces
    MATCHES ||--o{ TRANSFER_SHORTLISTS : informs
    MATCHES ||--o{ BRAND_PLAYBOOKS : informs
    MATCHES ||--o{ MEDIA_EMBEDDINGS : contextualizes

    CLUBS {
        uuid id PK
        string name
        string short_code
        string league
        float wage_budget_eur
        float transfer_budget_eur
        jsonb heritage_profile
    }
    PLAYERS {
        uuid id PK
        uuid club_id FK
        string name
        string primary_position
        int age
        float market_value_eur
        date contract_expiry
        float weekly_wage_eur
        string injury_status
    }
    MANAGERS {
        uuid id PK
        uuid club_id FK
        string name
        string preferred_system
        jsonb tactical_identity
    }
    MATCHES {
        uuid id PK
        string external_ref
        uuid home_club_id FK
        uuid away_club_id FK
        datetime kickoff_utc
        int home_score
        int away_score
        string competition
        jsonb raw_bundle_meta
    }
    MATCH_EVENTS_TS {
        timestamptz event_time PK
        uuid match_id FK
        int minute
        int second
        string team_side
        string player_name
        string event_type
        float x_m
        float y_m
        float end_x_m
        float end_y_m
        float xg
        float xt
        string source_id
    }
    TACTICAL_REPORTS {
        uuid id PK
        uuid match_id FK
        jsonb analysis_payload
        datetime created_at
    }
    TRANSFER_SHORTLISTS {
        uuid id PK
        uuid match_id FK
        uuid club_id FK
        jsonb advice_payload
        datetime created_at
    }
    BRAND_PLAYBOOKS {
        uuid id PK
        uuid match_id FK
        uuid club_id FK
        jsonb playbook_payload
        datetime created_at
    }
    MEDIA_EMBEDDINGS {
        uuid id PK
        uuid match_id FK
        string source_type
        string source_id
        text content
        vector embedding_1536
    }
```

---

## 3. LangGraph State Machine

```mermaid
flowchart TD
    START([Trigger: Match Bundle / URL / CSV-JSON / MP4]) --> INGEST[Ingestion & Context Assembly]
    INGEST --> N1[Node 1: tactical_analyst]
    N1 -->|MatchAnalysisSchema| FANOUT{Parallel Fan-Out}
    FANOUT --> N2A[Node 2A: squad_advisor]
    FANOUT --> N2B[Node 2B: brand_strategist]
    N2A -->|SquadAdviceSchema| JOIN[Aggregate & Persist]
    N2B -->|BrandPlaybookSchema| JOIN
    JOIN --> STREAM([Stream via WS/SSE + Export MD/PDF/PPTX])
```

- **State (`AuditGraphState`)**: `audit_id`, `match_bundle`, `match_analysis: MatchAnalysisSchema | None`, `squad_advice: SquadAdviceSchema | None`, `brand_playbook: BrandPlaybookSchema | None`, `progress_events: list[dict]`, `errors: list[str]`.
- **Sequential-to-Parallel Execution**: `tactical_analyst` runs first and writes `match_analysis` to shared state; LangGraph then fans out concurrently to `squad_advisor` and `brand_strategist` via parallel edges, joining at `finalize_audit`.

---

## 4. API Contracts

### v1 Core Endpoints
- `GET /health` — Service & DB readiness check.
- `POST /api/ingest/bundle` — Upload CSV/JSON event logs, press transcripts, or load `sample_match_bundle.json`.
- `POST /api/audit/run` — Start LangGraph audit (`match_id` or inline bundle + `club_name` + `transfer_budget_eur`); returns `{ audit_id }`.
- `GET /api/audit/{audit_id}` — Fetch full persisted `AuditResultResponse` (`MatchAnalysisSchema`, `SquadAdviceSchema`, `BrandPlaybookSchema`).
- `WS /ws/audit/{audit_id}` & `GET /api/audit/{audit_id}/stream` (SSE) — Real-time node progress events (`ingestion`, `tactical_analyst`, `squad_advisor`, `brand_strategist`, `completed`).
- `GET /api/audit/{audit_id}/export?format=md|pdf` — Download executive briefing.

### v2 Advanced Endpoints
- `POST /api/v2/vision/analyze` — Upload/reference MP4/MOV clip -> YOLOv8/ByteTrack/Homography -> 105×68m tracking frames, compactness, line height, pressing traps.
- `POST /api/v2/simulation/monte-carlo` — Run 10,000 vectorized fixture simulations (`<500ms`) comparing baseline vs. recommended XI + FFP/PSR compliance & agent outreach brief.
- `POST /api/v2/live/tick` & `WS /ws/live/{match_id}` — Ingest minute-by-minute events, compute 5-min rolling xT momentum, emit `30'`, `45'`, `65'` bench & media alerts.
- `POST /api/v2/sandbox/evaluate` — Evaluate drag-and-drop XI swaps / transfer target injections for xT lanes, compactness, wage impact, and Squad Commercial Reach.
- `GET /api/v2/export/sponsor-deck/{audit_id}` — Generate & download branded `.pptx` / `.pdf` Sponsor Pitch Deck.
