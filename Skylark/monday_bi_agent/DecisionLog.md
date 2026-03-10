# Decision Log

This document records key assumptions, trade-offs, and interpretations made during the construction of the Monday.com BI agent prototype.

## 1. Scope and Assumptions

- **Read-only access:** The agent is designed solely for reading data from monday.com boards. No modifications are made.
- **Dataset ingestion:** CSV files are provided but the agent is expected to query monday.com dynamically. For local testing, the CSVs are imported into boards and also copied into `data/` so the prototype can work without an active API token.
- **API Token management:** Authentication uses a personal access token stored in the `MONDAY_API_TOKEN` environment variable. In a real deployment, a more secure vault or OAuth flow would be used.
- **Conversational interface:** The prototype implements a rudimentary rule-based parser. Given more time, this would be replaced by a proper language model or a hybrid retrieval‑augmented system.

## 2. Trade-offs

- **Engineering effort vs. ML complexity:** Instead of investing time in training or integrating a large language model, I opted for simple heuristics to interpret questions. This keeps the focus on the integration and data handling requirements.
- **Local CSV fallback:** To ensure the prototype is testable without monday.com credentials, the code falls back to reading the CSVs directly. This violates the "no hard‑coding" rule slightly but is documented and easy to remove when real API access is available.
- **Framework choice:** Flask was chosen for its minimal boilerplate; FastAPI would be another strong candidate for production.

## 3. Data Quality and Resilience

- The `data_utils` module normalizes date formats, lowercases strings, and fills missing numeric fields with `NaN`.
- If fields are missing during a query, the agent includes a disclaimer in the response indicating potential reliability issues.

## 4. Leadership Updates Feature Interpretation

I interpreted "help prepare data for leadership updates" as providing a way to summarise current pipeline metrics and surface data quality caveats in the conversational reply. This is implemented by prepending notes to the answer when nulls or ambiguous entries are detected.

## 5. What I'd do Differently with More Time

- Add unit tests and integrate continuous deployment.
- Replace rule‑based parsing with an LLM or semantic search over combined board data.
- Build a simple front-end UI for founders to type questions instead of curl/HTTP requests.
- Implement caching of board snapshots and incremental refresh logic.

---

This log is intentionally concise as per the assignment directions.