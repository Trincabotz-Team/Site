# Relatório Técnico de Auditoria de Acessibilidade Digital & Conformidade WCAG 2.2 AA — Portal Trincabotz UFCI-MG

**Projeto:** Portal Oficial do Trincabotz UFCI-MG (antigo CEFET-MG)  
**Versão do Relatório:** 2.0 (Especificações Consolidada + Reexecução Integral da Bateria de Testes)  
**Data da Auditoria:** 26 de novembro de 2026 (`2026-11-26T18:37:12Z`)  
**Escopo Normativo:** W3C WCAG 2.0, 2.1 e 2.2 (Níveis A e AA + Boas Práticas WAI-ARIA 1.2), Lei Brasileira de Inclusão da Pessoa com Deficiência — LBI (Lei nº 13.146/2015, Art. 63), Modelo de Acessibilidade em Governo Eletrônico (eMAG 3.1) e ABNT NBR 17060.  
**Motor de Auditoria Automatizada & Funcional:** `axe-core 4.10.2` + Playwright Chromium (60 varreduras completas em contextos isolados + 8 suítes funcionais de comportamento WAI-ARIA/teclado/refluxo) em Desktop (`1400×920`), Mobile (`390×844`) e Refluxo Extremo (`320×640`), cobrindo todas as 7 rotas SPA (`#hero`, `#sobre`, `#projetos`, `#acoes`, `#parcerias`, `#equipe`, `#contato`), aba paralela `Visualizador 3D` (`#projects-3d-view`), 4 diálogos modais (`#robot-modal`, `#legal-modal`, `#cmd-palette-modal`, `#a11y-modal`) e os 3 modos assistivos (`Reduzir Animações`, `Alto Contraste AAA`, `Tipografia Ampliada 112,5%`) nos 3 temas visuais (`Noite / Dark`, `Meia-noite / OLED` e `Claro / Light`).

---

## 1. Sumário Executivo (Baseline vs. Pós-Implementação Revalidada)

| Indicador Técnico de Acessibilidade | Diagnóstico Inicial (Baseline) | Especificação Atual (Revalidado em 26/11/2026) |
| :--- | :--- | :--- |
| **Varreduras `axe-core` executadas** | 23 varreduras iniciais | **60 varreduras completas** (Desktop, Mobile, 3D, 4 Modais e Modos Assistivos × 3 Temas) |
| **Regras violadas no `axe-core` (`wcag2a`–`wcag22aa` + `best-practice`)** | **8 regras violadas** (+300 ocorrências no DOM) | **0 violações** (`60` regras distintas aprovadas com 100% de êxito) |
| **Violações Críticas (`select-name`, `button-name`)** | 2 regras críticas (seletores e botões sem nome acessível) | **0 violações críticas** |
| **Violações Sérias (`color-contrast` < 4,5:1)** | Falhas de `1,06:1` a `4,08:1` no Modo Claro, selos e palco 3D | **0 violações** (todos os textos `≥ 4,5:1` nos 3 temas; modo AAA opcional `≥ 7,0:1`) |
| **Violações Moderadas (`landmark-one-main`, `region`, `page-has-heading-one`, `heading-order`)** | 4 regras estruturais em todas as vistas secundárias | **0 violações** (landmarks completos e 1 `h1` visível sem saltos em cada uma das 7 vistas) |
| **Violações Menores (`image-redundant-alt`)** | 40+ ícones com `alt` idêntico ao texto adjacente | **0 violações** (`alt="" aria-hidden="true"` em ícones decorativos acompanhados de rótulo) |
| **Controles de formulário/busca rotulados (`<label for>`)** | 1 de 13 (`12` controles órfãos sem `<label for>`) | **13 de 13 controles rotulados** (`0` controles sem rótulo explícito) |
| **Regiões `<nav>` nomeadas (`aria-label` único)** | 0 de 3 (`3` `<nav>` sem rótulo) | **4 de 4 `<nav>` com `aria-label` exclusivo** + `aria-current="page"` sincronizado |
| **Cards de robôs operáveis por teclado (`WCAG 2.1.1`)** | 0 de 26 (`<div>` apenas com `onclick`) | **26 de 26 cards** com `role="button" tabindex="0"` + `Enter`/`Espaço` + retorno de foco |
| **Diálogos modais com WAI-ARIA + *Focus Trap* síncrono** | 2 de 3 parciais (`#robot-modal` sem `role="dialog"` nem *trap*) | **4 de 4 modais** com `role="dialog" aria-modal="true"`, foco imediato, *trap* `Tab` e restauração |
| **Refluxo sem rolagem horizontal a `320px` (`WCAG 1.4.10`)** | Não auditado formalmente | **Aprovado** (`scrollWidth: 320px` em viewport `320×640px`, `overflow-x: clip`) |
| **Painel de Preferências Assistivas & Declaração WCAG no site** | Ausente | **Ativo em produção** (`#a11y-modal` via Rodapé, `Ctrl+K` e `Alt+A`, com `8/8` testes funcionais aprovados) |

