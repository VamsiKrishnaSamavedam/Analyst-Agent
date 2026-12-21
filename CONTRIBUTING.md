# Contributing to Analyst Agent

Thanks for helping improve reproducible, human-reviewed data analysis. This project is maintained by Vamsi Krishna Samavedam. Contributions are welcome, especially bug reports with reproducible examples, tests, documentation, and data-quality improvements.

## Set up a development environment

Prerequisites: Git, Python 3.12 or 3.13, and [uv](https://docs.astral.sh/uv/getting-started/installation/). Work from the repository root.

```sh
git clone https://github.com/VamsiKrishnaSamavedam/Analyst-Agent.git
cd Analyst-Agent
uv sync --locked --group dev
uv run --locked pytest -q
uv run --locked ruff check src tests
```

You can run the local UI without a model API key or database:

```sh
uv run --locked uvicorn ai_agent.api:app --host 127.0.0.1
```

Visit http://127.0.0.1:8000 and try a sample CSV from `data/test-data/`. AI-powered operations require a separately configured model key; PostgreSQL features require a local or authorized database. Do not commit `.env`, credentials, or real user data.

## Propose a change

1. Open an issue with the problem, expected behavior, and a minimal synthetic example (unless the change is trivial).
2. Branch from `main` in a fork or authorized working branch.
3. Make a focused change and include a regression test for behavioral fixes.
4. Run the tests and lint commands above. Note any checks you could not run.
5. Open a pull request that explains the problem, solution, tests, and any data-handling implications. Link the relevant issue.

Do not bundle generated datasets, large output files, secrets, or unrelated formatting changes. Keep public examples synthetic or explicitly authorized for redistribution. Use least-privilege database roles when testing integrations.

## Review guidelines

- Deterministic operations should report their effects and require explicit approval for cleanup or database writes.
- Keep model calls separate from deterministic tests; use mocks rather than paid API calls.
- Preserve raw inputs and test negative/invalid cases.
- Avoid weakening SQL guards, upload limits, authentication, or retention behavior to make a test pass.
- Security-sensitive reports should follow [SECURITY.md](SECURITY.md), not public issues.

By submitting a contribution, you confirm you have the rights to submit it under the project's [MIT license](LICENSE).
