🌱 ESG Intelligence — AI Agent for ESG Analysis & Reporting
An agentic AI system that autonomously researches, analyses, and reports on the Environmental, Social, and Governance (ESG) performance of companies — powered by a LangGraph-based multi-step reasoning pipeline with persistent memory.

![Python](https://img.shields.io/badge/Python-3.11+-3776AB?style=for-the-badge&logo=python&logoColor=white)
![LangGraph](https://img.shields.io/badge/LangGraph-Agentic%20AI-1C3C3C?style=for-the-badge)
![OpenAI](https://img.shields.io/badge/OpenAI-GPT%20API-412991?style=for-the-badge&logo=openai&logoColor=white)
![Agent Memory](https://img.shields.io/badge/Agent-Memory%20Enabled-FF6B35?style=for-the-badge)
![Flask](https://img.shields.io/badge/Flask-Web%20App-000000?style=for-the-badge&logo=flask&logoColor=white)
![ESG](https://img.shields.io/badge/Domain-ESG%20Intelligence-2ECC71?style=for-the-badge)
![License](https://img.shields.io/badge/License-MIT-green?style=for-the-badge)

# Demo :-
https://www.youtube.com/watch?v=TqhGxnmaNI8

# Overview :-
ESG Intelligence is an agentic AI application that performs automated ESG (Environmental, Social, and Governance) research and analysis on companies. Rather than relying on a single LLM call, the system uses a graph-based multi-step agent pipeline (LangGraph) where each node in the graph handles a specific task — data retrieval, analysis, scoring, and report generation.
The agent maintains persistent memory across interactions, enabling it to build context over time and produce increasingly informed ESG assessments. This makes it suitable for ongoing monitoring of a company's ESG footprint rather than one-off queries.
ESG is one of the most rapidly growing areas in finance, investing, and corporate governance — this project demonstrates the ability to apply cutting-edge AI to a real-world, high-value domain.

# Key Features :-

🤖 Agentic AI pipeline — multi-step reasoning using LangGraph graph nodes
🧠 Persistent agent memory — retains context across sessions for richer analysis
🌍 Full ESG coverage — Environmental, Social, and Governance dimensions analysed
🔍 Autonomous research — agent retrieves and synthesises ESG data via services layer
📊 Structured reporting — generates clear, actionable ESG intelligence reports
🔧 Modular architecture — graph, memory, and services are fully decoupled
⚡ Lightweight stack — pure Python, no heavy frameworks


# Tech Stack :-
| Component       | Technology             |
|-----------------|------------------------|
| Agent Framework | LangGraph              |
| LLM             | OpenAI GPT API         |
| Agent Memory    | Custom Memory Module   |
| Data Services   | Python Services Layer  |
| Web Framework   | Flask / Streamlit      |
| Language        | Python 3.11+           |

# Architecture :-
```
User Query (company name / ESG topic)
        │
        ▼
   graph/          ──→  LangGraph agent pipeline
   ├── Research Node    Fetches ESG data via services
   ├── Analysis Node    LLM analyses Environmental, Social, Governance dimensions
   ├── Scoring Node     Generates ESG scores per dimension
   └── Report Node      Compiles final ESG intelligence report
        │
        ▼
   memory/         ──→  Persists agent state & past analyses across sessions
        │
        ▼
   services/       ──→  External data retrieval (news, filings, ESG databases)
        │
        ▼
   app.py          ──→  Web interface — user input & report display
```
# Project Structure :-
```
Esg-Intelligence/
│
├── graph/              # LangGraph agent — nodes, edges, and workflow definition
├── memory/             # Agent memory — stores context and past ESG analyses
├── services/           # External services — data fetching and ESG data sources
│
├── app.py              # Web application entry point
├── main.py             # Pipeline orchestrator
├── requirements.txt    # Python dependencies
└── .gitignore
```

# Getting Started Prerequisites :-

1) Python 3.11+
2) OpenAI API key

# Installation :-
```bash
# Clone the repository
git clone https://github.com/Abdeali-Badri/Esg-Intelligence.git
cd Esg-Intelligence
```

# Install dependencies :-
```bash
pip install -r requirements.txt
```
# Configuration :-
```bash
Create a .env file in the root directory:
OPENAI_API_KEY=your_openai_api_key_here
```
# Run the App :-
```bash
python app.py
```

# What is ESG?
PillarWhat it Covers🌍 EnvironmentalCarbon emissions, energy use, climate risk, waste management🤝 SocialLabour practices, diversity, human rights, community impact🏛️ GovernanceBoard structure, executive pay, transparency, ethics
ESG scores are used by investors, regulators, and corporations to assess the sustainability and ethical impact of a business.

# Use Cases :-

1) Investors screening companies for ESG compliance before investment
2) Corporations monitoring their own ESG footprint
3) Analysts generating ESG reports for regulatory submissions
4) Researchers tracking ESG trends across industries


# Future Improvements :-

1) Real-time ESG data integration (Bloomberg, Refinitiv)
2) Multi-company comparison dashboard
3) Automated ESG scoring benchmarks by industry
4) Scheduled monitoring with email alerts

## Author

**Abdeali Badri**
[![GitHub](https://img.shields.io/badge/GitHub-Abdeali--Badri-181717?style=for-the-badge&logo=github)](https://github.com/Abdeali-Badri)
