# Roadmap 2026–2027 — Evolução do Site Oficial & Trilha Completa de Adaptação Mobile-First do Trincabotz

> **Projeto:** Plano Diretor de Produto, Engenharia Web, Mobile UX e Monetização — Trincabotz UFCI-MG (NEAC)  
> **Responsável:** João Gabriel — Área de Gestão e Marketing  
> **Origem Estratégica:** Derivado diretamente do [Discovery 01 — Benchmark 20 Equipes](01_DISCOVERY_BENCHMARK_20_EQUIPES_PRODUTO_UX.md), do [Discovery 02 — Clube de Assinaturas PF](02_DISCOVERY_CLUBES_ASSINATURA_NEGOCIO_PERSONAS.md) e da **Auditoria Forense Mobile ao Vivo** executada no `index.html` atual em `390×844` (iPhone), `360×800` (Android padrão) e `768×1024` (Tablet).

---

## 1. Diagnóstico Forense do Site Atual no Mobile (Ponto de Partida Real)

Antes de construir novas features, auditamos o portal atual do Trincabotz diretamente no navegador móvel (`Playwright Mobile Emulation — 390×844 e 360×800`). Embora o site atual seja exemplar no Desktop e já conte com **conformidade WCAG 2.2 AA (`0` violações axe-core)** e **zero overflow horizontal global**, a auditoria revelou **7 gargalos críticos de experiência mobile e performance 4G** que precisam liderar a Onda 1 do Roadmap:

![Auditoria Forense Mobile do Trincabotz](assets/charts/chart_07_mobile_audit_scorecard.png)

### Evidências Visuais Reais Capturadas em `390×844` (iPhone)

| Tela Mobile Auditada | Defeitos Concretos Identificados na Captura Real | Impacto no Negócio & UX |
| :--- | :--- | :--- |
| ![Mobile Hero](assets/prints/mobile_trinca_hero.png) | **1. Topo cortado e sem marca:** O header mobile oculta/desloca a logo do Trincabotz e **corta o botão vermelho `NOS APOIE`** na borda direita.<br/>**2. Dock inferior superlotado:** 7 itens (`INÍCIO` a `CONTATO`) espremidos em `390px` (caem para `45px` de largura em `360px` — violando a regra de ouro de max. 5 abas de Apple HIG / Material 3).<br/>**3. FAB vermelho invasivo:** A lupa flutuante sobrepõe o KPI `+23.384`.<br/>**4. Inconsistência de copy:** Card exibe **`DESDE 1994`** em vez de **`2004`** (ano real de fundação como ROBOCEFET). | Perda de confiança imediata em acessos vindos do **Instagram Bio** e **QR Codes em competições** (que representam ~75%–85% do tráfego real!). |
| ![Mobile Gráfico](assets/prints/mobile_trinca_grafico.png) | **5. Gráfico de Troféus desconectado no mobile:** Na abertura mobile, o gráfico mostra apenas `2005–2011` enquanto o card abaixo exibe **`2025`** (o ponto selecionado fica escondido fora da tela à direita!).<br/>**6. `58 de 66` elementos interativos `< 44×44 px`** na seção `#sobre` (pontos/chips do gráfico pequenos demais para polegar).<br/>**7. Copy de desktop:** *"Clique ou passe o cursor sobre um ponto"* em tela touch. | Usuário no celular não consegue explorar o histórico oficial de 94 troféus com conforto. |
| ![Mobile Projetos](assets/prints/mobile_trinca_projetos.png) | **8. Aba de 3D cortada:** O seletor principal corta **`VISUALIZADOR 3D`** pela metade (`VISUALIZADO`).<br/>**9. Fadiga extrema de scroll:** `#projetos` atinge **`12.700 px` (`15,0 telas de iPhone`)** empilhando todos os 26 robôs sem paginação ou grid compacto. | Abandono antes de o visitante descobrir o Visualizador 3D ou os robôs de destaque. |
| ![Mobile Lab 3D](assets/prints/mobile_trinca_lab3d.png) | **10. Bomba de banda 4G (CRÍTICO P0!):** O pacote `assets/` soma **`161,2 MB`**, liderado por **`asterion_rcx_2026.glb.js` (`35,1 MB`)**, **`hero_reel.mp4` (`33,7 MB`)**, **`asterion_rcx_2026.glb` (`26,3 MB`)** e PDFs de **`8,6 MB` e `8,2 MB`**! Além disso, o monólito `index.html` pesa **`712 KB`**. | Travamento de memória (OOM) em Androids intermediários, espera >15s em 4G de ginásio e nota vermelha em Core Web Vitals (LCP). |

