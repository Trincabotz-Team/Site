# Portal Oficial: Equipe Trincabotz UFCI-MG

Portal institucional, catálogo técnico de robôs e vitrine de parcerias da **Equipe Trincabotz UFCI-MG** (antigo CEFET-MG, Campus II · Nova Gameleira, Belo Horizonte, MG), desenvolvido em arquitetura estática autocontida (*zero-dependency client runtime*) com SPA multi-view, motor de temas tri-modal, internacionalização trilíngue (`pt` / `en` / `es`), Command Palette global (`Ctrl+K` / `⌘K` / `/`), Decap CMS (`/admin`) e Marco Jurídico LGPD integrado.

---

## Mapa de Documentação (Single Source of Truth)

| Documento | Escopo e Audiência | Link |
| :--- | :--- | :--- |
| **Manual de Design & Tokens** | Paleta tri-modal (Noite, OLED, Claro), tipografia, iconografia e física de animações | [`DESIGN.md`](./DESIGN.md) |
| **Histórico de Versões & Commits** | Registro semântico de versões e protocolo de *Conventional Commits* | [`CHANGELOG.md`](./CHANGELOG.md) |
| **Estudo de Caso Executivo** | Diagnóstico inicial, arquitetura de engenharia, impacto e lições aprendidas | [`docs/CASE_STUDY.md`](./docs/CASE_STUDY.md) |
| **Custódia de Legados** | Política de arquivamento e isolamento de protótipos e ativos antigos | [`assets/docs/legacy/README.md`](./assets/docs/legacy/README.md) |

---

## Arquitetura do Sistema

### 1. Pipeline de Build Autocontido
- **Gerador principal**: [`scripts/build_refined_site.py`](./scripts/build_refined_site.py)
- **Dados estruturados**: [`trincabotz_data.json`](./trincabotz_data.json) (catálogo de robôs, histórico e metadados)
- **CSS compilado**: [`assets/css/styles.css`](./assets/css/styles.css)
- **Artefato de produção**: [`index.html`](./index.html) (HTML único com CSS inlined para carregamento instantâneo e suporte offline/PWA via [`manifest.json`](./manifest.json) e [`sw.js`](./sw.js)).

Para reconstruir o site após qualquer alteração em [`scripts/build_refined_site.py`](./scripts/build_refined_site.py):

```bash
python3 scripts/build_refined_site.py
```

### 2. Subsistemas Implementados
- **Roteador SPA Unificado (`window.ativarPagina(pagina, origem)`)**:
  - Controla as visões principais (`hero`, `sobre`, `projetos`, `acoes`, `contato`, `parcerias`, `ps`).
  - Mantém sincronizados o menu desktop (`header nav`), a barra de navegação inferior mobile (`#mobile-dock`), o histórico da URL (`history.pushState`) e o feedback tátil (`navigator.vibrate(8)` em toques na dock mobile).
- **Diretrizes Visuais e Microcopy**:
  - **Zero travessões (`—` / `–`)**: uso exclusivo de vírgula, ponto mediano (`·`), dois-pontos (`:`) ou hífen simples (`-`).
  - **Tema Claro**: cards em *liquid glass* branco (`bg-surface/90` com contraste elevado) e texto escuro.
  - **Borda Animada**: traço SVG sincronizado (`.division-border-trace`) nos cards de Divisões e nos robôs principais (`Cronos`, `Astérion`, `Cáragor`) respeitando o `border-radius` real de cada card.
  - **Contato & Eventos**: quadro Kanban, FAQ interativo, botões sociais padronizados, localizações com link direto para o Google Maps e gerenciamento de conteúdo via Decap CMS (`/admin`).
- **Motor de Temas Tri-Modal (`THEME_ENGINE`)**:
  - Alternância instantânea entre **Noite** (`#0E1221`, padrão), **Meia-noite / OLED** (`#000000`) e **Claro** (`#F6F8FA`), com persistência local em `localStorage` (`trincabotz_theme`).
- **Internacionalização Trilíngue (`BR` / `EN` / `ES`)**:
  - Dicionário reativo em memória (`I18N`) com tradução de interface, barra inferior mobile, placeholders, e-mails de patrocínio (`buildSponsorMailto`) e mensagens WhatsApp (`buildWhatsappUrl`).
- **Command Palette / Busca Global (`#cmd-palette-modal`)**:
  - Acionada por `Ctrl+K`, `⌘K`, `/` ou pelo botão `#cmd-palette-trigger` no cabeçalho.
  - Indexação preguiçosa (*Lazy Indexing* na primeira abertura ou via `requestIdleCallback`), normalização sem acentos (`normalize('NFD')`), busca categorizada (**Seções**, **Ações**, **Robôs**), destaque com `<mark class="search-hl">`, navegação por teclado (`ArrowUp`/`ArrowDown`/`Enter`), Focus Trap (`Tab`/`Shift+Tab`) e estado vazio informativo.
- **Marco Jurídico: Termos de Uso, Privacidade & LGPD (`#legal-modal`)**:
  - Acessível pelo rodapé e pela Command Palette.
  - Estruturado nas 8 cláusulas canônicas (Natureza/HTTPS, Disclaimer de Não-Oficialidade do CEFET-MG, Lei de Acesso à Informação, Tabela de Ciclo de Vida LGPD *Local-First*, Marco Civil Art. 19, Direitos Autorais, Limitação de Responsabilidade e Foro/DPO).
  - Inclui sumário lateral fixo com Scrollspy e folha de estilo `@media print` dedicada (`Imprimir / PDF`).

---

## Estrutura de Diretórios

```text
.
├── index.html                   # Artefato de produção gerado (autocontido)
├── manifest.json                # Manifesto PWA
├── sw.js                        # Service Worker
├── trincabotz_data.json         # Base estruturada de projetos/robôs
├── DESIGN.md                    # Manual de Identidade Visual e Design System
├── CHANGELOG.md                 # Registro de versões e protocolo de commits
├── docs/
│   └── CASE_STUDY.md            # Estudo de caso executivo / portfólio
├── scripts/
│   └── build_refined_site.py    # Gerador principal do site estático
└── assets/
    ├── css/styles.css           # CSS Tailwind compilado base
    ├── docs/
    │   ├── legacy/              # Custódia isolada de arquivos descontinuados
    │   ├── midia_kit_trincabotz.pdf
    │   └── proposta_parceria_trincabotz_2025.pdf
    ├── logos/                   # Identidade visual Trincabotz (inline, preloader)
    ├── patrocinadores/          # Logos normalizadas (Treffer, Kaishin, S4E, Carbotech, etc.)
    ├── robos/                   # Fotos e galeria técnica dos robôs
    ├── software/                # Ícones das ferramentas (Altium, SolidWorks, CapCut, etc.)
    └── videos/                  # Hero Reel MP4
```
