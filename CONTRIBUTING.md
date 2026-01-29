# Contributing to Ask SCIP (Sandbox)

Thanks for your interest in improving this GenAI + RAG demo.

## Getting Started
1. Fork the repo and clone your fork.
2. Create a virtual environment and install dependencies:
   ```bash
   python -m venv .venv && source .venv/bin/activate
   pip install -r requirements.txt
   ```
3. Run locally:
   ```bash
   uvicorn app.main:app --reload
   streamlit run ui/streamlit_app.py
   ```

## Branching & Commits
- Use feature branches: `feature/<short-topic>` or `fix/<short-topic>`.
- Follow Conventional Commits (examples):
  - `feat: add Cosmos vector search wrapper`
  - `fix: parameterize Databricks query`
  - `docs: expand README with quickstart`

## Code Style & Quality
- Python: PEP8; use **Black** or **ruff** locally.
- Keep secrets out of code; use `.env` locally and Key Vault in cloud.
- Add unit tests if you introduce non-trivial logic.

## Pull Requests
- Describe the change, screenshots for UI, and how to test.
- Link issues/user stories when applicable.
- Request at least one review.

## Security & Governance
- Do **not** commit credentials or sensitive data.
- For cloud integrations, follow Azure security guidelines and keep OpenAI endpoints private.
- Ensure human review of AI outputs before use.

## Roadmap (suggested next steps)
- Swap stub RAG store with **Cosmos DB** vector index.
- Implement **Databricks JDBC OAuth2** and parameterized queries.
- Add CI checks (lint, test) via GitHub Actions.

## Questions
Open an issue in the repo.