---

## 2. Visão Geral do Roadmap em 4 Ondas (12 Meses)

O plano foi desenhado para **gerar valor visível desde o Mês 1**, respeitando a rotina real de uma equipe universitária (provas, entregas de semestre e picos de preparação para a RCX/Winter Challenge):

```mermaid
flowchart LR
    subgraph Q1["ONDA 1 · Meses 1–3<br/>Fundações Mobile-First & Quick Wins"]
        direction TB
        A1["M1: Header Mobile + Dock 5 Abas<br/>+ Correção 2004 & Tabs"]
        A2["M2: Compressão 3D Draco (<2,5MB)<br/>+ Vídeo Mobile + Lazy Load"]
        A3["M3: Top Banner Dinâmico + Countdown<br/>+ Newsletter + Mídia Kit Web"]
        A1 --> A2 --> A3
    end

    subgraph Q2["ONDA 2 · Meses 4–6<br/>Receita Recorrente (Clube) & Autoridade"]
        direction TB
        B1["Clube Trinca /clube<br/>(Checkout Asaas/Stripe Pix Auto)"]
        B2["Diário de Bordo SEO (Blog)<br/>+ CMS Leve em JSON"]
        B3["Hub Alumni & Diretoria<br/>+ VLibras Sob Demanda"]
        B1 --> B2 --> B3
    end

    subgraph Q3["ONDA 3 · Meses 7–9<br/>Escala de Comunidade, Merch & Arena"]
        direction TB
        C1["Lojinha Drops de Temporada<br/>(Desconto Sócio Integrado)"]
        C2["Trinca Open Lab<br/>(Tutoriais, PCBs & CADs)"]
        C3["Modo Competição Ao Vivo<br/>+ PWA Offline p/ Ginásios"]
        C1 --> C2 --> C3
    end

    subgraph Q4["ONDA 4 · Meses 10–12<br/>Ecossistema & Portal do Sócio"]
        direction TB
        D1["Portal Área do Sócio (Login)<br/>Mural, Votações & Carência"]
        D2["Comparador Head-to-Head Robôs<br/>+ Segundo Modelo 3D (Cáragor)"]
        D3["Telemetria Analytics + Ciclo 2027"]
        D1 --> D2 --> D3
    end

    Q1 --> Q2 --> Q3 --> Q4
```

---

## 3. Trilha Dedicada de Adaptação Mobile-First (Especificação Técnica)

Como **mais de 75% dos acessos** vindos de Instagram, WhatsApp, LinkedIn e QR Codes em competições ocorrem em smartphones, toda entrega do Roadmap obedece a **6 pilares obrigatórios de engenharia mobile**:

### Pilar M1 — Navegação "Thumb-Zone" (Header Limpo + Bottom Dock de 5 Abas + Bottom Sheet)
- **Header Mobile (`≤ 56px` altura):** Apenas **Logo oficial do Trincabotz** à esquerda + **1 botão primário limpo `Apoiar`** à direita (sem espremer seletor de idioma, tema e `Seja Membro` na mesma linha!).
- **Bottom Dock Redesenho (5 itens fixos com largura `≥ 72px` em `360px`):**
  1. **Início** (`#hero`)
  2. **Robôs** (`#projetos` + Lab 3D)
  3. **Clube** (`/clube` — destaque sutil crimson para monetização PF!)
  4. **Parceiros** (`#parcerias` — B2B)
  5. **Mais ☰** → Abre um **Bottom Sheet nativo** contendo: *Sobre & Troféus*, *Ações Sociais*, *Equipe & Alumni*, *Contato*, *Busca Rápida*, *Idioma (`PT/EN/ES`)*, *Tema (`Dark/Midnight/Light`)* e *Acessibilidade WCAG*.
