# Monday.com Business Intelligence Agent

This repository contains a prototype AI agent for answering founder-level business intelligence queries by integrating with monday.com boards. The design mirrors the short technical assignment described in the prompt.

## Overview

The agent is a simple conversational service built in Python. It connects to monday.com via the REST API, fetches data from two boards (Work Orders and Deals), cleans and normalizes the data, and answers natural language questions about pipeline, revenue, and operations.

Key components:

- `src/monday_client.py` – handles authentication and generic GraphQL queries to monday.com.
- `src/data_utils.py` – data normalization, cleaning, and caching logic.
- `src/agent.py` – simple query interpreter with rule-based logic; can be extended to an LLM.
- `src/app.py` – Flask web server exposing a `/query` endpoint for interactive use.

A minimal decision log and example CSVs are included for local testing.

## Setup

1. **Python environment**
   ```bash
   python -m venv venv
   venv\Scripts\activate
   pip install -r requirements.txt
   ```

2. **monday.com configuration**
   - Create two boards in your monday.com account named `Work Orders` and `Deals`.
   - Import the provided CSVs (`data/Deal_funnel_Data.csv` and `data/Work_Order_Tracker_Data.csv`) into the boards.
   - Generate an API token (Personal Access Token) from monday.com and set it as an environment variable:
     ```powershell
     setx MONDAY_API_TOKEN "your_token_here"
     ```

3. **Run the server**
   ```bash
   python -m src.app
   ```
   The service will listen on `http://localhost:5000`.

## Usage

Send a POST request to `/query` with JSON payload:

```json
{
  "query": "How is our pipeline looking for energy sector this quarter?"
}
```

The agent will return a JSON response with a textual answer and any notes about data quality.

## Notes

- The current implementation is rule-based and uses local CSV files if the monday.com API is unreachable. Production-ready versions would integrate an LLM and caching layers.
- This repo does **not** store any hard-coded data; all CSVs are included only for initial local testing and demonstration.

---

See `DecisionLog.md` for assumption details and design choices.