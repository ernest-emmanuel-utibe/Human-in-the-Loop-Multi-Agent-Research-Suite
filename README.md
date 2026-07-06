# Human-in-the-Loop Multi-Agent Autonomous Research Suite

An advanced AI Engineering showcase orchestrating a team of specialized agents using **CrewAI** to perform deep market intelligence. This system moves past simple automated agents by incorporating a **Human-in-the-Loop (HITL)** validation gateway, allowing users to vet and modify automated discoveries before passing insights to downstream business analysts.

## 🚀 System Architecture
1. **Lead Market Researcher (Agent)**: Uses search tools to aggregate market intelligence on a given topic.
2. **Human Gateway (HITL)**: Halts the sequence to allow a human operator to refine, reject, or expand findings.
3. **Business Analyst (Agent)**: Processes approved research notes using a standardized business opportunity matrix.
4. **Senior Technical Writer (Agent)**: Outputs a production-ready `.md` executive brief.

## 🛠️ Quickstart (Local)

1. Clone the repository and configure variables:
   ```bash
   cp .env.example .env
   # Open .env and add your OPENAI_API_KEY and SERPER_API_KEY