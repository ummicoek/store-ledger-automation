# Security Policy

## Supported versions
Security fixes are applied to the latest main branch.

## Reporting a vulnerability
If you find a security-sensitive issue in this repository, please open a private report through GitHub's security advisories if available.

Do **not** open a public issue for vulnerabilities that could affect user data, exported files, or backup/restore behavior.

Examples of security-relevant issues:
- data loss during export or import
- backup file overwrite path confusion
- inconsistent audit trail after edit / delete
- validation bypass that allows malformed transactions
- path traversal or unsafe file handling
- CSV / JSON injection that breaks downstream processing

## Response expectations
This is an open-source maintainer project.
The maintainer will review valid reports as quickly as reasonably possible, but there is no guaranteed SLA.

## Scope
This policy covers the repository code and official sample workflows.
It does not cover third-party integrations, forks, or locally modified deployments.
