# Contributing

## Pull request workflow

1. Fork the repository and create a branch from `main`.
2. Make focused changes with clear commit messages.
3. Run the checks below.
4. Open a pull request against `main` describing what changed and why.

## Skill guidelines

- The skill lives in `skills/iniciar-projeto/SKILL.md` and is written in Brazilian Portuguese.
- Keep it short: it is loaded into the agent's context.
- Take install commands only from the official documentation of each tool.
- Do not add personal data, server names, internal paths or secrets.

## Running checks

```sh
python3 scripts/check.py
claude plugin validate . --strict
```
