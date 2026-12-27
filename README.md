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

### Prompt for a cloud session

Paste this prompt to start a new project in a cloud session. It is written in Portuguese; fill in the last three lines.

Open the session in your project's repository, not in dellanio-iniciar-projeto. In Codex cloud, turn on internet access for the environment, or the installs fail.

```text
Vamos começar um projeto novo seguindo o repositório público https://github.com/dellanio/dellanio-iniciar-projeto

1. Baixe https://raw.githubusercontent.com/dellanio/dellanio-iniciar-projeto/main/skills/iniciar-projeto/SKILL.md para .claude/skills/iniciar-projeto/SKILL.md (no Codex, .agents/skills/iniciar-projeto/SKILL.md). Leia o arquivo inteiro e siga, mesmo que a skill não apareça na sua lista.
2. Faça a seção 0: instale o que faltar de ai-memory, Superpowers, UI UX Pro Max e Impeccable. Se um plugin recém-instalado não carregar nesta sessão, leia o SKILL.md dele no disco e siga. Diga o que instalou e o que falhou.
3. Entregue o plano com os campos da seção 2, com no máximo três perguntas. Não escreva código antes do meu OK.
Se o repositório do projeto for público, não faça commit das pastas de agente.

Projeto: <nome>
O que é: <sistema web, jogo, app Android ou programa Windows> para <quem>, que faz <o quê>
Repositório: <privado ou público>
```

## What it may run on your machine

The first step of the skill installs third-party tools that are missing: [ai-memory](https://github.com/akitaonrails/ai-memory), [Superpowers](https://github.com/obra/superpowers), [UI UX Pro Max](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill) and [Impeccable](https://github.com/pbakaus/impeccable). One of them ships as a remote installer script: the skill downloads it to a file so it can be read before it runs. Use your agent's permission prompts.

## Your own notes (optional)

The skill works by itself. If you keep a notes vault, point to it in your global `CLAUDE.md` or `AGENTS.md`, or in `SECOND_BRAIN_DIR`. Notes tagged `padrao-claude-code` then take priority over the built-in rules. The vault is only read.

## Privacy

This skill has no code of its own that collects, stores or sends data. It is a text file your agent reads. The install commands connect to GitHub, npm and the plugin marketplaces, and each third-party tool has its own privacy terms; ai-memory, for one, records project memory. If you point the skill to a notes vault, your agent reads those notes and sends what it reads to the model provider you use.

## Limitations

- The skill text is in Brazilian Portuguese only.
- Third-party install commands may change; check each project's documentation if one fails.
- Native Windows support in ai-memory is experimental.
- The plan is guidance for an agent, and results vary between agents.
- The cloud session prompt has not been tested in a cloud session yet.

## Build

There is nothing to build: the repository holds Markdown and JSON.

## Tests

```sh
python3 scripts/check.py
claude plugin validate . --strict
```

## License

[MIT](LICENSE)
