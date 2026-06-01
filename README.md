# Auto-Analyst AI

**Multi-Agent Business Intelligence — From Raw Data to Executive Insights**

---

## Overview

Auto-Analyst AI is a multi-agent business intelligence system that transforms raw CSV data into structured executive reports without requiring a dedicated BI team or enterprise analytics infrastructure. Users upload a sales or transactional dataset, and a coordinated pipeline of five specialized AI agents — each with a distinct analytical responsibility — processes the data and produces KPIs, trend analysis, strategic recommendations, and a polished executive summary.

The system is designed for business analysts, operations managers, and executives who need fast, reliable insight from structured data but lack the tooling or bandwidth for traditional BI workflows. It is equally suited to small teams running on spreadsheets and to larger organizations that need rapid ad hoc analysis outside their existing data stack.

What distinguishes Auto-Analyst AI from single-prompt AI analytics tools is its agent orchestration model. Rather than submitting raw data to a single LLM call and accepting whatever emerges, each agent in the pipeline receives a focused, scoped task — data cleaning, KPI computation, trend detection, strategy synthesis, or report writing — and passes structured output downstream. This separation of concerns improves reliability, makes individual stages auditable, and allows each agent's prompt to be optimized for its specific analytical function.

The application is built on Streamlit for zero-configuration deployment and uses the OpenAI SDK with a configurable base URL, meaning it is compatible with any OpenAI-compatible API provider. Users can connect GPT-4o, Google Gemini, Anthropic Claude via proxy, or self-hosted local models through Ollama without changing application code.

---

## Features

- CSV upload with automatic encoding detection and delimiter handling
- Automated data cleaning: missing value imputation, duplicate removal, and column type inference
- KPI generation: total revenue, period-over-period growth rate, average order value, transaction count
- Top-N ranking by customer, product, and geographic region
- LLM-powered trend detection: growth trajectories, seasonal patterns, and anomaly identification
- LLM-powered strategic analysis: risk factors, market opportunities, and prioritized action items
- Executive report generation: board-ready narrative with structured sections and data-backed conclusions
- Interactive Plotly visualizations: revenue by region, product performance comparison, customer revenue distribution
- One-click report download as a plain-text file from the Streamlit interface
- Graceful degradation mode: when no API key is configured, the pipeline runs KPI and cleaning stages and skips LLM-dependent agents with clear user notification

---

## Architecture

The application processes data through a sequential five-agent pipeline coordinated by a central orchestrator. Each agent receives the output of the preceding stage and contributes structured results to a shared analysis context.

```
CSV Upload
    |
    v
Agent 1: Data Cleaner
    |
    v
Agent 2: KPI Generator
    |
    v
Agent 3: Trend Finder        (LLM-powered)
    |
    v
Agent 4: Business Strategist (LLM-powered)
    |
    v
Agent 5: Executive Report Writer (LLM-powered)
    |
    v
Streamlit Dashboard
(Charts + Insights + Downloadable Report)
```

### Agent Responsibilities

| Agent | Module | Responsibility |
|---|---|---|
| Data Cleaner | `agents/data_cleaner.py` | Parses CSV, infers column types, handles nulls and duplicates, standardizes date and numeric formats |
| KPI Generator | `agents/kpi_generator.py` | Computes revenue totals, growth rates, AOV, and top-N rankings by customer, product, and region using Pandas |
| Trend Finder | `agents/trend_finder.py` | Submits computed KPIs and time-series summaries to the LLM and extracts trend narratives and anomaly flags |
| Business Strategist | `agents/strategist.py` | Uses trend output and KPI context to generate risks, opportunities, and prioritized recommendations via LLM |
| Executive Report Writer | `agents/report_writer.py` | Synthesizes all prior agent outputs into a structured executive report with section headings and supporting data |

---

## Tech Stack

| Component | Technology | Version |
|---|---|---|
| Application framework | Streamlit | 1.45.0 |
| Data processing | Pandas | 2.2.3 |
| Visualization | Plotly | 6.1.2 |
| LLM client | OpenAI Python SDK | 1.86.0 |
| Environment configuration | python-dotenv | 1.1.0 |
| Excel support | openpyxl | 3.1.5 |
| Runtime | Python | 3.11+ |

---

## LLM Compatibility

Auto-Analyst AI uses the OpenAI Python SDK with a configurable `base_url`, making it compatible with any provider that exposes an OpenAI-compatible REST API. No code changes are required to switch providers — only environment variable updates.

**Supported providers:**

- **OpenAI** — GPT-4o, GPT-4o-mini, and other OpenAI models via `https://api.openai.com/v1`
- **Google Gemini** — Gemini 1.5 Pro and Flash models via `https://generativelanguage.googleapis.com/v1beta/openai/`
- **Anthropic Claude** — Claude 3.5 Sonnet and other Claude models via an OpenAI-compatible proxy endpoint
- **Local models** — Any model served by Ollama via `http://localhost:11434/v1`

**Environment variables:**

