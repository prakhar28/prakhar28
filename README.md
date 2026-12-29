# Prakhar Jain

**Agentic AI Engineer · Forward Deployed Engineer · Senior Full-Stack Engineer**

New York / New Jersey · Open to remote, on-site, and relocation within the US  
[LinkedIn](https://www.linkedin.com/in/prakhar28/) · [Email](mailto:prakharjn28@gmail.com)

I build production AI agents that teams can trust with real work—combining strict permission boundaries, deterministic guardrails, cost controls, and automated evals. 7+ years shipping full-stack and mobile software across healthcare, education, and e-commerce.

### What I Focus On

- **Production Agentic AI:** Tool-calling agents and multi-agent pipelines with row-level access controls, schema-validated outputs, spend caps, and CI-gated eval suites.
- **Forward Deployed Engineering:** Partnering directly with users, product, and engineering teams to scope ambiguous problems, integrate with live tools (Jira, GitHub, Slack, Gmail), and own delivery through launch.
- **Full-Stack & Mobile Systems:** End-to-end APIs, queues, workers, Postgres/pgvector data models, and React / React Native apps in Python, TypeScript, and Java.

---

## Flagship Projects

### 1. [StatusQuo](https://github.com/prakhar28/statusquo) — Permission-Aware Engineering Status & Meeting-to-Ticket Agent

An AI agent that answers *"what's the status?"* for engineering teams with quoted, clickable sources—cross-checking meeting transcripts, Jira, GitHub, Slack, Figma, and calendar to surface untracked blockers, idle tickets, and date drift, and drafting Jira tickets from meetings for human approval.

- **Defense-in-depth access control:** Pre-retrieval access filtering + Postgres row-level security (`pgvector` `MATERIALIZED` CTE) + Firebase Auth JWT claims. **17/17 out-of-access queries refused with 0 database queries** and **0 leaks across 32,282 released items** in full permission sweeps.
- **Measured evals & adversarial resistance:** **18/18 status & blocker questions** and **20/20 planted traps** caught on Gemini ($0.59 full eval run); **48–50/50 expected tickets** drafted across 3 Gemini runs. A deterministic verifier computes verdicts independently and caught **6/6 hostile prompt-injection messages** (0/6 obeyed on Gemini).
- **Live integrations & $0 local mode:** Read-only GitHub sync worker, idempotent Jira Cloud sync & ticket-creation worker, and full local LLM + embedding support via LM Studio with a deterministic rules fallback.

`Python` `LangGraph` `FastAPI` `Gemini` `PostgreSQL` `pgvector` `Firebase Auth` `Docker` `LM Studio`

---

### 2. [AiVillage](https://github.com/prakhar28/AiVillage) — Local-First 5-Agent Job Application System & 16-Bit RPG Mission Control

A local-first multi-agent workflow (`Searcher → Filter → Tailor → Applier → Tracker`) paired with an interactive 16-bit Roman village Mission Control UI (`FastAPI` + walkable HTML5 map) that discovers roles, runs $0 hard-gate and sponsorship checks, tailors resumes, and tracks applications.

<p align="center">
  <a href="https://github.com/prakhar28/AiVillage">
    <img src="https://github.com/prakhar28/AiVillage/blob/main/ui/assets/village_map.jpg?raw=true" alt="AiVillage 16-bit Roman RPG Mission Control Overworld Map" width="720" />
  </a>
</p>

- **Crash-safe folder-based state machine:** Every role lives as a self-contained bundle across 8 lifecycle stages (`backlog → filtered → tailored → ready → applied → interview / rejected / archived`) using atomic temp-file writes (`.tmp → fsync → os.replace()`) and atomic `os.rename()` transitions.
- **Provider failover & hard spend cap:** Provider-agnostic `ModelClient` running Gemini primary (`google-genai`) with automatic failover to local Ollama on Apple Silicon and an enforced **$2.00/day atomic spend ledger** (`usage.jsonl`).
- **Human-in-the-loop guardrails & evals:** Code-enforced `no_auto_submit: true` (zero auto-submit paths in `engine/`), shortlist-first human gating, 180-day application deduplication ledger, and a **20-case golden Filter eval suite** targeting ≥90% precision and recall.

`Python` `FastAPI` `Gemini` `Ollama` `Playwright` `YAML` `HTML5`

---

## Additional Projects

| Project | Highlights | Stack |
|---|---|---|
| **[Trip Agent](https://github.com/prakhar28/ai-trip-planner)** | Production-style long-running planning agent: FastAPI → Redis queue → horizontally scaling workers, replayable SSE progress streams, turn/token/USD budgets, code-verified budget math, and CI-gated evals covering tight budgets & prompt injection. | `Python` `FastAPI` `Gemini` `Redis` `Postgres` `Docker` |
| **[Daily AI Digest](https://github.com/prakhar28/daily-ai-digest)** | Autonomous daily GitHub Actions pipeline that scans, classifies, deduplicates, and ranks the top 150 Hacker News AI/LLM stories into a curated daily briefing. | `Python` `GitHub Actions` |

---

## Selected Production Experience

**Equip Health** — *Healthcare platform serving 15,000+ patients*
- Built a clinician-facing AI assistant answering clinical questions from internal guidelines and published research with inline source citations, out-of-scope refusal, and streamed responses.
- Owned end-to-end delivery of a pre-session survey flow through launch, increasing survey completion by **35%**.
- Owned high-level and low-level design for Meal Log, scaling to **~20,000 photo uploads/week**.

---

## Technical Skills

| Area | Technologies |
|---|---|
| **Agents & LLMs** | LangGraph, LangChain, Gemini, Vertex AI, AWS Bedrock, Ollama, MCP, RAG, Tool Calling, Structured Outputs, Evals & Guardrails |
| **Backend** | Python, FastAPI, TypeScript, Node.js, Java, Spring Boot, GraphQL |
| **Frontend & Mobile** | React, React Native, Next.js, Expo, TypeScript |
| **Data** | PostgreSQL, pgvector, Redis, MongoDB, Kafka |
| **Infrastructure** | AWS, Google Cloud, Docker, Terraform, GitHub Actions, CircleCI, Datadog |

---

## Recent Activity

<!--LIVE:START-->
| Project | What it is | Last updated |
|---|---|---|
| [daily-ai-digest](https://github.com/prakhar28/daily-ai-digest) | Autonomous pipeline that scans, classifies and ranks 150 top stories and publishes a curated AI briefing every day | Dec 29, 2026 |
| [statusquo](https://github.com/prakhar28/statusquo) | Permission-aware AI agent that cross-checks meetings, Jira, GitHub and Slack to report verified status and draft tickets | Dec 28, 2026 |
| [AiVillage](https://github.com/prakhar28/AiVillage) | Local-first 5-agent job application system with atomic folder state, Gemini-to-Ollama failover, and a 16-bit RPG Mission Control UI | Dec 25, 2026 |
| [ai-trip-planner](https://github.com/prakhar28/ai-trip-planner) | Autonomous planning agent on a scalable worker architecture with replayable SSE streaming, cost controls and CI-gated evals | Nov 27, 2026 |

<sub>Updated automatically on Dec 29, 2026</sub>
<!--LIVE:END-->

---

## Education

**M.S. in Computer Science** — Seattle University
