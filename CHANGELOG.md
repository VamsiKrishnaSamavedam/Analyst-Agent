# Changelog

Notable project changes are recorded here. See the [GitHub releases page](https://github.com/VamsiKrishnaSamavedam/Analyst-Agent/releases) for publication dates and tagged snapshots.

## Unreleased

No changes recorded.

## 0.1.0

Initial version of the local data-quality and analytics workspace for file ingestion, dataset profiles, approved cleanup plans, local SQL, and optional PostgreSQL staging.

- Add the MIT license and contributor, security-reporting, and pull request guidance.
- Add continuous integration for Python tests and lint on Linux and Windows.
- Delay legacy model-client initialization until an AI workflow is requested so deterministic development does not require an API key.
- Stream public API downloads, enforce response limits during transfer, reject redirects, and close responses.
- Clean up upload temporary files after their handles are closed, including when the upload is too large.
- Correct Docker build inputs, use locked Python dependencies, and verify container startup, synthetic CSV upload, and local SQL in CI.
- Bind the Docker Compose published port to loopback by default.
- Add regression tests for the download and upload boundaries.

This is an early-stage, local/single-user release, not a hardened or clinically/financially validated production service. AI-powered and PostgreSQL features require separately configured services; Parquet operations require a compatible pandas engine.