```env
OPENAI_API_KEY=your-api-key-here
OPENAI_BASE_URL=https://api.openai.com/v1
OPENAI_MODEL=gpt-4o-mini
```

Set `OPENAI_BASE_URL` to your provider's compatible endpoint and `OPENAI_MODEL` to the appropriate model identifier for that provider. If `OPENAI_API_KEY` is not set, the application runs in fallback mode, executing only the data cleaning and KPI generation stages.

---

## Getting Started

### Prerequisites

- Python 3.11 or higher
- pip
- An API key for an OpenAI-compatible LLM provider (optional — the app runs without one)

### Installation

```bash
git clone https://github.com/your-username/auto-analyst-ai.git
cd auto-analyst-ai
pip install -r requirements.txt
```

### Configuration

Copy the environment template and populate your credentials:

```bash
cp .env.example .env
```

Edit `.env` with your provider details:

```env
OPENAI_API_KEY=sk-...
OPENAI_BASE_URL=https://api.openai.com/v1
OPENAI_MODEL=gpt-4o-mini
```

If you are using a provider other than OpenAI, update `OPENAI_BASE_URL` and `OPENAI_MODEL` to match that provider's endpoint and model naming conventions.

### Running

```bash
python -m streamlit run app.py
```

The application will open in your default browser at `http://localhost:8501`. Upload any CSV file containing sales or transactional data to begin analysis.

---

## Dataset Format

Auto-Analyst AI does not require a fixed schema. Column detection is keyword-based: the application scans column names for recognizable terms (e.g., columns containing "revenue", "sale", or "amount" are treated as the primary value metric; columns containing "date" or "time" are parsed as temporal dimensions).

The included `sample_data.csv` uses the following structure:

| Date | Customer | Product | Region | Quantity | Revenue |
|---|---|---|---|---|---|
| 2024-01-05 | Acme Corp | Widget Pro | North America | 150 | 45000 |
| 2024-01-12 | GlobalTech | DataSync | Europe | 80 | 64000 |
| 2024-02-10 | GlobalTech | CloudBase | Europe | 175 | 78750 |

Datasets with different column names will work as long as the values are consistent. The data cleaning agent handles common issues including inconsistent date formats, mixed numeric types, whitespace in string fields, and partially populated rows.

---

## Project Structure

```
auto-analyst-ai/
├── app.py                  # Streamlit application entry point and UI layout
├── orchestrator.py         # Agent pipeline coordinator and execution sequencer
├── config.py               # Environment variable loading and LLM client configuration
├── prompts.py              # LLM prompt templates for all three LLM-powered agents
├── agents/
│   ├── __init__.py
│   ├── data_cleaner.py     # CSV parsing, type inference, null handling, deduplication
│   ├── kpi_generator.py    # Revenue aggregation, growth rate, AOV, top-N rankings
│   ├── trend_finder.py     # LLM-powered trend detection and anomaly identification
│   ├── strategist.py       # LLM-powered risk, opportunity, and action item generation
│   └── report_writer.py    # LLM-powered executive report synthesis
├── sample_data.csv         # Example sales dataset for testing
├── sales_data_sample.csv   # Extended sample dataset with broader date range
├── requirements.txt
└── .streamlit/
    └── config.toml         # Streamlit theme and server configuration
```

---

## Screenshots

### Dashboard Overview
*The main Streamlit interface after CSV upload, showing the agent pipeline status indicators, summary statistics panel, and the tabbed navigation between KPIs, charts, insights, and the executive report.*

### KPI Metrics Panel
*The KPI section displaying total revenue, period-over-period growth rate, average order value, transaction count, and ranked tables for top customers, top products, and top regions by revenue contribution.*

### AI-Generated Insights
*The trend analysis and strategic recommendations panel, showing identified growth patterns, anomaly flags, risk factors, and prioritized opportunities generated by the Trend Finder and Business Strategist agents.*

### Executive Report Output
*The full executive report generated by the Report Writer agent, formatted with section headings covering business performance summary, key findings, strategic context, and recommended actions — ready for download.*

---

## Roadmap

- **PDF export with embedded charts** — Generate a formatted PDF report with Plotly visualizations embedded alongside the executive narrative, suitable for direct distribution to stakeholders.
- **Database connectors** — Native connectors for PostgreSQL, BigQuery, and Snowflake to allow direct query-based analysis without CSV export intermediaries.
- **Period-over-period comparison** — Support for uploading two datasets (e.g., Q1 vs. Q2 or current year vs. prior year) with automated delta analysis across all KPIs.
- **Scheduled automated reports** — A job scheduler integration allowing recurring analysis runs on a defined cadence with report delivery via email or Slack webhook.
- **Real-time streaming data support** — Integration with streaming data sources via Kafka or Kinesis for continuous KPI monitoring and alert generation.
- **Advanced forecasting** — Integration of Prophet and ARIMA models for multi-period revenue and volume forecasting, surfaced alongside the existing trend analysis output.

---

## License

This project is licensed under the MIT License. See [LICENSE](LICENSE) for details.