---

## 2. Histórico do Diagnóstico Inicial (Baseline Corrigido)

Na varredura inicial sobre o portal antes das intervenções, foram registradas **8 regras violadas no `axe-core`** e lacunas funcionais:

1. **`[CRÍTICO] select-name` (WCAG 4.1.2 / 1.3.1 — Nível A):** `#form-tier-select` e `#contact-subject-select` (além de outros 10 inputs/textareas) careciam de vínculo programático `<label for="...">`.
2. **`[CRÍTICO] button-name` (WCAG 4.1.2 — Nível A):** Botão de fechar `#robot-modal` e botão de imprimir `#legal-modal` em telas móveis não possuíam texto acessível nem `aria-label`.
3. **`[SÉRIO] color-contrast` (WCAG 1.4.3 — Nível AA):**
   - Aba ativa `#tab-btn-missao` no Modo Claro com razão `1,06:1` (`#FFFFFF` sobre `#F6F8FA`), devido à especificidade `(9,2,1)` do seletor global de botões sobrescrevendo `.active-principio-tab`.
   - Eyebrow `.hero-journey-card` no Modo Claro com `4,08:1` (`#EC3136` sobre `#161B33`).
   - Utilitários `.text-emerald-400` (`1,80:1`), `.text-amber-300/400/500` (`1,62:1`), `.text-sky-400` (`1,76:1`), `.text-slate-300` (`1,60:1`), selo `bg-sky-500/90` (`2,77:1`), eixos SVG `.trinca-evo-axis-label` (`2,75:1`) e HUD WebGL `#trinca-model-stage` no Modo Claro, além de `--color-text-subtle` (`#707580`) no Modo Meia-noite.
4. **`[MODERADO] landmark-one-main` & `region` (WCAG 1.3.1 / 2.4.1):** Seções `.spa-view` fora de `<main>` e botão flutuante `#cmd-palette-trigger` fora de landmark.
5. **`[MODERADO] page-has-heading-one` & `heading-order` (WCAG 1.3.1 / 2.4.6):** Ausência de `<h1>` visível nas 6 vistas secundárias e saltos `h2 → h4/h5` em `#sobre`, `#projetos`, `#acoes`, `#parcerias`, `#contato` e `<footer>`.
6. **`[MENOR] image-redundant-alt` (WCAG 1.1.1 — Boas Práticas):** 34 ícones de softwares e 6 logos Diamante repetiam no atributo `alt` o mesmo texto já presente no `<span>` do próprio link, e a trilha duplicada da esteira `.sponsor-marquee-track` recebia foco de teclado redundante.

---

## 3. Especificações Técnicas das Novas Implementações

### 3.1. Arquitetura de Landmarks, Salto Rápido e Anunciador Global
- **Link de Salto Rápido (*Skip Link* — WCAG 2.4.1):**
  - Elemento: `<a href="#main-content" class="skip-link" data-i18n="skip_to_main">Pular para o conteúdo principal</a>` inserido como primeiro filho interativo de `<body>`.
  - Comportamento: Posicionado fora da tela (`top: -120px; position: fixed; z-index: 10050`) e revelado instantaneamente ao receber foco (`:focus` / `:focus-visible` → `top: 0.875rem`), movendo o foco programático diretamente para `<main id="main-content" tabindex="-1">` sem recarregar a rota SPA.
