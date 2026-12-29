# Prakhar Jain

**Agentic AI Engineer | Forward Deployed Engineer | Software Engineer**

I build AI agents that people can trust with real work, and I take them from a vague problem to a system in daily use. I have about 7 years of experience shipping production software in healthcare, education and e-commerce.

New York / New Jersey. Open to remote, on-site and relocation within the US. [LinkedIn](https://www.linkedin.com/in/prakhar28/)

## What I do

- **Agentic AI:** tool-calling agents and multi-step workflows with permission checks, validated outputs, cost limits, and evals that run before a change ships.
- **Forward deployed engineering:** working directly with users, product and design to find the real problem, connect to the systems they already use, and own the result through launch.
- **Software engineering:** APIs, queues, workers, data models and CI in Python, TypeScript and Java.

## Selected projects

### [StatusQuo](https://github.com/prakhar28/statusquo)

An agent that answers "what's the status?" for engineering teams, with a quoted source for each claim. It cross-checks meeting transcripts, Jira, GitHub and Slack, flags contradictions, and drafts tickets from meetings for a person to approve.

- Access is checked before any evidence is read, and enforced again with Postgres row-level security. In evals, all 17 out-of-access questions were refused with no database queries.
- Ticket drafting found 48 to 50 of 50 expected tickets across three Gemini runs.
- Tested against messages written to steer its answers. The code works out the verdict separately and warns when the model disagrees.

Results are measured on a synthetic 20-person company with a known answer key.

`Python` `LangGraph` `FastAPI` `Gemini` `Postgres` `pgvector` `Docker`

### [Trip Agent](https://github.com/prakhar28/ai-trip-planner)

A trip-planning agent built around the engineering that long-running agents need.

- Runs go through a Redis queue to workers that scale horizontally, with live progress that replays after a reconnect.
- Turn, token and time limits on every run, plus token and dollar cost tracking.
- The itinerary must pass schema and budget checks before the user sees it, and budget totals are calculated in code.
- An eval suite with a pass-rate gate covers tight budgets, vague requests and prompt injection.

`Python` `FastAPI` `Gemini` `Redis` `Postgres` `Docker`

### [Cart Win-Back Agent](https://github.com/prakhar28/ai-cart-tracker)

A proof of concept for sports ticketing that turns abandoned carts into personalized offers. Fixed rules decide which carts qualify, the model picks an offer, code enforces the discount limits, and a marketer reviews each offer before anyone is contacted.

`Python` `Gemini` `SQLite`

### In progress: AI Village

A local-first team of agents with file-based state, Gemini with failover to a local model, a daily spending cap, and human approval before anything is submitted.

`Python` `FastAPI` `Gemini` `Ollama`

## Selected professional work

**Equip Health**, a healthcare platform serving more than 15,000 patients

- Built an AI assistant for therapists that answered clinical questions from internal guidelines and published research. It cited its sources, declined out-of-scope questions, and streamed its answers.
- Owned development of a pre-session survey flow through launch. Survey completion rose 35%.
- Owned the high-level and low-level design of Meal Log, which reached about 20,000 photo uploads a week.

## Technical skills

| Area | Tools |
|---|---|
| Agents and LLMs | LangGraph, LangChain, Gemini, Vertex AI, AWS Bedrock, MCP, RAG, tool calling, structured outputs, evals |
| Backend | Python, FastAPI, TypeScript, Node.js, Java, Spring Boot, GraphQL |
| Data | Postgres, pgvector, Redis, MongoDB, Kafka |
| Infrastructure | AWS, Google Cloud, Docker, Terraform, GitHub Actions, CircleCI, Datadog |

## Recent activity

<!--LIVE:START-->
| Project | What it is | Last updated |
|---|---|---|
| [daily-ai-digest](https://github.com/prakhar28/daily-ai-digest) | Scheduled pipeline that collects AI and tech news | Dec 29, 2026 |
| [statusquo](https://github.com/prakhar28/statusquo) | Status agent with permission checks and quoted sources | Dec 28, 2026 |
| [ai-trip-planner](https://github.com/prakhar28/ai-trip-planner) | Trip-planning agent with queued workers and gated evals | Nov 27, 2026 |
| [ai-cart-tracker](https://github.com/prakhar28/ai-cart-tracker) | Offer pipeline with guardrails and human review | Aug 21, 2026 |

<sub>Updated automatically on Dec 29, 2026</sub>
<!--LIVE:END-->

## Education

M.S. in Computer Science, Seattle University
