<div align="center">

# iniciar-projeto

**A project kickoff skill for Claude Code and Codex**

[![License](https://img.shields.io/badge/License-MIT-green.svg?style=flat)](LICENSE)

[Português (README.pt-BR.md)](README.pt-BR.md)

</div>

---

When you say you want to start, plan or resume a project, the skill installs the missing tools and returns a plan with scope, phases, acceptance criteria, visual approval, costs, security and cleanup. It has its own rules for web systems, games, Android, Windows and publishing. The skill text is written in Brazilian Portuguese.

## Install

### Claude Code (your machine)

```sh
claude plugin marketplace add dellanio/dellanio-iniciar-projeto
claude plugin install iniciar-projeto@dellanio-iniciar-projeto
```

Then start a new session and say "quero criar um app", or call `/iniciar-projeto:iniciar-projeto`.

### Claude Code cloud sessions

Plugins installed on your machine are not available in cloud sessions, and marketplaces declared by a repository are not added there. Use one of these:

- Add the marketplace to your claude.ai account at [claude.ai/customize/plugins](https://claude.ai/customize/plugins), then start a new session.
- Or commit the skill to the project you work on:

```sh
mkdir -p .claude/skills/iniciar-projeto
curl -fsSL https://raw.githubusercontent.com/dellanio/dellanio-iniciar-projeto/main/skills/iniciar-projeto/SKILL.md -o .claude/skills/iniciar-projeto/SKILL.md
```

### Codex

```sh
codex plugin marketplace add dellanio/dellanio-iniciar-projeto
codex plugin add iniciar-projeto@dellanio-iniciar-projeto
```

For Codex cloud tasks, commit the skill to the project instead, under `.agents/skills/`:

```sh
mkdir -p .agents/skills/iniciar-projeto
curl -fsSL https://raw.githubusercontent.com/dellanio/dellanio-iniciar-projeto/main/skills/iniciar-projeto/SKILL.md -o .agents/skills/iniciar-projeto/SKILL.md
```

## What it may run on your machine

The first step of the skill installs third-party tools that are missing: [ai-memory](https://github.com/akitaonrails/ai-memory), [Superpowers](https://github.com/obra/superpowers), [UI UX Pro Max](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill) and [Impeccable](https://github.com/pbakaus/impeccable). Some of these commands download and run a remote script. Review them, and use your agent's permission prompts.

## Your own notes (optional)

The skill works by itself. If you keep a notes vault, point to it in your global `CLAUDE.md` or `AGENTS.md`, or in `SECOND_BRAIN_DIR`. Notes tagged `padrao-claude-code` then take priority over the built-in rules. The vault is only read.

## Development

```sh
python3 scripts/check.py
claude plugin validate . --strict
```

## License

[MIT](LICENSE)