- **Fim do FAB Flutuante Invasivo:** A lupa de busca passa para o topo do Bottom Sheet e para a barra do catálogo — liberando 100% da área útil da tela no mobile!

### Pilar M2 — Dieta Radical de Performance 4G (Corte de `>92%` no Payload Mobile)

| Ativo Atual | Peso Atual Medido | Ação de Engenharia Mobile | Peso Meta Mobile | Ganho |
| :--- | :---: | :--- | :---: | :---: |
| `asterion_rcx_2026.glb.js` + `.glb` | **35,1 MB / 26,3 MB** | Comprimir malha com **`gltf-transform` + Draco/Meshopt**, remover versão Base64 `.glb.js` e aplicar **Tap-to-Load 3D** (exibe poster WebP nítido + botão *"Carregar 3D Interativo (1,9 MB)"*) | **≤ 2,2 MB** *(sob demanda)* | **-93,7%** |
| `hero_reel.mp4` | **33,7 MB** | Gerar versão mobile `720p H.264/VP9` (`12s` loop, sem áudio, `<2,2 MB`) servida via media query/JS; em conexões lentas (`navigator.connection.saveData`), exibir **poster WebP `<180 KB`** | **≤ 2,2 MB** *(ou 180 KB em 3G)* | **-93,5%** |
| `midia_kit` & `proposta_2025` PDFs | **8,6 MB + 8,2 MB** | Otimizar compressão de imagens nos PDFs (`Ghostscript / ebook 150dpi`) **+** criar **Resumo Web Interativo B2B** que carrega instantaneamente no celular | **≤ 1,8 MB/PDF** *(+ Web 0,1 MB)* | **-79%** |
| `index.html` (Monólito) | **712 KB** | Extrair catálogos (`robots.json`, `history.json`, `i18n.json`) para arquivos externos cacheados com `fetch()` + `loading="lazy"` + conversão de fotos para **WebP/AVIF** (`srcset` responsivo) | **≤ 140 KB** *(HTML inicial)* | **-80%** |

### Pilar M3 — Reconstrução Touch do Gráfico de Troféus (`#sobre`)
- **Auto-scroll para o presente:** Ao renderizar em `< 768px`, o container do gráfico abre já posicionado no **extremo direito (`2022–2026`)**, exibindo o ano selecionado (`2025/2026`) em destaque imediato!
- **Alvos de toque `≥ 44×44 px`:** Substituir os pontos minúsculos no SVG por **área de toque invisível (`hit-area` de `44×44 px`)** sobre cada ano + **carrossel horizontal de chips de temporada** acima do card de detalhes, eliminando os **58 alvos `<44px`** auditados!
- **Microcopy adaptativa:** Alterar dinamicamente para *"Toque em um ano ou arraste para o lado"* em dispositivos `pointer: coarse`.
- **Abas em 1 linha compacta:** Trocar os 4 botões empilhados verticalmente por uma **barra segmentada horizontal deslizável (`overflow-x: auto; scroll-snap-type: x mandatory`)**, economizando ~200px verticais.

### Pilar M4 — Catálogo de Robôs Mobile Sem Fadiga de Scroll (`#projetos`)
- Corrigir a barra de abas `Catálogo (26)` | `Lab 3D` para **grid 50% / 50% com texto abreviado no mobile (`Robôs (26)` | `Lab 3D`)**, acabando com o corte `VISUALIZADO`.
- Exibir **6 robôs iniciais + botão "Ver mais (20)"** ou **carrossel por categoria** (`Combate` / `Autônomos` / `Sumô` / `Hardware`), derrubando a altura mobile de **`12.700 px (15 telas)`** para **`≤ 3.800 px (~4,5 telas)`**!
- Adicionar **gesto swipe (arrastar lateral)** na galeria de fotos dentro do Modal de Robôs + botão fechar fixo de `48×48 px`.

### Pilar M5 — Conversão B2B & Checkout Clube Mobile-First
- **Tabela de Cotas B2B (`#parcerias`):** Em `< 768px`, substituir tabela larga por **seletor de cota em abas (`Bronze | Prata | Ouro | Diamante`)** exibindo 1 card completo por vez com CTA direto para WhatsApp comercial!
- **Checkout do Clube Trinca (`/clube`):** Fluxo em **no máximo 3 toques no celular**: *Escolhe Categoria de Peso → Copia/Autoriza Pix Automático (ou Apple Pay / Cartão) → Tela de Boas-Vindas + Botão Entrar na Comunidade*.

