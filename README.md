<div align="center">

<img src="assets/icon.svg" alt="iniciar-projeto icon" width="128" />

# iniciar-projeto

**A project kickoff skill for Claude Code, Codex and Antigravity**

[![Claude Code](https://img.shields.io/badge/Claude%20Code-plugin-D97757.svg?style=flat)](#claude-code-your-machine)
[![Codex](https://img.shields.io/badge/Codex-plugin-000000.svg?style=flat)](#codex)
[![Antigravity](https://img.shields.io/badge/Antigravity-plugin-4285F4.svg?style=flat)](#antigravity)
[![Language](https://img.shields.io/badge/Skill-pt--BR-009C3B.svg?style=flat)](skills/iniciar-projeto/SKILL.md)
[![License](https://img.shields.io/badge/License-MIT-green.svg?style=flat)](LICENSE)

*Before the first line of code: scope, phases, acceptance criteria, visual design, costs, security and cleanup.*

[Português (README.pt-BR.md)](README.pt-BR.md)

</div>

---

## 🎯 The problem

A request like "I want to build an app" often turns into code before anyone decides what is out of scope, how to know it is done, who approves the design, what costs money and what may go into a public repository.

## 💡 The solution

When you say you want to start, plan or resume a project, the agent loads this skill. It checks the tools, installs the missing ones and returns a plan with required fields, adjusted to the kind of project. The skill text is written in Brazilian Portuguese.

## 🚀 Key features

- 🧭 **A plan with 11 required fields:** project, out of scope, phases with acceptance criteria, visual design, skills, assets and cost, security and publishing, cleanup, subagents, open questions and sources.
- ❓ **Three questions at most**, each with a recommendation. Everything else is written down as an assumption.
- 🧱 **Rules per type:** web system or site, game, Android app, Windows program and publishing.
- 🎨 **Design before screens:** real references and an approved preview before the code.
- 🧹 **Clean finish:** temporary files outside the repository and state in `HANDOFF.md`.
- 📝 **Your rules on top (optional):** a notes vault can override the skill's rules.

## 🏗️ How it works

```mermaid
flowchart TD
    A["You: I want to build an app"] --> B["Check and install missing tools"]
    B --> C{"Notes vault?"}
    C -->|Yes| D["Rules from your notes"]
    C -->|No| E["Skill rules for the project type"]
    D --> F["Plan with 11 fields and up to 3 questions"]
    E --> F
    F --> G["Spec before code, preview before screens"]
    G --> H["One branch and one PR per phase, with tests"]
```

---

## 📦 Install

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

### Antigravity

**CLI (`agy`):** install straight from GitHub. `agy` converts the Claude Code plugin format during the install (tested with version 1.6.6).

```sh
agy plugin install https://github.com/dellanio/dellanio-iniciar-projeto
agy plugin list
```

Start a new session and say "quero criar um app". To call it by hand, type `/` and pick `iniciar-projeto`.

**IDE, or CLI without the plugin:** put the skill in one of these places ([skills documentation](https://antigravity.google/docs/skills)):

| Scope | File |
|---|---|
| One project | `.agents/skills/iniciar-projeto/SKILL.md` (same commands as Codex cloud, above) |
| All projects | `~/.gemini/config/skills/iniciar-projeto/SKILL.md` |

---

## 🧪 Usage examples

Write it your own way. These requests show what the skill adds for each kind of project. They are in Portuguese, like the skill.

| Type | What you ask | What the skill requires in the plan |
|---|---|---|
| 🌐 **Web system** | "Quero criar um sistema de agendamento para uma barbearia, com área do dono e do cliente." *(a booking system for a barbershop)* | TypeScript `strict`, critical rules in the database, permissions checked on the server, unit and browser tests |
| 🖼️ **Website** | "Vamos fazer um site para a padaria do bairro, com cardápio e endereço." *(a site for a local bakery)* | The simplest stack that works, distinct visual directions, nothing sensitive in the public folder, review on phone and desktop |
| 🎮 **Game** | "Novo jogo: um shooter 3D curto de navegador, em Three.js." *(a short 3D browser shooter)* | Game brief, asset list with license and cost, simulation separate from rendering, impact timings and acceptance before code |
| 📱 **Android app** | "Quero um app Android para anotar despesas, que funcione sem internet." *(an offline expense tracker)* | Kotlin with Jetpack Compose and Material 3, signing key outside the repository, only the permissions used, test on a device |
| 🪟 **Windows program** | "Vou fazer um programinha de Windows que mostra o uso de CPU na bandeja." *(CPU usage in the tray)* | No administrator rights, idle CPU and memory measured, clean uninstall, test at 100% and 150%, binary in the release with `.sha256` |
| 🎬 **Video** | "Quero criar um vídeo de 30 segundos apresentando meu app." *(a 30-second app video)* | General rules: scope, phases, approved design, asset license and cost |
| 🧩 **Skill or plugin** | "Quero criar uma skill que revisa mensagens de commit." *(a commit message review skill)* | General rules: check whether it exists, spec, phases with tests |
| 🔓 **Going public** | "Quero deixar este repositório público." *(make this repository public)* | License and standard files, no personal data, secret scanner before opening, publish only with your OK |
| 🔁 **Resume** | "Vamos retomar o projeto de onde parou." *(pick the project up again)* | Reads `CLAUDE.md`, `AGENTS.md`, `DESIGN.md` and `HANDOFF.md` before planning |

## ☁️ Prompt for a cloud session

Paste this prompt to start a new project in a cloud session. It is written in Portuguese; fill in the last three lines.

Open the session in your project's repository, not in dellanio-iniciar-projeto. In Codex cloud, turn on internet access for the environment, or the installs fail.

```text
Vamos começar um projeto novo seguindo o repositório público https://github.com/dellanio/dellanio-iniciar-projeto

1. Baixe https://raw.githubusercontent.com/dellanio/dellanio-iniciar-projeto/main/skills/iniciar-projeto/SKILL.md para .claude/skills/iniciar-projeto/SKILL.md (no Codex, .agents/skills/iniciar-projeto/SKILL.md). Leia o arquivo inteiro e siga, mesmo que a skill não apareça na sua lista.
2. Faça a seção 0: instale o que faltar de ai-memory, Superpowers, UI UX Pro Max e Impeccable. Se um plugin recém-instalado não carregar nesta sessão, leia o SKILL.md dele no disco e siga. Diga o que instalou e o que falhou.
3. Entregue o plano com os campos da seção 2, com no máximo três perguntas. Não escreva código antes do meu OK.
Se o repositório do projeto for público, não faça commit das pastas de agente.

Projeto: <nome>
O que é: <sistema web, site, jogo, app Android, programa Windows, vídeo, skill ou plugin> para <quem>, que faz <o quê>
Repositório: <privado ou público>
```

---

## ⚠️ What it may run on your machine

The first step of the skill installs third-party tools that are missing. One of them ships as a remote installer script: the skill downloads it to a file so it can be read before it runs. Use your agent's permission prompts.

| Tool | Purpose |
|---|---|
| [ai-memory](https://github.com/akitaonrails/ai-memory) | Project memory |
| [Superpowers](https://github.com/obra/superpowers) | Planning |
| [UI UX Pro Max](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill) | Building interfaces |
| [Impeccable](https://github.com/pbakaus/impeccable) | Layout review |

## 📝 Your own notes (optional)

The skill works by itself. If you keep a notes vault, point to it in your global `CLAUDE.md` or `AGENTS.md`, or in `SECOND_BRAIN_DIR`. Notes tagged `padrao-claude-code` then take priority over the built-in rules. The vault is only read.

## 🔒 Privacy

This skill has no code of its own that collects, stores or sends data. It is a text file your agent reads. The install commands connect to GitHub, npm and the plugin marketplaces, and each third-party tool has its own privacy terms; ai-memory, for one, records project memory. If you point the skill to a notes vault, your agent reads those notes and sends what it reads to the model provider you use.

## 🚧 Limitations

- The skill text is in Brazilian Portuguese only.
- Video, skill and plugin projects get the general rules only.
- The skill's install table has commands for Claude Code and Codex. In Antigravity, follow each tool's documentation.
- Third-party install commands may change; check each project's documentation if one fails.
- Native Windows support in ai-memory is experimental.
- The plan is guidance for an agent, and results vary between agents.

## 🛠️ Build and tests

There is nothing to build: the repository holds Markdown, JSON and one SVG icon.

```sh
python3 scripts/check.py
claude plugin validate . --strict
```

## 📄 License

This project is licensed under the **MIT License**. See the [LICENSE](LICENSE) file.
