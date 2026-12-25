# Security

Please report security problems privately, through [GitHub's private reporting form](https://github.com/yuseferi/blood-hadolint/security/advisories/new), not in a public issue. Only the latest version on `main` gets fixes.

## Known limits

- `blood-hadolint` only reads the files you name. It never runs what is in them and does not use the network.
- No findings does not mean that a Dockerfile is safe. The rules are about common mistakes, not attacks.