- **Mapa Completo de Landmarks WAI-ARIA:**
  - `<header id="main-header">`: Cabeçalho fixo contendo `<nav aria-label="Navegação principal">` e o anunciador vivo `<div id="a11y-live-announcer" role="status" aria-live="polite" aria-atomic="true" class="sr-only"></div>`.
  - `<main id="main-content" tabindex="-1">`: Contêiner principal englobando todas as 7 seções `<section class="spa-view">`.
  - `<footer ...>`: Rodapé institucional com proteção de margem direita (`padding-right: 4.25rem` na barra inferior) para evitar qualquer sobreposição visual pelo botão flutuante de busca, e cabeçalhos `<h2>` com `word-break: normal; overflow-wrap: normal` impedindo quebras silábicas indevidas.
  - `<nav id="mobile-dock" aria-label="Navegação móvel inferior">`: Barra inferior responsiva (`< 768px`) com alvos mínimos aferidos de `44×47 px`.
  - `<aside aria-label="Atalho de busca global">`: Região semântica envolvendo `#cmd-palette-trigger`.
  - `<nav aria-label="Sumário das cláusulas jurídicas">` e `<nav aria-label="Sumário de acessibilidade">`: Navegações internas dos modais institucionais.
- **Sincronização de `aria-current="page"` e Região Viva (`WCAG 4.1.2 / 4.1.3`):**
  - `window.ativarPagina(pagina, origem)` atualiza simultaneamente `aria-current="page"` nos links ativos do cabeçalho desktop e da barra móvel `#mobile-dock`, removendo o atributo dos demais itens e anunciando a seção carregada em `#a11y-live-announcer`. Filter pills e busca de projetos anunciam dinamicamente a contagem filtrada (*"X projetos exibidos no catálogo"*).

### 3.2. Inventário Validado de Hierarquia de Títulos (`h1`–`h4`)
Cada vista SPA exibe exatamente **1 único `<h1>` visível** e progressão estritamente contínua (`skipped: false` em 100% das vistas):

| Vista SPA | `<h1>` Visível | Total de Títulos Visíveis (Vista + Rodapé) | Sequência Estrutural Inicial Verificada | Saltos de Nível |
| :--- | :---: | :---: | :--- | :---: |
| `#hero` (Início) | `1` | `18` | `h1 → h2 → h2 → h2 → h3 → h2 → h3...` | `0` (`false`) |
| `#sobre` (Sobre Nós & Evolução) | `1` | `22` | `h1 → h2 → h2 → h2 → h2 → h3 → h3...` | `0` (`false`) |
| `#projetos` (Catálogo + 3D) | `1` | `31` | `h1 → h2 → h2 → h2...` (cards em `h2`, status 3D em `<p>`) | `0` (`false`) |
| `#acoes` (Eventos) | `1` | `13` | `h1 → h2 → h2 → h2 → h2 → h3 → h3...` | `0` (`false`) |
| `#parcerias` (Parcerias) | `1` | `21` | `h1 → h2 → h2 → h3 → h3 → h3 → h3 → h2...` | `0` (`false`) |
| `#equipe` (Processo Seletivo) | `1` | `6` | `h1 → h2 → h2 → h2 → h2 → h2` | `0` (`false`) |
| `#contato` (Contato) | `1` | `11` | `h1 → h2 → h2 → h2 → h2 → h2...` | `0` (`false`) |

