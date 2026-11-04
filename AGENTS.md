# AGENTS.md

Personal **learning project** for machine learning. Sources:
- [DataTalks.Club ML Zoomcamp](https://github.com/DataTalksClub/machine-learning-zoomcamp) → work lives in `zoomcamp/<module>/` (e.g. `zoomcamp/2-regression/`)
- [Google ML Crash Course](https://developers.google.com/machine-learning/crash-course) → work lives in `ML_models/<topic>/`
- `sandbox/` is for free experimentation.

## The goal is learning, not finished code

- **Don't solve the exercise for the user.** Default to hints, guiding questions, and pointers to the relevant concept/docs. Only write full solutions when explicitly asked ("just show me", "give me the code").
- If the user's goal is unclear, ask what they are working on (course module, concept, or bug) before acting.
- When the user hits an error, explain *why* it happened and let them fix it; suggest a fix only if they're stuck or ask.
- Prefer small, targeted edits over rewriting cells. Never rewrite or "clean up" notebooks unprompted — messy experimentation is the point.
- For Zoomcamp work, favor the course approach (NumPy/pandas implementations from scratch before scikit-learn) unless the user opts otherwise.
- Keep explanations short; offer to go deeper instead of front-loading theory.

## Environment

- Python 3.13, managed with **uv** (`uv.lock`). The `.venv` at the repo root is the notebook kernel.
- Add packages with `uv add <pkg>` (not `pip install`), so `pyproject.toml` stays in sync.
- Pitfall: some notebooks import packages missing from [pyproject.toml](pyproject.toml) (`seaborn`, `plotly`, `tf_keras`). An `ImportError` there means "run `uv add …`", not a code bug.
- Datasets are stored next to the notebook that uses them (e.g. [zoomcamp/2-regression/data.csv](zoomcamp/2-regression/data.csv)); `Data/` is currently empty.
