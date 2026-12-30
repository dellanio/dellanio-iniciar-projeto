<div align="center">

<img src="assets/icon.svg" alt="Ícone do iniciar-projeto" width="128" />

# iniciar-projeto

**Skill de início de projeto para Claude Code, Codex e Antigravity**

[![Claude Code](https://img.shields.io/badge/Claude%20Code-plugin-D97757.svg?style=flat)](#claude-code-no-seu-computador)
[![Codex](https://img.shields.io/badge/Codex-plugin-000000.svg?style=flat)](#codex)
[![Antigravity](https://img.shields.io/badge/Antigravity-plugin-4285F4.svg?style=flat)](#antigravity)
[![Idioma](https://img.shields.io/badge/Skill-pt--BR-009C3B.svg?style=flat)](skills/iniciar-projeto/SKILL.md)
[![License](https://img.shields.io/badge/License-MIT-green.svg?style=flat)](LICENSE)

*Antes da primeira linha de código: escopo, fases, critérios de aceite, visual, custos, segurança e limpeza.*

[English (README.md)](README.md)

</div>

---

## 🎯 O problema

Um pedido como "quero criar um app" costuma virar código antes de alguém decidir o que fica de fora, como saber que terminou, quem aprova o visual, o que é pago e o que pode ir para um repositório público.

## 💡 A solução

Quando você diz que quer começar, planejar ou retomar um projeto, o agente carrega esta skill. Ela confere as ferramentas, instala as que faltam e entrega um plano com campos obrigatórios, ajustado ao tipo do projeto.

## 🚀 O que ela faz

- 🧭 **Plano com 11 campos obrigatórios:** projeto, fora do escopo, fases com critério de aceite, visual, skills, assets e custo, segurança e publicação, limpeza, subagentes, perguntas e fontes.
- ❓ **No máximo três perguntas**, cada uma com uma recomendação. O resto vira premissa escrita.
- 🧱 **Regras por tipo:** sistema web ou site, jogo, app Android, programa Windows e publicação.
- 🎨 **Visual antes da tela:** referências reais e prévia aprovada antes do código.
- 🧹 **Fecha limpo:** temporários fora do repositório e estado em `HANDOFF.md`.
- 📝 **Suas regras por cima (opcional):** um vault de notas pode substituir as regras da skill.

## 🏗️ Como funciona

```mermaid
flowchart TD
    A["Você: quero criar um app"] --> B["Confere e instala as ferramentas que faltam"]
    B --> C{"Tem vault de notas?"}
    C -->|Sim| D["Regras das suas notas"]
    C -->|Não| E["Regras da skill para o tipo do projeto"]
    D --> F["Plano com 11 campos e até 3 perguntas"]
    E --> F
    F --> G["Especificação antes do código e prévia antes das telas"]
    G --> H["Uma branch e um PR por fase, com teste"]
```

---

## 📦 Instalar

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

### Antigravity

**CLI (`agy`):** instale direto do GitHub. O `agy` converte o formato de plugin do Claude Code na instalação (testado com a versão 1.6.6).

```sh
agy plugin install https://github.com/dellanio/dellanio-iniciar-projeto
agy plugin list
```

Abra uma sessão nova e diga "quero criar um app". Para chamar à mão, digite `/` e escolha `iniciar-projeto`.

**IDE, ou CLI sem plugin:** grave a skill num destes lugares ([documentação de skills](https://antigravity.google/docs/skills)):

| Alcance | Arquivo |
|---|---|
| Um projeto | `.agents/skills/iniciar-projeto/SKILL.md` (os comandos são os mesmos do Codex na nuvem, acima) |
| Todos os projetos | `~/.gemini/config/skills/iniciar-projeto/SKILL.md` |

---

## 🧪 Exemplos de uso

Escreva do seu jeito. Estes pedidos mostram o que a skill acrescenta em cada tipo de projeto.

| Tipo | O que você pede | O que a skill cobra no plano |
|---|---|---|
| 🌐 **Sistema web** | "Quero criar um sistema de agendamento para uma barbearia, com área do dono e do cliente." | TypeScript `strict`, regra crítica no banco, permissão conferida no servidor, teste de unidade e de navegador |
| 🖼️ **Site** | "Vamos fazer um site para a padaria do bairro, com cardápio e endereço." | Pilha mais simples que resolve, direções visuais diferentes, nada sensível na pasta pública, revisão no celular e no desktop |
| 🎮 **Jogo** | "Novo jogo: um shooter 3D curto de navegador, em Three.js." | Brief do jogo, lista de assets com licença e custo, simulação separada do desenho, números de impacto e aceite antes do código |
| 📱 **App Android** | "Quero um app Android para anotar despesas, que funcione sem internet." | Kotlin com Jetpack Compose e Material 3, chave de assinatura fora do repositório, só as permissões usadas, teste em aparelho |
| 🪟 **Programa Windows** | "Vou fazer um programinha de Windows que mostra o uso de CPU na bandeja." | Sem administrador, medição de CPU e memória em repouso, desinstalação limpa, teste em 100% e 150%, binário na release com `.sha256` |
| 🎬 **Vídeo** | "Quero criar um vídeo de 30 segundos apresentando meu app." | Regras gerais: escopo, fases, visual aprovado, licença e custo dos assets |
| 🧩 **Skill ou plugin** | "Quero criar uma skill que revisa mensagens de commit." | Regras gerais: procurar se já existe, especificação, fases com teste |
| 🔓 **Abrir o código** | "Quero deixar este repositório público." | Licença e arquivos padrão, nada de dado pessoal, scanner de segredos antes de abrir, publicação só com o seu OK |
| 🔁 **Retomar** | "Vamos retomar o projeto de onde parou." | Leitura de `CLAUDE.md`, `AGENTS.md`, `DESIGN.md` e `HANDOFF.md` antes do plano |

## ☁️ Prompt para uma sessão na nuvem

Cole este prompt para começar um projeto novo numa sessão na nuvem e preencha as três últimas linhas.

Abra a sessão no repositório do projeto, não no dellanio-iniciar-projeto. No Codex na nuvem, ligue o acesso à internet do ambiente, senão as instalações falham.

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

## ⚠️ O que ela pode rodar no seu computador

O primeiro passo instala ferramentas de terceiros que faltarem. Uma delas vem como script instalador remoto: a skill o baixa para um arquivo, para ser lido antes de rodar. Use os pedidos de permissão do seu agente.

| Ferramenta | Para quê |
|---|---|
| [ai-memory](https://github.com/akitaonrails/ai-memory) | Memória do projeto |
| [Superpowers](https://github.com/obra/superpowers) | Planejamento |
| [UI UX Pro Max](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill) | Construir interfaces |
| [Impeccable](https://github.com/pbakaus/impeccable) | Revisar layout |

## 📝 Suas notas (opcional)

A skill funciona sozinha. Se você mantém um vault de notas, indique o caminho no `CLAUDE.md` ou `AGENTS.md` global, ou em `SECOND_BRAIN_DIR`. As notas com o tópico `padrao-claude-code` passam então a valer acima das regras da skill. O vault só é lido.

## 🔒 Privacidade

A skill não tem código próprio que colete, grave ou envie dados: é um texto que o seu agente lê. Os comandos de instalação se conectam ao GitHub, ao npm e aos marketplaces de plugins, e cada ferramenta de terceiro tem os próprios termos; o ai-memory, por exemplo, grava a memória do projeto. Se você apontar um vault de notas, o agente lê as notas e envia o que leu ao provedor de modelo que você usa.

## 🚧 Limitações

- O texto da skill existe só em português do Brasil.
- Vídeo, skill e plugin recebem apenas as regras gerais.
- A tabela de instalação da skill traz comandos para Claude Code e Codex. No Antigravity, siga a documentação de cada ferramenta.
- Comandos de instalação de terceiros podem mudar; se um falhar, confira a documentação do projeto.
- O suporte nativo do ai-memory no Windows é experimental.
- O plano é orientação para um agente, e o resultado varia entre agentes.

## 🛠️ Build e testes

Não há o que compilar: o repositório tem Markdown, JSON e um ícone SVG.

```sh
python3 scripts/check.py
claude plugin validate . --strict
```

## 📄 Licença

Projeto sob a **licença MIT**. Veja o arquivo [LICENSE](LICENSE).