### 3.3. Especificação dos 13 Controles de Formulário e Busca (`100%` Rotulados)
Todos os `13` campos interativos do DOM possuem vínculo explícito `<label for="...">` + `id` + atributos `name`/`autocomplete` adequados (WCAG 1.3.5 / 3.3.2 / 4.1.2):
1. `#project-search-input` (`<label for="project-search-input" class="sr-only">`) + botão `#project-search-clear` (`aria-label="Limpar busca de projetos"`).
2. `#trinca-3d-select` (`<label for="trinca-3d-select">SELECIONAR ROBÔ</label>`).
3. `#part-company-input` (`autocomplete="organization"`).
4. `#part-rep-input` (`autocomplete="name"`).
5. `#part-email-input` (`type="email"`, `autocomplete="email"`).
6. `#form-tier-select` (`<label for="form-tier-select" class="sr-only">`).
7. `#part-msg-textarea` (`<label for="part-msg-textarea" class="sr-only">`).
8. `#contact-name-input` (`autocomplete="name"`, `<label for="contact-name-input">` visível).
9. `#contact-email-input` (`type="email"`, `autocomplete="email"`, `<label for="contact-email-input">` visível).
10. `#contact-phone-input` (`type="tel"`, `autocomplete="tel"`, `<label for="contact-phone-input">` visível).
11. `#contact-subject-select` (`<label for="contact-subject-select">` visível).
12. `#contact-msg-textarea` (`<label for="contact-msg-textarea">` visível).
13. `#cmd-palette-input` (`<label for="cmd-palette-input" class="sr-only">`).

### 3.4. Engenharia de Tokens de Contraste Tri-Modal + Modo AAA (`WCAG 1.4.3 / 1.4.6 / 1.4.11`)

| Contexto / Seletor | Modo Noite (`dark`) | Modo Meia-Noite (`midnight`) | Modo Claro (`light`) | Modo Alto Contraste (`html.a11y-high-contrast`) |
| :--- | :--- | :--- | :--- | :--- |
| `--color-bg` | `#0E1221` | `#000000` | `#F6F8FA` | `#05070E` / `#000000` / `#FFFFFF` |
| `--color-surface` | `#161B33` | `#08080A` | `#FFFFFF` | `#0B0F1D` / `#000000` / `#FFFFFF` |
| `--color-text-main` | `#F0F2F5` (`14,9:1`) | `#FFFFFF` (`21,0:1`) | `#0F172A` (`16,8:1`) | `#FFFFFF` / `#FFFFFF` / `#000000` (`≥ 19:1`) |
| `--color-text-subtle` / `.text-titanium-500` | `#94A0B4` (`≥ 5,3:1`) | `#949BA8` (`7,4:1`) | `#334155` (`10,4:1`) | `#E2E8F0` / `#E2E8F0` / `#0F172A` (`≥ 14:1`) |
| Abas ativas (`.active-principio-tab`, `[role="tab"][aria-selected="true"]`) | `#FFFFFF` em `#D62429` (`4,98:1`) | `#FFFFFF` em `#D62429` (`4,98:1`) | `#FFFFFF` em `#C81E23` (`5,74:1`) | `#FFFFFF` em `#A61419` (`7,26:1` no Claro) |
| Eyebrow `.hero-journey-card` | `#FFFFFF` em `#C81E23` (`≥ 5,74:1`) | `#FFFFFF` em `#C81E23` (`≥ 5,74:1`) | `#FF8A8E` em `#161B33` (`7,42:1`) | Mantém contraste `≥ 7,4:1` |
| Acentos `.text-emerald-400` / `.text-sky-400` / `.text-amber-*` no Claro | Tons luminosos em fundo escuro | Tons luminosos em fundo OLED | `#047857` (`5,48:1`) / `#0369A1` (`5,93:1`) / `#92400E` (`6,65:1`) | Reforçados sobre superfície sólida |

### 3.5. Especificação do Painel de Acessibilidade & Preferências Assistivas (`#a11y-modal`)
- **Pontos de Acesso:**
  1. Rodapé principal (`<footer>`): botão `Acessibilidade & Conformidade WCAG 2.2 AA` ao lado de `Termos de Uso & Privacidade (LGPD)` e item `Acessibilidade (WCAG)` na coluna *Navegação*.
  2. Busca Global (`Ctrl+K` / `⌘K` ou `/`): ação executável indexada em *Ações*.
  3. Atalho Global de Teclado: **`Alt + A`** (abre/fecha instantaneamente de qualquer seção).
