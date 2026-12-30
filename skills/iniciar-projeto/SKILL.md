---
name: iniciar-projeto
description: Use ANTES de superpowers:brainstorming e de qualquer outra skill sempre que o usuário falar em começar, criar, planejar ou retomar um projeto - "quero criar um app", "vou fazer um programinha", "por onde a gente começa", "novo jogo", "novo sistema", "plano de início" - seja sistema web, site, jogo, app Android, programa ou componente Windows, vídeo, skill ou plugin. Também ao criar repositório ou pasta de projeto e ao preparar um projeto para virar público.
---

# Iniciar Projeto

Esta skill vem primeiro: ela traz o padrão de início. Depois dela, use `superpowers:brainstorming` ou outra skill de processo se ainda faltar decidir o que construir.

Ela funciona sozinha. Se o projeto já existir, leia antes o `CLAUDE.md`, o `AGENTS.md`, o `DESIGN.md` e o `HANDOFF.md` dele: eles mandam sobre este padrão. O pedido do usuário também manda.

## 0. Instale as ferramentas (ao criar o projeto)

Confira primeiro o que já existe e instale só o que falta. Se uma instalação falhar, diga qual e siga com o plano.

| Ferramenta | Para quê | Instalar |
|---|---|---|
| [ai-memory](https://github.com/akitaonrails/ai-memory) | Memória do projeto | Baixe o instalador, leia e só então execute (veja abaixo); depois `ai-memory setup`. |
| [Superpowers](https://github.com/obra/superpowers) | Planejamento | Claude Code: `claude plugin install superpowers@claude-plugins-official`. Codex: `/plugins` e escolha superpowers. |
| [UI UX Pro Max](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill) | Construir UI e interfaces | Claude Code: `claude plugin marketplace add nextlevelbuilder/ui-ux-pro-max-skill` e `claude plugin install ui-ux-pro-max@ui-ux-pro-max-skill`. Codex: `npm install -g ui-ux-pro-max-cli` e `uipro init --ai codex`. |
| [Impeccable](https://github.com/pbakaus/impeccable) | Revisar layout | Na pasta do projeto: `npx impeccable install --providers=claude,codex --scope=project`. |

Instalador do ai-memory: nunca passe um script remoto direto para o shell. Baixe, confira o conteúdo, execute e apague o arquivo. Os endereços são `https://github.com/akitaonrails/ai-memory/releases/latest/download/` seguido de `install.sh` ou `install.ps1`.

- Linux, macOS e sessão na nuvem: `curl -fsSLo install-ai-memory.sh <endereço>` e, depois de ler, `sh install-ai-memory.sh`.
- Windows (suporte nativo experimental): `irm <endereço> -OutFile install-ai-memory.ps1` e, depois de ler, `powershell -ExecutionPolicy Bypass -File install-ai-memory.ps1`.

No Codex, aprove os hooks novos em `/hooks`. Se a ferramenta criar arquivos no projeto e o repositório for virar público, ponha essas pastas no `.gitignore`.

## 1. Padrão do usuário (opcional)

Se o usuário tiver um vault de notas (Second Brain) nesta máquina, ele manda sobre as regras da seção 3. Procure o caminho nas instruções globais dele (`CLAUDE.md` ou `AGENTS.md`) ou na variável `SECOND_BRAIN_DIR`. Se achar:

1. Busque nos arquivos `*.md` o tópico `^- padrao-claude-code$`.
2. Leia a nota de início de projeto, a de trabalho limpo e a do tipo do projeto.
3. Só leia o vault. Grave apenas se o usuário pedir, seguindo as regras do próprio vault.

Sem vault, siga a seção 3. Não peça para criar um.

## 2. Entregue o plano com estes campos

Todos são obrigatórios. Faça no máximo três perguntas, com a sua recomendação; no resto, escreva a premissa.

1. **Projeto**: tipo, público, se o repositório será público, pasta.
2. **Fora do escopo** da primeira versão.
3. **Fases**, cada uma com critério de aceite.
4. **Visual**: referências reais, ferramenta que cria, ferramenta que revisa e quando o usuário aprova a prévia.
5. **Skills e plugins** por fase, com os que faltam instalar e de onde.
6. **Assets e custo**: origem, licença e o que é pago e espera OK.
7. **Segurança e publicação**.
8. **Temporários e limpeza**: onde ficam e quem apaga.
9. **Subagentes**: o que vai para eles e o que fica na conversa.
10. **Perguntas** em aberto.
11. **Fontes usadas**: notas do vault ou "regras desta skill".

## 3. Regras por tipo

### Todo projeto

- Veja antes se o projeto já existe.
- Escreva a especificação antes do código: o que entra, o que fica fora, decisões travadas, critério de sucesso e fases.
- `git init -b main` e `.gitignore` completo antes do primeiro commit. `.env.example` com as chaves vazias.
- Segredo não entra em arquivo, log, nota nem conversa.
- Uma branch e um PR por fase. Cada fase fecha com teste; se tiver tela, com captura real.
- Número de versão e dependências travados.
- Temporário fica fora do repositório. Antes de dizer que terminou: confira `git status --short --ignored`, pare o que você abriu e apague o que você criou.
- Subagente para leitura larga, buscas, tarefas independentes e revisão sem viés; o resto faça direto. Dois agentes não editam o mesmo arquivo, e quem fez não dá a nota.
- Deixe o estado em `HANDOFF.md` para outra sessão continuar.
- Gasto, publicação, DNS, certificado e loja: peça antes.

### Interface (todo projeto com tela)

- Defina para quem é, o tamanho de tela e a ação principal. Desenhe os estados vazio, carregando, erro, sucesso, texto longo e tela estreita.
- Traga referências reais e direções visuais de fato diferentes. **Prévia aprovada vem antes do código da tela.**
- `ui-ux-pro-max` cria interface nova; Impeccable revisa a que existe. Se já houver `DESIGN.md` ou design system, ele manda.
- Reprova: cara de template ou de IA, número ou depoimento inventado, texto principal abaixo de 18 px, alvo de toque menor que 44×44 px, contraste abaixo de 4,5:1.
- Revise com capturas reais, de celular e desktop quando couber.

### Sistema web ou site

- Escolha a pilha mais simples que resolve e registre o motivo.
- TypeScript em modo `strict`.
- Regra que não pode falhar fica no banco; permissão é conferida no servidor em toda rota.
- Teste de unidade nas regras e de navegador no caminho principal.
- Meça o desempenho antes e depois de efeito pesado.
- Pasta pública de site estático não guarda nada sensível.

### Jogo

- Brief: fantasia, repetição central, pressão, fim e o que fica de fora. Um só diretor (uma skill conduzindo) por jogo.
- Para Three.js (3D no navegador) há as skills de [threejs-game-skills](https://github.com/majidmanzarpour/threejs-game-skills) e [threejs-skills](https://github.com/CloudAI-X/threejs-skills). Para 2D, Phaser. Na nuvem, as skills precisam estar no repositório.
- Lista de assets com origem, licença e custo, gerada cedo. Uma fase curta com acabamento final antes de multiplicar conteúdo.
- Jogo 3D com acabamento: todo objeto visível é `.glb` PBR validado. Faltou peça, pare e avise. Caixa cinza só em `prototype/`.
- Simulação separada do desenho, passo fixo, sorteio com semente e números em `data/*.json`.
- Sensação de impacto: clarão de acerto de 50 a 80 ms, hitstop de 20 a 50 ms, aviso de ataque de 0,35 a 0,7 s, volume salvo e opção de silenciar.
- Aceite escrito antes do código; não afrouxe teste para passar. Tente reprovar o jogo com capturas reais antes de entregar.

### App Android

- Kotlin com Jetpack Compose e Material 3, salvo motivo em contrário. Confira na documentação oficial o `minSdk` e o `targetSdk` atuais.
- Chave de assinatura fora do repositório. Dependências travadas e lint de release.
- Só as permissões que a função usa.
- Teste em aparelho ou emulador, com tema claro e escuro, texto longo e fonte grande. Se o aparelho tiver app duplicado ou perfil de trabalho, instale com `adb install -r --user 0`, para o app ficar só no perfil principal e não aparecer duas vezes.
- Loja e APK avulso têm assinaturas que podem não se atualizar um ao outro: decida antes. Envio para revisão só com OK.

### Programa ou componente Windows

- Escolha a pilha pelo tamanho do instalador e pelo que o programa precisa acessar (ex.: .NET ou Rust com Tauri 2). Utilitário pequeno: um executável portátil.
- Não exija administrador sem necessidade.
- Componente sempre ligado: meça CPU e memória em repouso.
- Log não guarda texto digitado, fala nem comando do usuário.
- Desinstalar remove arquivos, atalhos, tarefas agendadas e inicialização.
- Teste em escala de 100% e 150%, nos temas claro e escuro.
- Binário vai na release, com `.sha256`, nunca no Git. `.exe` baixado direto pode cair no SmartScreen: considere winget, Scoop ou Microsoft Store.

### Publicação (repositório que é ou vai virar público)

- Nasce privado, com `LICENSE`, `README.md` (e a tradução, se houver), `SECURITY.md`, `CONTRIBUTING.md`, Dependabot e CI com actions fixadas por SHA.
- E-mail de commit `noreply` do GitHub. Nada de dado pessoal, endereço de servidor ou caminho interno.
- Arquivos de agente (`.claude/`, `CLAUDE.md`, `AGENTS.md`, `.mcp.json`, prompts) ficam fora, salvo se forem o próprio produto ou o usuário decidir o contrário.
- Antes de abrir, rode um scanner de repositório e segredos (ex.: repo-guard) em ambiente isolado. Só aprovação sem ressalva libera; falha do scanner não é aprovação.
- Tornar público só com o OK do usuário. Depois ligue secret scanning, push protection, Dependabot e proteção da `main` e das tags.
- Segredo vazou: primeiro revogue a credencial, depois cuide do histórico.
