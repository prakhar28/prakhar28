<h1 align="center">Hey, I'm Prakhar 👋</h1>

<p align="center">
  <a href="https://git.io/typing-svg">
    <img src="https://readme-typing-svg.demolab.com?font=Fira+Code&weight=600&size=24&pause=1000&color=A78BFA&center=true&vCenter=true&width=700&lines=AI+Engineer+%C2%B7+Senior+Full-Stack+Engineer;I+build+LLM+agents+that+ship+to+production;Guardrails+%E2%80%A2+Evals+%E2%80%A2+Streaming+%E2%80%A2+Cost+control;React+%2F+React+Native+%E2%86%94+Python+%2F+FastAPI;7%2B+years+turning+ideas+into+products" alt="Typing SVG" />
  </a>
</p>

<p align="center">
  <a href="https://www.linkedin.com/in/prakhar28/"><img src="https://img.shields.io/badge/LinkedIn-0A66C2?style=for-the-badge&logo=linkedin&logoColor=white" /></a>
  <a href="https://github.com/prakhar28/ai-trip-planner"><img src="https://img.shields.io/badge/Flagship-Trip_Agent-A78BFA?style=for-the-badge&logo=githubcopilot&logoColor=white" /></a>
  <img src="https://img.shields.io/badge/Open_to_work-AI_and_Full--Stack-22C55E?style=for-the-badge" />
  <img src="https://komarev.com/ghpvc/?username=prakhar28&style=for-the-badge&color=A78BFA&label=PROFILE+VIEWS" />
</p>

---

### 🧠 About me

I'm an **AI Engineer and Senior Full-Stack Engineer** with ~7 years of shipping products end to end, from mobile and web frontends to the backends and LLM pipelines behind them.

I care about the unglamorous parts that make AI products trustworthy: **deterministic guardrails around probabilistic models, eval suites that gate every change, streaming UX, and knowing what each request costs.**

```yaml
role:      AI Engineer · Senior Full-Stack Engineer
focus:     LLM agents, multi-stage AI pipelines, evals, full-stack product engineering
frontend:  React, React Native, TypeScript
backend:   Python (FastAPI), Java (Spring Boot), Postgres, Redis
ai:        Gemini, tool calling, structured outputs (Pydantic), golden-set evals
education: M.S. Computer Science (Seattle University) · M.S. Information Technology (Trine University)
location:  New York / New Jersey · open to remote, NYC and the Bay Area
```

---

### 🛠️ What I build

| 🤖 AI agents & pipelines | 🌐 Full-stack products | 📱 Mobile |
|---|---|---|
| Tool-calling agents with turn, token and time budgets | FastAPI and Spring Boot services backed by Postgres and Redis | 7 years of React Native apps in production |
| Validated, schema-checked outputs; the model never does the math | Queues, workers and SSE streaming for long-running jobs | Smooth, offline-tolerant UX |
| Golden-set evals with CI pass-rate gates | Dockerized setups with CI | Reusable component libraries |

---

### 🔭 Currently building

<table>
<tr>
<td width="50%" valign="top">

#### 📡 [StatusQuo](https://github.com/prakhar28/statusquo)
An AI agent that turns engineering meetings into tickets and answers **"what's the status?"** with quoted sources.

- 🔐 **Checks permissions first**, enforced again by Postgres row-level security
- 🔎 Cross-checks transcripts, Jira, GitHub and Slack, and **flags contradictions**
- 📝 Drafts tickets from meetings for a person to approve or reject
- ✅ Evals on a synthetic 20-person company with a known answer key

`Python` `FastAPI` `LangGraph` `Gemini` `Postgres + pgvector` `Docker`

</td>
<td width="50%" valign="top">

#### 🏘️ AI Village
A team of **4 AI agents** that finds new AI content worth sharing and helps me turn it into Instagram posts.

- 🔬 **Research** agent finds what's new in AI
- ✍️ **Writing** agent drafts the post
- ✂️ **Editing** agent refines it
- 🎨 **Image generation** agent makes the visuals
- ⏰ A **scheduler** runs all of it automatically

*Personal project in progress, code not public yet*

</td>
</tr>
</table>

---

### 🚀 Featured AI projects

<table>
<tr>
<td width="50%" valign="top">

#### ✈️ [Trip Agent](https://github.com/prakhar28/ai-trip-planner)
A production-style agent that plans trips that **actually fit a budget**.

- ⚙️ FastAPI → Redis queue → horizontally scaling **arq workers**
- 📡 Live progress over **SSE + Redis Streams**, replayable on reconnect
- 🛡️ Turn, token and time budgets; **Pydantic-validated** final output
- 💰 Per-run token and USD **cost tracking**
- ✅ Golden-set **eval suite with a CI pass-rate gate**

`Python` `FastAPI` `Gemini` `Redis` `Postgres` `React` `Docker`

</td>
<td width="50%" valign="top">

#### 🎟️ [Cart Win-Back Agent](https://github.com/prakhar28/ai-cart-tracker)
A multi-stage AI pipeline that turns abandoned ticket carts into personalized win-back offers, with **a marketer review step before any fan is contacted.**

- 🚦 **Deterministic triage** before any LLM call
- 🧠 LLM offer strategy where judgment is actually needed
- 🧮 **Guardrails recompute every discount cap** in code
- ✍️ Email and SMS copy generated only after approval
- ✅ Golden-set evals for each fan archetype

`Python` `Gemini` `SQLite` `React`

</td>
</tr>
</table>

<details>
<summary><b>🧩 More projects (click to expand)</b></summary>
<br/>