- **Persistência Local Segura (LGPD Art. 7º — *Local-First*):**
  - Chave `tb_a11y_prefs` em `localStorage`, lida no `<head>` antes da primeira pintura (prevenindo *Flash of Unstyled/Animated Content*) e documentada na tabela de ciclo de vida de dados da Cláusula 4 do modal jurídico (`#legal-modal`).
- **Especificação Técnica das 3 Chaves (`role="switch"` com `aria-checked` e `aria-labelledby`):**
  1. **`reducedMotion` (`html.a11y-reduced-motion`):** Define `animation-duration: 0s !important; transition-duration: 0s !important; scroll-behavior: auto !important;`, oculta `#intro-preloader`, converte `.sponsor-marquee-track` em grade estática, interrompe o loop `requestAnimationFrame` de `#tri-mesh-canvas` (renderizando malha estática limpa), bloqueia rotações de texto *glitch* e ondas SVG nos cards, pausa autoplay do vídeo *reel* e desativa `controls.autoRotate` no Visualizador 3D. Respeita automaticamente `prefers-reduced-motion: reduce` do sistema operacional quando não há preferência salva.
  2. **`highContrast` (`html.a11y-high-contrast`):** Eleva contrastes de texto e bordas para o patamar **WCAG AAA (`≥ 7:1`)** nos três temas (`--color-border` elevado até `0.34–0.42` e `--color-primary: #A61419` no tema Claro).
  3. **`largeText` (`html.a11y-large-text` + `documentElement.style.fontSize = '112.5%'`):** Escala imediatamente a raiz tipográfica de `16px` para **`18px`** (`112,5%`) no mesmo *tick* síncrono, ampliando toda a interface baseada em `rem` sem quebra horizontal.

---

## 4. Resultados Detalhados da Nova Bateria de Testes (`26/11/2026`)

### 4.1. Matriz das 60 Varreduras Automatizadas (`axe-core 4.10.2`)

| Grupo de Varredura | Viewports Testados | Temas Testados | Escopos Auditados | Nº de Scans | Violações |
| :--- | :---: | :---: | :--- | :---: | :---: |
| **Vistas Desktop SPA + 3D** | `1400×920` | `dark`, `light`, `midnight` | `hero`, `sobre`, `projetos` (catálogo), `projetos-3d`, `acoes`, `parcerias`, `equipe`, `contato` | **24** | **0** |
| **Vistas Mobile SPA** | `390×844` | `dark`, `light`, `midnight` | `hero`, `sobre`, `projetos`, `acoes`, `parcerias`, `equipe`, `contato` | **21** | **0** |
| **Diálogos Modais Interativos** | `1400×920` | `dark`, `light`, `midnight` | `#robot-modal`, `#legal-modal`, `#cmd-palette-modal`, `#a11y-modal` | **12** | **0** |
| **Modos Assistivos Combinados** | `1400×920` | `dark`, `light`, `midnight` | `a11y-high-contrast` + `a11y-large-text` (`18px`) + `a11y-reduced-motion` ativos simultaneamente | **3** | **0** |
| **TOTAL CONSOLIDADO** | **Desktop + Mobile** | **3 Temas** | **Cobertura integral do DOM e estados dinâmicos** | **60** | **0** |

**60 Regras Distintas do `axe-core` Aprovadas Sem Falhas:**
`aria-allowed-attr`, `aria-allowed-role`, `aria-command-name`, `aria-conditional-attr`, `aria-deprecated-role`, `aria-dialog-name`, `aria-hidden-body`, `aria-hidden-focus`, `aria-input-field-name`, `aria-prohibited-attr`, `aria-required-attr`, `aria-required-children`, `aria-required-parent`, `aria-roles`, `aria-valid-attr`, `aria-valid-attr-value`, `autocomplete-valid`, `avoid-inline-spacing`, `button-name`, `bypass`, `color-contrast`, `document-title`, `duplicate-id-aria`, `empty-heading`, `empty-table-header`, `form-field-multiple-labels`, `frame-title`, `frame-title-unique`, `heading-order`, `html-has-lang`, `html-lang-valid`, `image-alt`, `image-redundant-alt`, `label`, `label-title-only`, `landmark-banner-is-top-level`, `landmark-complementary-is-top-level`, `landmark-contentinfo-is-top-level`, `landmark-main-is-top-level`, `landmark-no-duplicate-banner`, `landmark-no-duplicate-contentinfo`, `landmark-no-duplicate-main`, `landmark-one-main`, `landmark-unique`, `link-name`, `list`, `listitem`, `meta-viewport`, `meta-viewport-large`, `nested-interactive`, `page-has-heading-one`, `region`, `scrollable-region-focusable`, `select-name`, `skip-link`, `tabindex`, `table-duplicate-name`, `target-size`, `td-headers-attr`, `th-has-data-cells`.

