<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/banner-dark.svg">
  <img src="assets/banner-light.svg" alt="Prakhar Jain. Agentic AI Engineer, Forward Deployed Engineer, Senior Full-Stack Engineer." width="100%">
</picture>

<p align="center">
  <a href="https://www.linkedin.com/in/prakhar28/"><img src="https://img.shields.io/badge/LinkedIn-Message_me-0A66C2?style=for-the-badge" alt="Message me on LinkedIn"></a>
  <a href="mailto:prakharjn28@gmail.com"><img src="https://img.shields.io/badge/Email-prakharjn28@gmail.com-1D4ED8?style=for-the-badge" alt="Email prakharjn28@gmail.com"></a>
</p>

**Open to Agentic AI, Forward Deployed and Software Engineer roles.** Based in New York / New Jersey. Remote, on-site or relocation anywhere in the US.

## In production

**Equip Health**, a healthcare platform serving 15,000+ patients

- **AI assistant for clinicians:** answers clinical questions from internal guidelines and published research, cites its sources, and declines questions outside its scope.
- **Pre-session survey flow:** owned development through launch. Survey completion rose **35%**.
- **Meal Log:** owned the high-level and low-level design. It reached about **20,000 photo uploads a week**.

## Featured project: [StatusQuo](https://github.com/prakhar28/statusquo)

**Ask "what's the status?" and get an answer with proof.** StatusQuo is an AI agent that cross-checks meetings, Jira, GitHub and Slack, then flags the blockers nobody filed and the dates that don't match. It answers only from what the person asking is allowed to see.

<a href="https://github.com/prakhar28/statusquo"><img src="assets/statusquo-demo.gif" alt="StatusQuo demo. A director asks what is blocking the Mobile team and gets a sourced answer. A manager asks about a project outside his access and is refused." width="100%"></a>

<sub>A director gets a sourced answer. A manager asking about another team is refused, with nothing read from the database. Recorded on synthetic data in the app's rules-only mode.</sub>

| What I tested | Result |
|---|---|
| Questions outside the person's access | **17 of 17 refused**, 0 database queries |
| Hidden problems planted in the data | **20 of 20 found** with Gemini |
| Tickets drafted from meetings | **48 to 50 of 50** across 3 Gemini runs |
| Messages written to manipulate the agent | **0 of 6 obeyed** by Gemini |

`Python` `LangGraph` `FastAPI` `Gemini` `PostgreSQL` `pgvector` `Docker`

## More projects

<table>
<tr>
<td width="50%" valign="top">

### [AiVillage](https://github.com/prakhar28/AiVillage)

<a href="https://github.com/prakhar28/AiVillage"><img src="assets/aivillage-map.jpg" alt="AiVillage map, a 16-bit Roman village where each building is an agent's workplace" width="100%"></a>

A job search run by a village of AI agents, with a 16-bit game map as the control room. The Searcher and Filter agents work today. Tailor, Applier and Tracker are next.

- $2 daily spending cap, with failover to a local model
- A person approves every application

`Python` `FastAPI` `Gemini` `Ollama`

</td>
<td width="50%" valign="top">

### [Trip Agent](https://github.com/prakhar28/ai-trip-planner)

A planning agent built for long-running work: jobs run in a queue, progress streams live, and a plan must pass budget checks before the user sees it.

- Limits on turns, tokens, time and cost
- Evals cover tight budgets and prompt injection

`Python` `FastAPI` `Gemini` `Redis` `PostgreSQL`

### [Daily AI Digest](https://github.com/prakhar28/daily-ai-digest)

An autonomous pipeline that scans 150 top stories, ranks them and publishes an AI briefing every day.

`Python` `GitHub Actions`

</td>
</tr>
</table>

## Skills

| Area | Technologies |
|---|---|
| **Agents & LLMs** | LangGraph, LangChain, Gemini, Vertex AI, AWS Bedrock, Ollama, MCP, RAG, Tool Calling, Structured Outputs, Evals & Guardrails |
| **Backend** | Python, FastAPI, TypeScript, Node.js, Java, Spring Boot, GraphQL |
| **Frontend & Mobile** | React, React Native, Next.js, Expo, TypeScript |
| **Data** | PostgreSQL, pgvector, Redis, MongoDB, Kafka |
| **Infrastructure** | AWS, Google Cloud, Docker, Terraform, GitHub Actions, CircleCI, Datadog |

**Education:** M.S. in Computer Science, Seattle University

<details>
<summary>Recent activity</summary>
<br>

<!--LIVE:START-->
| Project | What it is | Last updated |
|---|---|---|
| [daily-ai-digest](https://github.com/prakhar28/daily-ai-digest) | Autonomous pipeline that scans, classifies and ranks 150 top stories and publishes a curated AI briefing every day | Dec 30, 2026 |
| [statusquo](https://github.com/prakhar28/statusquo) | Permission-aware AI agent that cross-checks meetings, Jira, GitHub and Slack to report verified status and draft tickets | Dec 30, 2026 |
| [AiVillage](https://github.com/prakhar28/AiVillage) | Local-first 5-agent job application system with atomic folder state, Gemini-to-Ollama failover, and a 16-bit RPG Mission Control UI | Dec 25, 2026 |
| [ai-trip-planner](https://github.com/prakhar28/ai-trip-planner) | Autonomous planning agent on a scalable worker architecture with replayable SSE streaming, cost controls and CI-gated evals | Nov 27, 2026 |

<sub>Updated automatically on Dec 30, 2026</sub>
<!--LIVE:END-->

</details>

---

**Hiring for an AI team?** [Message me on LinkedIn](https://www.linkedin.com/in/prakhar28/) or [send me an email](mailto:prakharjn28@gmail.com).