### Pilar M6 — PWA Offline para Ginásios de Competição
- Aproveitar `manifest.json` e `js/core/pwa-init.js` já existentes adicionando um **Service Worker (`sw.js`)** leve que faz pré-cache da casca do site, fichas dos robôs da temporada e Mídia Kit resumido — assim, mesmo quando o 4G morre dentro do pavilhão da RCX ou Campus Party, **o membro da equipe ainda consegue apresentar o site, os troféus e o QR Code do Clube para patrocinadores e visitantes!**

---

## 4. Plano Detalhado por Trimestre & Sprints (Backlog Executável)

### Onda 1 · Q1 (Meses 1–3) — Adaptação Mobile P0, Performance 4G & Quick Wins de Conversão

| Sprint | Duração | Entregáveis Técnicos & de Produto | Responsável Principal | Critério de Aceite (DoD) |
| :--- | :---: | :--- | :--- | :--- |
| **S1.1** | Sem 1–2 | **Hotfix Mobile Header, Dock 5-Abas + Bottom Sheet & Correção `2004`**; corrigir corte `VISUALIZADO` e remover FAB sobreposto; auditar `360×800` e `390×844` | Dev Front-end + Design | 0 cortes visuais em `360px` e `390px`; 100% WCAG AA mantido (`0` erros axe-core) |
| **S1.2** | Sem 3–4 | **Dieta 4G:** Compressão Draco do Astérion (`<2,2 MB`) + Tap-to-Load 3D; vídeo Hero mobile (`<2,2 MB`) + poster WebP; PDFs comprimidos (`<2 MB`) | Dev Front-end + Mídia | LCP Mobile `< 2,5s` em simulação Fast 4G; Lighthouse Performance Mobile `≥ 85` |
| **S1.3** | Sem 5–6 | **Gráfico de Troféus Mobile-Native + Catálogo Paginado** (auto-scroll 2025/26, alvos `≥44px`, `#projetos` reduzido de 15 para `<5` telas) | Dev Front-end | `0` alvos `<44px` críticos em `#sobre` e `#hero`; swipe fluido na galeria |
| **S1.4** | Sem 7–10 | **Top Announcement Bar JSON + Countdown Próxima Competição + Faixa Newsletter + Cards Mobile B2B + Mídia Kit Web Interativo** | Gestão/Mkt (João Gabriel) + Dev | Banner editável sem tocar HTML; captura de leads gravando em planilha/Brevo/Resend |
| **S1.5** | Sem 11–12 | **Preparação Jurídica & Gateway do Clube** (benchmark interno Fórmula CEFAST, consulta Fundação CEFETMINAS/Associação, sandbox Asaas/Stripe) | Gestão/Mkt + Capitania | CNPJ/convênio definido e cobrança teste recorrente de R$ 1 aprovada |

### Onda 2 · Q2 (Meses 4–6) — Lançamento do Clube Trinca, Blog SEO & Hub Alumni

| Sprint | Duração | Entregáveis Técnicos & de Produto | Responsável Principal | Critério de Aceite (DoD) |
| :--- | :---: | :--- | :--- | :--- |
| **S2.1** | Sem 13–16 | **Lançamento Página `/clube` (Clube Trinca)** com 4 categorias de peso + Patrono Anual, barra de metas transparente, FAQ anti-dúvidas e checkout Pix Automático/Cartão | Gestão/Mkt + Dev | Fluxo de assinatura em ≤ 3 toques no mobile; e-mail de boas-vindas automático |
| **S2.2** | Sem 17–18 | **Campanha "Lote Fundadores"** (pré-lançamento Alumni + Pais) + **Mural de Apoiadores Dinâmico** no site | Gestão/Mkt (João Gabriel) | Meta inicial de **25–40 assinantes fundadores** ativos |
| **S2.3** | Sem 19–22 | **Diário de Bordo / Blog SEO + Sala de Imprensa** alimentado por JSON/Markdown (URLs próprias indexáveis + meta tags OpenGraph para compartilhamento rico no WhatsApp/LinkedIn) | Gestão/Mkt + Dev | Primeiros 6 artigos publicados (história, preparação RCX, engenharia Hardox, PS) |
| **S2.4** | Sem 23–24 | **Hub Alumni ("Onde Estão os Ex-Trincabotz") + Diretoria Expandida + Widget VLibras Sob Demanda** | Gestão/Mkt + Dev | Mínimo 15 perfis de Alumni mapeados com empresas/cursos; VLibras sem impacto no LCP |

