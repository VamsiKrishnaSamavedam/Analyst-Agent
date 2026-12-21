# Changelog

Notable project changes are recorded here. This project is in early development; entry dates and tags describe actual published releases, not planned ones.

## Unreleased

- Add the MIT license and contributor, security-reporting, and pull request guidance.
- Add a continuous integration workflow for Python tests and lint.
- Delay legacy model-client initialization until an AI workflow is requested so deterministic development does not require an API key.
- Stream public API downloads, enforce response limits during transfer, reject redirects, and close responses.
- Clean up upload temporary files after their handles are closed, including when the upload is too large.
- Correct Docker build inputs so the original agent modules and model schemas are included; use locked Python dependencies and verify container startup, CSV upload, and local SQL in CI.
- Bind the Docker Compose published port to loopback by default.
- Add regression tests for the download and upload boundaries.

## 0.1.0 (existing project version, not yet tagged)

- Initial local data-quality and analytics workspace for file ingestion, dataset profiles, approved cleanup plans, local SQL, and optional PostgreSQL staging.
