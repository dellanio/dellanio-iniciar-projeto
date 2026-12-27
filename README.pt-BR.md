<div align="center">

# iniciar-projeto

**Skill de início de projeto para Claude Code e Codex**

[![License](https://img.shields.io/badge/License-MIT-green.svg?style=flat)](LICENSE)

[English (README.md)](README.md)

</div>

---

Quando você diz que quer começar, planejar ou retomar um projeto, a skill instala as ferramentas que faltam e entrega um plano com escopo, fases, critérios de aceite, aprovação visual, custos, segurança e limpeza. Ela tem regras próprias para sistema web, jogo, Android, Windows e publicação.

## Instalar

### Claude Code (no seu computador)

```sh
claude plugin marketplace add dellanio/dellanio-iniciar-projeto
claude plugin install iniciar-projeto@dellanio-iniciar-projeto
```

Depois abra uma sessão nova e diga "quero criar um app", ou chame `/iniciar-projeto:iniciar-projeto`.

### Sessões do Claude Code na nuvem

Plugin instalado no seu computador não vai para a sessão na nuvem, e marketplace declarado pelo repositório não é adicionado lá. Use uma destas opções:

- Adicione o marketplace na sua conta em [claude.ai/customize/plugins](https://claude.ai/customize/plugins) e abra uma sessão nova.
- Ou grave a skill no projeto em que você trabalha e faça o commit:

```sh
mkdir -p .claude/skills/iniciar-projeto
curl -fsSL https://raw.githubusercontent.com/dellanio/dellanio-iniciar-projeto/main/skills/iniciar-projeto/SKILL.md -o .claude/skills/iniciar-projeto/SKILL.md
```

### Codex

```sh
codex plugin marketplace add dellanio/dellanio-iniciar-projeto
codex plugin add iniciar-projeto@dellanio-iniciar-projeto
```

Para tarefas do Codex na nuvem, grave a skill no projeto, em `.agents/skills/`:

```sh
mkdir -p .agents/skills/iniciar-projeto
curl -fsSL https://raw.githubusercontent.com/dellanio/dellanio-iniciar-projeto/main/skills/iniciar-projeto/SKILL.md -o .agents/skills/iniciar-projeto/SKILL.md
```

## O que ela pode rodar no seu computador

O primeiro passo instala ferramentas de terceiros que faltarem: [ai-memory](https://github.com/akitaonrails/ai-memory), [Superpowers](https://github.com/obra/superpowers), [UI UX Pro Max](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill) e [Impeccable](https://github.com/pbakaus/impeccable). Alguns desses comandos baixam e executam um script remoto. Confira antes e use os pedidos de permissão do seu agente.

## Suas notas (opcional)

A skill funciona sozinha. Se você mantém um vault de notas, indique o caminho no `CLAUDE.md` ou `AGENTS.md` global, ou em `SECOND_BRAIN_DIR`. As notas com o tópico `padrao-claude-code` passam então a valer acima das regras da skill. O vault só é lido.

## Desenvolvimento

```sh
python3 scripts/check.py
claude plugin validate . --strict
```

## Licença

[MIT](LICENSE)