### Onda 3 · Q3 (Meses 7–9) — Lojinha Drops, Trinca Open Lab & Modo Competição Ao Vivo

| Sprint | Duração | Entregáveis Técnicos & de Produto | Responsável Principal | Critério de Aceite (DoD) |
| :--- | :---: | :--- | :--- | :--- |
| **S3.1** | Sem 25–28 | **Lojinha Oficial (1º Drop Pré-Competição):** vitrine no site integrada a checkout leve (Nuvemshop / Asaas Link / Pix) com cupom automático de `10%–20% OFF` para Sócios | Gestão/Mkt + Design | Venda por pré-venda/lote limitado (risco zero de estoque encalhado) |
| **S3.2** | Sem 29–32 | **Trinca Open Lab (Biblioteca Técnica):** primeiros 3 guias/artigos open-source (PCBs de potência, segurança LiPo/combate, introdução a robótica competitiva) + link GitHub | Diretoria Técnica (Mec/Eletr) + Mkt | 1º Guia PDF funcionando como Lead Magnet na Newsletter (crescimento orgânico) |
| **S3.3** | Sem 33–36 | **Modo Competição Ao Vivo ("Arena Live Hub") + PWA Offline (`sw.js`)** ativável por flag JSON durante eventos RCX/Winter Challenge + Placa QR Code de Box | Dev + Mídia | Site acessível offline no ginásio; captura de novos seguidores/sócios direto da arquibancada |

### Onda 4 · Q4 (Meses 10–12) — Maturidade de Produto & Escala 2027

| Sprint | Duração | Entregáveis Técnicos & de Produto | Responsável Principal | Critério de Aceite (DoD) |
| :--- | :---: | :--- | :--- | :--- |
| **S4.1** | Sem 37–40 | **Portal Área do Sócio (Login leve / Magic Link)** *(gatilho: ativar somente ao superar **80–100 assinantes ativos**)* — painel com meses acumulados (carência de brindes), votações exclusivas e mural | Dev Full-stack | Assinante consulta status, renova/faz upgrade e vota em pautas sem depender de planilha manual |
| **S4.2** | Sem 41–44 | **Comparador Head-to-Head de Robôs + 2º Modelo 3D Draco (`Cáragor` ou novo robô 2026/27)** | Dev + Mecânica (CAD) | Comparação lado a lado responsiva no mobile e desktop |
| **S4.3** | Sem 45–48 | **Revisão Anual de Analytics, Relatório Anual de Transparência (Clube + B2B) & Planejamento 2027** | João Gabriel + Capitania | Retrospectiva publicada no site elevando renovação anual de patrocinadores e sócios |

---

## 5. Painel de KPIs & Metas Mensuráveis (Como Medir Sucesso)

