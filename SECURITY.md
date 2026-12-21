# Security policy

Analyst Agent is an early-stage, local/single-user data-analysis application. Its safeguards do not make it a hardened multi-tenant or publicly exposed service.

## Reporting vulnerabilities

If GitHub private vulnerability reporting is enabled, use the repository's **Security** tab and **Report a vulnerability** option. Otherwise, contact the maintainer via the [GitHub profile](https://github.com/VamsiKrishnaSamavedam) to arrange a private reporting channel. Do not publish exploit details, private datasets, credentials, or personal information in a public issue.

Include the affected version or commit, a concise description, impact, and minimal reproduction steps using synthetic data where possible. Only test systems and data you own or have permission to examine.

## Safe operation

- Run locally on loopback by default.
- Never commit API keys or database passwords; use a local `.env` and rotate exposed secrets.
- Use a read-only PostgreSQL role for analysis and a distinct limited writer for explicit raw staging.
- Keep uploads and generated data separate from version control.
- Use HTTPS, authentication, outbound egress restrictions, and isolated storage if deploying beyond a trusted local environment.
- Review third-party service data-handling terms before enabling AI features.

Security fixes are considered for the current development branch. This early-stage project does not promise a fixed response timeline or production security assurance.