### 4.2. Suíte de 8 Testes Funcionais Comportamentais (`8/8 PASS — 100%`)

| ID | Teste Funcional Automatizado (Playwright) | Critério WCAG 2.2 | Métrica Empírica Aferida | Resultado |
| :---: | :--- | :---: | :--- | :---: |
| **B1** | Fluxo de teclado do *Skip Link* (`Tab` → visível → `Enter` → foco em `#main-content`) | `2.4.1`, `2.4.7` | `isSkip: true`, `topPx: 3px` (visível no topo), `activeElement.id === "main-content"` | **PASS** |
| **B2** | Validação estrita de `<h1>` único e sequência sem saltos nas 7 rotas SPA | `1.3.1`, `2.4.6` | `h1Count === 1` e `skipped === false` em `7/7` rotas (`6` a `31` títulos visíveis por rota) | **PASS** |
| **B3** | Sincronia `aria-current="page"` (Desktop + Dock Mobile) e anúncio em `aria-live="polite"` | `4.1.2`, `4.1.3` | `desktopSobreCurrent: "page"`, `mobileSobreCurrent: "page"`, texto vivo anunciado | **PASS** |
| **B4** | Abertura de card `.project-card` via `Enter`, foco síncrono em `#robot-modal-close` e restauração via `Esc` | `2.1.1`, `2.4.3` | `26/26` cards focáveis; `focusedId: "robot-modal-close"`; `cardFocusRestored: true` | **PASS** |
| **B5** | Atalho `Alt+A`, chaves `role="switch"` (`18px` / AAA / Movimento), persistência `localStorage` e *Focus Trap* `Tab` | `1.4.4`, `1.4.6`, `2.1.2`, `2.2.2` | `focusedId: "a11y-modal-close"`, `rootFontPx: 18`, `wrappedToFirst: true`, `resetClean: true` | **PASS** |
| **B6** | Sincronização trilíngue do atributo `<html lang>` e tradução de rótulos assistivos (`PT`/`EN`/`ES`) | `3.1.1`, `3.1.2` | `lang="pt-BR"` ↔ `"en"` ↔ `"es"` e tradução imediata de `skip_to_main` e `footer_a11y` | **PASS** |
| **B7** | Refluxo responsivo em largura mínima de `320×640 px` sem rolagem horizontal | `1.4.10` | `clientWidth: 320px`, `scrollWidth: 320px` (`0px` de transbordo horizontal) | **PASS** |
| **B8** | Dimensão física mínima de áreas de toque e controles interativos | `2.5.8` | Dock Mobile `≥ 44×47 px` (padrão AAA `44px`); chaves assistivas `44×25 px` (`> 24×24 px` AA) | **PASS** |

---

## 5. Conclusão Técnica

Com as novas especificações implementadas e revalidadas em **60 varreduras `axe-core 4.10.2` (`0` violações)** e **8 suítes funcionais comportamentais (`8/8 PASS`)**, o portal oficial do **Trincabotz UFCI-MG** atende integralmente aos critérios de sucesso **Nível A e Nível AA da W3C WCAG 2.2**, ao **Art. 63 da Lei Brasileira de Inclusão (Lei nº 13.146/2015)**, à **ABNT NBR 17060** e ao **eMAG 3.1**, oferecendo ainda recursos opcionais de **Nível AAA** (Alto Contraste `≥ 7:1`, Tipografia Ampliada `112,5%` e Pausa Integral de Movimento) acessíveis diretamente pelo usuário.