| Pilar | Indicador (KPI) | Baseline Atual (Nov/2026) | Meta Q1 (Mobile) | Meta Q2 (Clube + SEO) | Meta Q4 (12 Meses) |
| :--- | :--- | :---: | :---: | :---: | :---: |
| **Performance Mobile** | LCP em Mobile 4G (`Lighthouse`) | Crítico (`>8s` c/ vídeo/3D) | **`< 2,5 s`** | `< 2,2 s` | `< 2,0 s` |
| **Performance Mobile** | Peso inicial carregado na Home Mobile | `> 34 MB` (vídeo) / `712 KB` HTML | **`< 2,5 MB` total** | `< 2,0 MB` total | `< 1,8 MB` total |
| **Mobile UX & A11y** | Alvos de toque `<44px` críticos / Erros WCAG AA | `76` alvos `<44px` · `0` WCAG | **`0` críticos · `0` WCAG** | `0` · `+VLibras` | `0` · WCAG 2.2 AA+ |
| **Monetização PF** | Assinantes Ativos no **Clube Trinca** | `0` | Piloto pronto | **40–60 ativos** | **110–125 ativos** *(cenário realista)* |
| **Monetização PF** | Receita Líquida Mensal (Net MRR) | `R$ 0` | `R$ 0` *(setup)* | **R$ 1.500–R$ 2.300** | **R$ 4.200–R$ 4.800/mês** |
| **Base Própria (Mkt)** | Inscritos na Newsletter + Leads Qualificados | `0` | `80+` | `250+` | **`600+` contatos** |
| **Aquisição Orgânica** | Tráfego Orgânico Google (visitas/mês) | Baixo (SPA sem blog) | Base técnica SEO | `+80%` | **`+250%` via Blog & Open Lab** |
| **Conversão B2B** | Pedidos de Reunião / Cliques Mídia Kit B2B | Não rastreado (GA/UTM) | Rastreamento ativo | `+30%` leads B2B | **`+60%` leads qualificados** |

---

## 6. Matriz de Governança & Papéis na Equipe (Quem Faz o Quê)

Para garantir execução sem sobrecarregar nenhum membro em período de provas:

- **João Gabriel — Gestão & Marketing (Product Owner do Portal & Clube):**
  - Dono da priorização do Roadmap, régua editorial (Newsletter, Diário de Bordo, Campanhas Alumni/Pais), interface jurídica (reunião Fórmula CEFAST / Fundação CEFETMINAS), gestão da comunidade de sócios e relatório trimestral de transparência.
- **Capitania Geral (Rian Victor & Capitães de Frente — Sponsors Executivos):**
  - Aprovação de modelo jurídico/financeiro do Clube, validação das contrapartidas técnicas (*Day Experience*, nomes nos robôs, disponibilização de Relíquias de Combate) e mobilização dos membros na semana de lançamento.
- **Dev / Engenharia Web (1–2 membros voluntários ou sprint dedicada com suporte de IA):**
  - Execução da Trilha Mobile-First (Q1), extração de dados para JSON (CMS leve), integração do checkout Asaas/Stripe (Q2) e PWA Offline (Q3).
- **Diretorias de Mecânica & Eletrônica (Provedores de Ativos):**
  - Exportação de malhas 3D simplificadas para compressão Draco, reserva das peças danificadas de arena (*Relíquias de Combate*) e revisão técnica dos artigos do *Trinca Open Lab*.

---

## 7. Próximas 3 Decisões Imediatas para a Reunião com os Capitães

1. **Aprovar a Onda 1 (Adaptação Mobile P0 + Dieta 4G):** Autorizar imediatamente o sprint de correção do header mobile, dock de 5 abas, gráfico mobile, correção `1994 → 2004` e compressão do vídeo/3D (`<2,5 MB`).
2. **Escolher o Modelo Inicial do Clube Trinca:** Aprovar o lançamento pela **Proposta Principal (4 Categorias de Peso + Carência 6m)** ou pela **Alternativa A (Piloto Lean Digital 60 dias)** — e autorizar João Gabriel a agendar a reunião de benchmarking interno com a **Fórmula CEFAST** e consulta à **Fundação CEFETMINAS**.
3. **Definir o Calendário Editorial Mínimo:** Comprometer 1 atualização curta por mês (*Diário de Bordo* + *Bastidores do Clube*) e 1 prestação de contas trimestral para assegurar retenção (`churn < 5%`) e SEO crescente.

---

*Apresentações Executivas Prontas para a Reunião com os Capitães:*  
- **Deck 01 — Benchmark 20 Equipes & Roadmap Site/Mobile:** [01_DECK_CAPITAES_BENCHMARK_E_ROADMAP.html](apresentacoes/01_DECK_CAPITAES_BENCHMARK_E_ROADMAP.html)  
- **Deck 02 — Estudo & Proposta Clube Trinca de Assinaturas:** [02_DECK_CAPITAES_CLUBE_ASSINATURAS.html](apresentacoes/02_DECK_CAPITAES_CLUBE_ASSINATURAS.html)