| Project | What it is | Stack |
|---|---|---|
| [ChatApp](https://github.com/prakhar28/ChatApp) | Group chat app with an Expo UI | TypeScript · React Native · Expo |
| [CodeSmellDetector](https://github.com/prakhar28/CodeSmellDetector) | Static analysis that flags code smells in Python files | Python · AST |
| [CustomCarousal](https://github.com/prakhar28/CustomCarousal) | Reusable custom carousel component | JavaScript · React Native |
| [dev_api](https://github.com/prakhar28/dev_api) | REST API service | Java · Spring Boot |

</details>

---

### ⚡ Live feed

<!--LIVE:START-->
**🛠️ Recently shipped**

| Repo | What it is | Lang | Last push |
|---|---|---|---|
| [daily-ai-digest](https://github.com/prakhar28/daily-ai-digest) | Automated daily digest of top AI/LLM and tech stories from Hacker News. Python + GitHub Actions. | Python | today |
| [LeetCode](https://github.com/prakhar28/LeetCode) | LeetCode solves | Python | today |
| [statusquo](https://github.com/prakhar28/statusquo) | The real status, quoted with sources. An AI agent that turns engineering meetings into tickets and answers "what's the status?" with permission-aware, cross-checked evidence from transcripts, Jira, GitHub and Slack. | PLpgSQL | yesterday |
| [ai-trip-planner](https://github.com/prakhar28/ai-trip-planner) | Production-style AI trip-planning agent: queued workers, SSE streaming, guardrails, cost tracking and a CI-gated eval suite. FastAPI + Gemini + Redis + React. | Python | 26 days ago |
| [ai-cart-tracker](https://github.com/prakhar28/ai-cart-tracker) |  | Python | 124 days ago |

**🤖 What I'm reading today** (top AI stories on Hacker News)

- [Claude won't finish an XSS audit on my own website without “Defense Access”](https://www.comentr.com/aiml/01MAE52ZVHW781P059B8JC3B27) · ▲ 1737
- [Mistral Discovery: Frontier AI in the hands of scientists](https://mistral.ai/news/mistral-discovery/) · ▲ 1556
- [Tell HN: Claude is stopping my everything](https://news.ycombinator.com/item?id=51019938) · ▲ 1556
- [Ask HN: Where did you move to from Claude Code](https://news.ycombinator.com/item?id=51002896) · ▲ 1359
- [DeepSeek prices may be causing Anthropic to influence government regulations](https://mutable.cc/blog/deepseek-is-crushing-anthropic/) · ▲ 1221

<sub>Auto-updated by GitHub Actions · last refresh Dec 23, 2026</sub>
<!--LIVE:END-->

---

### 🧰 Tech stack

<p align="center">
  <b>AI & Backend</b><br/><br/>
  <img src="https://img.shields.io/badge/Gemini-8E75B2?style=flat-square&logo=googlegemini&logoColor=white" />
  <img src="https://img.shields.io/badge/Pydantic-E92063?style=flat-square&logo=pydantic&logoColor=white" />
  <img src="https://img.shields.io/badge/Tool_Calling-111827?style=flat-square" />
  <img src="https://img.shields.io/badge/Evals-111827?style=flat-square" />
  <img src="https://img.shields.io/badge/Streaming-SSE-111827?style=flat-square" />
  <br/><br/>
  <img src="https://skillicons.dev/icons?i=python,fastapi,java,spring,nodejs,postgres,redis,sqlite&perline=8" />
</p>
<p align="center">
  <b>Frontend & Mobile</b><br/>
  <img src="https://skillicons.dev/icons?i=react,ts,js,nextjs,redux,tailwind,vite,html,css&perline=9" />
</p>
<p align="center">
  <b>Infra & Tools</b><br/>
  <img src="https://skillicons.dev/icons?i=docker,githubactions,git,firebase,androidstudio,xcode,figma,vscode&perline=8" />
</p>

---

### 📊 GitHub stats

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="https://github-readme-stats.vercel.app/api?username=prakhar28&show_icons=true&count_private=true&include_all_commits=true&theme=tokyonight&hide_border=true&title_color=A78BFA&icon_color=A78BFA" />
    <img height="170" src="https://github-readme-stats.vercel.app/api?username=prakhar28&show_icons=true&count_private=true&include_all_commits=true&theme=default&hide_border=true" />
  </picture>
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="https://github-readme-stats.vercel.app/api/top-langs/?username=prakhar28&layout=compact&theme=tokyonight&hide_border=true&langs_count=8&title_color=A78BFA" />
    <img height="170" src="https://github-readme-stats.vercel.app/api/top-langs/?username=prakhar28&layout=compact&theme=default&hide_border=true&langs_count=8" />
  </picture>
</p>

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="https://streak-stats.demolab.com?user=prakhar28&theme=tokyonight&hide_border=true&ring=A78BFA&fire=A78BFA&currStreakLabel=A78BFA" />
    <img src="https://streak-stats.demolab.com?user=prakhar28&hide_border=true" />
  </picture>
</p>

<p align="center">
  <img width="100%" src="https://github-readme-activity-graph.vercel.app/graph?username=prakhar28&theme=tokyo-night&hide_border=true&area=true&color=A78BFA&line=A78BFA&point=FFFFFF" />
</p>

<p align="center"><i>Most of my day-to-day work lives in private client repos, so the graph only shows part of it.</i></p>

<p align="center">
  <img src="https://capsule-render.vercel.app/api?type=waving&color=0:6366F1,100:A78BFA&height=100&section=footer" />
</p>
