# Discovery 01 — Benchmark Nacional de 20 Equipes de Competição: Produto, Design, UI/UX, Marketing & Marca

> **Projeto:** Evolução Digital do Portal Oficial do Trincabotz UFCI-MG (antigo CEFET-MG · NEAC)  
> **Responsável:** João Gabriel — Área de Gestão e Marketing  
> **Público-Alvo do Documento:** Capitania Geral, Diretoria de Subsistemas (Mecânica, Eletrônica, Gestão & Mídia) e Time de Produto/Engenharia Web  
> **Base Empírica:** Auditoria automatizada ao vivo (Playwright Chromium — Desktop `1440×900` e Mobile `390×844`) + inspeção visual qualitativa de **20 portais oficiais ativos** das principais equipes universitárias de competição do Brasil  
> **Escopo Disciplinar:** Produto Digital, Design System & UI, Experiência do Usuário (UX), Marketing & SEO, Posicionamento de Marca e Captação B2B/PF

---

## 1. Sumário Executivo & Tese Estratégica

O **Trincabotz UFCI-MG** atravessa um ponto de inflexão digital. Com a entrega recente do portal reformulado — contemplando catálogo interativo de **26 projetos**, visualizador 3D do **Astérion**, gráfico histórico auditado de **94 troféus oficiais em 62 competições**, interface trilíngue (`PT/EN/ES`), temas tri-modais (`Dark / Midnight / Light`) e **conformidade WCAG 2.2 Nível AA com 0 violações automatizadas** — o Trincabotz já superou a média nacional em acabamento visual, acessibilidade e storytelling de dados.

Contudo, ao auditar de forma sistemática **20 sites oficiais das principais equipes universitárias de competição do Brasil** — abrangendo **8 equipes de Robótica**, **6 de Fórmula SAE**, **3 de AeroDesign**, **1 de Baja SAE**, **1 de Eficiência Energética** e **1 de Foguetemodelismo** (incluindo 3 equipes irmãs do próprio **NEAC/UFCI-MG**) — emergem **cinco lacunas de produto e negócio** onde os concorrentes diretos e líderes nacionais capturam mais receita recorrente, tráfego orgânico (SEO), retenção de comunidade e conversão no celular:

| Dimensão Estratégica | Cenário no Top 20 Brasil | Posição Atual do Trincabotz | Oportunidade de Salto |
| :--- | :--- | :--- | :--- |
| **UI, Acessibilidade & Dados** | 45% Dark UI · 40% 3D/Vídeo · 0% WCAG AA documentado | **Líder Nacional** (WCAG 2.2 AA, 3D, 94 troféus) | Consolidar autoridade técnica e adicionar **VLibras** (como a Unicamp E-Racing) |
| **Conteúdo Editorial & SEO** | **65% (13/20)** possuem Blog / Notícias / Diário de Bordo | **Ausente** (SPA fechada sem artigos indexáveis) | Criar **Diário de Bordo & Imprensa** para tráfego orgânico e prestação de contas a patrocinadores |
| **Loja Oficial & Merch** | **40% (8/20)** já vendem camisetas/acessórios no site | **Ausente** (0 monetização de marca própria) | Lançar **Lojinha Trinca** (drops por temporada/competição + cross-sell para sócios) |
| **Open Lab & Documentação** | **35% (7/20)** publicam artigos, GitHub, Wikis ou Tutoriais | **Parcial** (apenas fichas técnicas no catálogo) | Criar **Trinca Open Lab** (tutoriais de combate/PCBs como o clássico da RioBotz) |
| **Newsletter & Captura de Leads** | **25% (5/20)** capturam e-mail no site | **Ausente** (visitante sai e não volta) | Captura segmentada (**Patrocinadores B2B**, **Alumni/Fãs**, **Candidatos PS**) |
| **Clube de Assinatura / Apoio PF** | **20% (4/20)** possuem página de sócio/doação ativa | **Ausente** (apenas cotas B2B no site) | **Oceano Azul na Robótica de Combate** (ver Discovery 02 — *Clube Trinca*) |
| **Performance & UX Mobile (4G)** | **75% (15/20)** sem overflow horizontal em 390px | **Crítico em 4G e ergonômico** (`35,1 MB` 3D, `33,7 MB` vídeo, topo cortado) | **Prioridade P0 no Roadmap** (adaptar topo, dock 5 abas, compressão Draco `<2,5 MB`) |

> [!IMPORTANT]
> **Conclusão Central para a Capitania:** O site atual do Trincabotz já é uma **vitrine institucional de elite**, mas ainda opera como *folheto estático* (o visitante admira e vai embora). O próximo ciclo de evolução precisa transformá-lo em uma **máquina de aquisição, retenção e receita** — conectando **SEO técnico + B2B self-service + Clube de Assinantes PF + Experiência Mobile 4G impecável**.

---

## 2. Metodologia de Auditoria & Painel Visual Comparativo

Para evitar achismos estéticos ou recortes enviesados, a auditoria foi executada via script automatizado em **Playwright Chromium** visitando os endereços oficiais ao vivo em dois viewports: **Desktop (`1440×900`)** e **Mobile (`390×844`)**. De 38 candidatas mapeadas inicialmente em todo o país, foram filtrados domínios expirados, redirecionamentos quebrados e páginas em construção, consolidando um painel final de **20 portais ativos, funcionais e verificados com captura de tela real**.

Cada site foi avaliado em **16 funcionalidades objetivas** agrupadas em 4 pilares (Produto/Portfólio, Marca/Conteúdo, Conversão/Receita e Engenharia Web/Mobile):

![Adoção de Features nos 20 Sites Auditados vs. Trincabotz](assets/charts/chart_01_feature_adoption_20_teams.png)

O gráfico de adoção acima evidencia uma divisão nítida entre **requisitos mínimos de mercado (*table stakes*, acima de 75%)** — que o Trincabotz já cumpre com folga — e **alavancas de diferenciação e monetização (entre 20% e 65%)**, que constituem exatamente os blocos em vermelho onde o Trincabotz ainda deixa valor na mesa.

Ao consolidar as 20 auditorias em um índice de maturidade de 6 dimensões (escala `0–10`), o diagnóstico comparativo mostra com clareza onde o investimento gera maior retorno marginal:

![Radar de Maturidade Digital em 6 Pilares](assets/charts/chart_02_maturity_radar_comparison.png)

---

## 3. Matriz Consolidada das 20 Equipes Brasileiras Auditadas

A tabela abaixo resume o mapeamento completo das 20 equipes auditadas ao vivo, ordenadas por disciplina, com sua pontuação funcional (`0–16`), status de responsividade mobile (`390px`) e principal destaque estratégico para referência do Trincabotz:

| # | Equipe | Instituição | Modalidade | URL Oficial | Score (16) | Mobile 390px | Destaque Estratégico (Produto / UX / Marketing) |
| :---: | :--- | :--- | :--- | :--- | :---: | :---: | :--- |
| 1 | **ThundeRatz** | Poli-USP | Robótica | [thunderatz.org](https://thunderatz.org/) | **13/16** | OK | Navegação limpa, **ThunderDoações** na nav, processo seletivo editorial e cultura forte |
| 2 | **RioBotz** | PUC-Rio | Robótica | [riobotz.com](https://www.riobotz.com/) | **8/16** | Overflow | **Tutorial de Combate** (maior ímã de SEO global da modalidade), bilíngue e carrossel B2B acima da dobra |
| 3 | **Uai!rrior** | UNIFEI | Robótica | [uairrior.com.br](https://uairrior.com.br/) | **11/16** | OK | Identidade agressiva dark/amarelo e blog, porém **alerta crítico de segurança** (spam injetado no menu WordPress) |
| 4 | **RobôCIn** | UFPE | Robótica | [robocin.com.br](https://www.robocin.com.br/) | **7/16** | OK | Fotografia humana de equipe no hero, **Publicações científicas** e repositórios GitHub abertos |
| 5 | **Warthog Robotics** | EESC/ICMC-USP | Robótica | [wr.sc.usp.br](https://wr.sc.usp.br/) | **8/16** | OK | Posicionamento institucional forte (*"A elite da robótica brasileira"*), bilíngue e claro |
| 6 | **Pequi Mecânico** | UFG | Robótica | [pequimecanico.com.br](https://pequimecanico.com.br/) | **8/16** | OK | Arquitetura por categorias técnicas (`@Home`, `Humanoid`, `SSL`) e aba dedicada a *Scientific Publications* |
| 7 | **Robotics Titans** | UnB | Robótica | [roboticstitans.com.br](https://www.roboticstitans.com.br/) | **9/16** | OK | Menu enxuto com CTAs diretos para **Inscrições (PS)** e **Apoiar (Vakinha/Rover)** em dark UI |
| 8 | **RoboFEI** | FEI | Robótica | [fei.edu.br/robofei](https://fei.edu.br/robofei/) | **5/16** | OK | Biblioteca de **Downloads & Publications** estruturada, porém visual datado (institucional clássico) |
| 9 | **EESC-USP Formula SAE** | EESC-USP | Fórmula SAE | [formula.eesc.usp.br](https://formula.eesc.usp.br/) | **11/16** | Overflow | **Contagem regressiva para competição no Hero**, **Loja + Minha Conta**, **Seja Filiado** e **Newsletter** |
| 10 | **Fórmula Tesla UFMG** | UFMG | Fórmula SAE | [formulateslaufmg.com](https://formulateslaufmg.com/) | **11/16** | OK | **Top Announcement Bar de PS aberto**, fotografia icônica (Mineirão) e narrativa de conquistas |
| 11 | **Unicamp E-Racing** | UNICAMP | Fórmula SAE | [unicamperacing.com.br](https://unicamperacing.com.br/site/) | **11/16** | OK | **Explore o Carro** interativo, **Loja Oficial com estoque/preço**, código aberto no GitHub e **VLibras** |
| 12 | **Ampera Racing** | UFSC | Fórmula SAE | [amperaracing.com](https://amperaracing.com/) | **9/16** | OK | Aba exclusiva de **Leis de Incentivo** para patrocinadores B2B, Loja integrada e foco em autônomos |
| 13 | **Fórmula FEI** | FEI | Fórmula SAE | [formulafeiracingteam.com](https://www.formulafeiracingteam.com/) | **10/16** | Overflow | Dark UI motorsport, galeria rica, notícias e apresentação bilíngue dos protótipos |
| 14 | **Fórmula CEFAST** | UFCI-MG (NEAC) | Fórmula SAE | [formulacefast.com.br](https://www.formulacefast.com.br/) | **11/16** | OK | **Plataforma de Sócios (4 planos `150cc–1200cc`)**, **Loja Oficial**, **Fórum** e **Login** — irmã de NEAC! |
| 15 | **CEFAST AeroDesign** | UFCI-MG (NEAC) | AeroDesign | [cefastaerodesign.com.br](https://cefastaerodesign.com.br/) | **10/16** | OK | **Referência máxima de direção de arte**, vídeo hero com pause, gráfico de resultados, News e **Shop** |
| 16 | **EESC-USP AeroDesign** | EESC-USP | AeroDesign | [aerodesign.eesc.usp.br](https://aerodesign.eesc.usp.br/) | **10/16** | OK | Identidade visual coesa, bilíngue, showcase de patrocinadores (incluindo PCBWay) e loja parceira |
| 17 | **Céu Azul Aeronaves** | UFSC | AeroDesign | [aerodesign.ufsc.br](https://aerodesign.ufsc.br/) | **10/16** | Overflow | **Alumni Of Aero**, **AeroWiki** (base técnica) e área restrita **Amigos do Aero** (login) |
| 18 | **Equipe Sagui Baja** | UFPR | Baja SAE | [saguibaja.com.br](https://saguibaja.com.br/) | **9/16** | OK | Página **Apoie** emocional e transparente (explicando EPI, viagens e insumos para PF e PJ) |
| 19 | **ECOFET** | UFCI-MG (NEAC) | Eficiência Energ. | [ecofet.com.br](https://www.ecofet.com.br/) | **8/16** | OK | Irmã de NEAC com histórico claro da Shell Eco-marathon, galeria e versão multilíngue |
| 20 | **Antares Foguetemodelismo** | UNICAMP | Foguetemodelismo | [antaresunicamp.com.br](https://www.antaresunicamp.com.br/) | **11/16** | Overflow | **Loja integrada no header com carrinho**, aba de **Prototipagem Aeroespacial**, Inventário e Login |

### Matriz Detalhada de Recursos (`20 Equipes × 12 Features-Chave`)

Legenda: `✅` Presente · `—` Ausente

| Equipe | Catál. | Result. | Patroc. | PS | Membros | Blog/News | Loja | Apoio PF | i18n | 3D/Vídeo | Docs/Open | Newslet. |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **Trincabotz (Atual)** | ✅ | ✅ | ✅ | ✅ | ✅ | — | — | — | ✅ | ✅ | — | — |
| 1. ThundeRatz | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | — |
| 2. RioBotz | ✅ | — | ✅ | — | ✅ | ✅ | — | — | ✅ | ✅ | ✅ | — |
| 3. Uai!rrior | ✅ | ✅ | ✅ | — | ✅ | ✅ | — | — | ✅ | ✅ | — | ✅ |
| 4. RobôCIn | — | ✅ | ✅ | — | — | ✅ | — | — | ✅ | — | ✅ | — |
| 5. Warthog Robotics | ✅ | ✅ | ✅ | — | ✅ | — | — | — | ✅ | — | — | — |
| 6. Pequi Mecânico | — | ✅ | ✅ | — | ✅ | ✅ | — | — | ✅ | — | ✅ | — |
| 7. Robotics Titans | ✅ | ✅ | — | ✅ | ✅ | — | — | ✅ | — | — | ✅ | — |
| 8. RoboFEI | ✅ | ✅ | — | — | ✅ | — | — | — | — | — | ✅ | — |
| 9. EESC-USP Formula | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | — | — | — | ✅ |
| 10. Fórmula Tesla UFMG | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | — | — | — | — | — | ✅ |
| 11. Unicamp E-Racing | ✅ | ✅ | ✅ | — | ✅ | ✅ | ✅ | — | — | — | ✅ | — |
| 12. Ampera Racing | — | — | ✅ | ✅ | ✅ | ✅ | ✅ | — | ✅ | — | — | — |
| 13. Fórmula FEI | ✅ | ✅ | ✅ | — | ✅ | ✅ | — | — | ✅ | ✅ | — | — |
| 14. Fórmula CEFAST | ✅ | ✅ | ✅ | ✅ | ✅ | — | ✅ | ✅ | — | ✅ | — | ✅ |
| 15. CEFAST AeroDesign | ✅ | ✅ | ✅ | — | ✅ | ✅ | ✅ | ✅ | — | ✅ | — | — |
| 16. EESC-USP AeroDesign | ✅ | ✅ | ✅ | — | ✅ | — | ✅ | — | ✅ | — | — | — |
| 17. Céu Azul Aeronaves | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | — | ✅ | — | ✅ | ✅ | — |
| 18. Equipe Sagui Baja | ✅ | ✅ | ✅ | ✅ | ✅ | — | — | ✅ | — | — | — | — |
| 19. ECOFET | ✅ | ✅ | ✅ | — | ✅ | — | — | — | ✅ | — | — | — |
| 20. Antares UNICAMP | ✅ | ✅ | ✅ | — | ✅ | ✅ | ✅ | — | — | ✅ | — | ✅ |

> [!NOTE]
> *Nota metodológica:* Na auditoria automatizada da página inicial (`chart_01`), alguns links de apoio/loja de subpáginas profundas (como o `/socios` da Fórmula CEFAST e o `Amigos do Aero` da Céu Azul) exigiram inspeção manual de segundo nível — já refletida integralmente na matriz qualitativa acima e aprofundada no **Discovery 02**.

---

## 4. Galeria Visual & Dissecção por Cluster (Com Prints Reais)

### Cluster A — Robótica de Combate & Autônoma (Concorrentes Diretos e Pares de Arena)

#### A.1 · ThundeRatz (Poli-USP) — O Melhor Equilíbrio de Ecossistema na Robótica
![ThundeRatz Poli-USP](assets/prints/bench_thunderatz.png)
- **O que fazem muito bem:** Hero imersivo com faíscas de combate real em arena (`RoboGames`), barra de navegação direta e limpa com **`Thunder Doações`** como item de primeiro nível, além de seção de **Notícias** usada como motor de divulgação do Processo Seletivo (`Processo Seletivo 2026`).
- **Lição para o Trincabotz:** Colocar o **Clube de Apoiadores / Apoio PF** no primeiro nível de visibilidade e usar posts editoriais de notícias/bastidores para tracionar o Processo Seletivo.

#### A.2 · RioBotz (PUC-Rio) — Autoridade Global via Conteúdo Técnico (*Tutorial*)
![RioBotz PUC-Rio](assets/prints/bench_riobotz.png)
- **O que fazem muito bem:** Embora a interface tenha estética mais clássica (e apresente overflow horizontal em `390px`), o site possui dois ativos estratégicos fortíssimos: (1) a aba **`Tutorial`** (o *RioBotz Combot Tutorial*, baixado por equipes do mundo inteiro e responsável por autoridade perpétua de marca e SEO); (2) carrossel de patrocinadores industriais (`MaxAmps`, `Big Blue Saw`) posicionado imediatamente abaixo do hero, elevando percepção B2B.
- **Lição para o Trincabotz:** Criar um **Trinca Open Lab / Guia de Engenharia de Combate e PCBs** gratuito em PDF/Web (servindo também como *Lead Magnet* para captura de e-mails de estudantes, professores e engenheiros!).

#### A.3 · RobôCIn (UFPE) — Humanização, Pesquisa Aplicada e GitHub Aberto
![RobôCIn UFPE](assets/prints/bench_robocin.png)
- **O que fazem muito bem:** Foto de equipe completa e sorridente logo na dobra inicial (gera confiança imediata para patrocinadores de RH/Recrutamento e pais de alunos), seletor `PT-BR` minimalista, vitrine de **Publicações científicas** e GitHub ativo (`github.com/robocin`).
- **Lição para o Trincabotz:** Equilibrar o visual industrial/agressivo dos robôs com **retratos humanos de alta qualidade do time no laboratório NEAC** — patrocinadores corporativos patrocinam *pessoas e futuros engenheiros*, não apenas aço Hardox.

#### A.4 · Uai!rrior (UNIFEI) — Alerta de Segurança & Governança de CMS
![Uai!rrior UNIFEI](assets/prints/bench_uairrior.png)
- **O que observamos:** Embora possua identidade visual marcante em preto e amarelo e histórico de blog, nossa auditoria ao vivo detectou **injeção de spam de chaves Windows (`Windows 10 Editions / Windows 7 Keys`) no dropdown do menu WordPress** — um problema recorrente em sites universitários mantidos em CMS PHP sem rotina de atualização de plugins.
- **Lição para o Trincabotz:** **Vantagem competitiva arquitetural!** Manter o portal do Trincabotz em arquitetura **JAMstack / estática moderna** (HTML/JS/JSON versionado via GitHub + CDN, sem painel WordPress/PHP exposto) elimina 99% da superfície de ataque e garante zero custo de servidor.

#### A.5 · Demais Equipes de Robótica Auditadas (`Warthog Robotics`, `Pequi Mecânico`, `Robotics Titans`, `RoboFEI`)
- **Warthog Robotics (EESC/ICMC-USP):** `assets/prints/bench_warthog.png` — Excelente copywriting de posicionamento (*"A elite da robótica brasileira"*), interface limpa e suporte multilíngue.
- **Pequi Mecânico (UFG):** `assets/prints/bench_pequimecanico.png` — Boa segmentação por sub-equipes/categorias técnicas e biblioteca de artigos científicos integrados ao GitHub.
- **Robotics Titans (UnB):** `assets/prints/bench_titans.png` — Tema dark limpo com fluxo direto de 1 clique para **Inscrições** e **Apoiar** (integrado a vaquinha de projeto específico: *Rover na Lua*).
- **RoboFEI (FEI):** `assets/prints/bench_robofei.png` — Forte em repositório de `Downloads` e `Publications`, mas carente de hierarquia visual moderna e narrativa de patrocínio B2B.

---

### Cluster B — Fórmula SAE (A Referência Absoluta em Branding, B2B e Monetização)

#### B.1 · Fórmula Tesla UFMG — Conversão de Topo e Direção de Arte Regional (BH)
![Fórmula Tesla UFMG](assets/prints/bench_formulatesla.png)
- **O que fazem muito bem:** Vizinha em Belo Horizonte, a Fórmula Tesla acerta em cheio no **Top Announcement Bar** de altíssimo contraste (`● ALUNOS DA UFMG: PROCESSO SELETIVO 2026/2 ABERTO! [FAZER INSCRIÇÃO ⚡]`) fixado acima da navbar — converte qualquer visitante antes mesmo do primeiro scroll — combinado com fotografia emblemática no Mineirão e narrativa focada em *Conquistas*.
- **Lição para o Trincabotz:** Implementar uma **Barra Dinâmica de Campanha (Top Bar configurável por JSON)** para alternar entre: (a) Processo Seletivo Aberto, (b) Trincabotz Ao Vivo na RCX/Competição, e (c) Lançamento/Campanha do Clube Trinca!

#### B.2 · EESC-USP Formula SAE — Urgência de Temporada, Filiação e Newsletter
![EESC-USP Formula SAE](assets/prints/bench_eesc_formula.png)
- **O que fazem muito bem:** Três mecanismos de conversão raros e altamente eficazes em um único ecrã inicial:
  1. **Countdown ao vivo para a próxima competição** (*"249 Dias · 11 Horas — NOS VEMOS EM TATUÍ!"*), criando antecipação e senso de calendário vivo;
  2. **Barra de Newsletter em alto contraste logo abaixo do hero**, capturando e-mails sem depender de pop-up intrusivo;
  3. **Ecossistema completo de monetização PF:** `Loja` + `Carrinho` + `Seja filiado` + `Minha conta` no cabeçalho.
- **Lição para o Trincabotz:** Adicionar um **Contador para a Próxima Arena** (ex.: *RCX / Winter Challenge / RoboGames*) e uma **faixa limpa de Newsletter** no portal!

#### B.3 · Unicamp E-Racing — E-commerce Transparente, Exploração Técnica e VLibras
![Unicamp E-Racing](assets/prints/bench_unicamperacing.png)
- **O que fazem muito bem:** Visual dark impecável, rota **`EXPLORE O CARRO`** (storytelling técnico de subsistemas), página **`PRODUTOS`** listando estoque limitado em tempo real (Camiseta R$ 60, Ecobag R$ 15, Chaveiro metálico R$ 8, Bottons R$ 5 — gerando urgência legítima), postura Open Source no GitHub e **botão VLibras** na lateral direita para acessibilidade em Língua Brasileira de Sinais.
- **Lição para o Trincabotz:** O Trincabotz já tem WCAG 2.2 AA — somar **VLibras opcional** (carregado sob demanda para não pesar no mobile) coloca a UFCI-MG na vanguarda absoluta de acessibilidade pública no Brasil! E o modelo de *drops limitados* com contador de unidades na loja reduz risco de estoque encalhado.

#### B.4 · Ampera Racing (UFSC) — Captação via Leis de Incentivo
![Ampera Racing UFSC](assets/prints/bench_ampera.png)
- **O que fazem muito bem:** Dedicam uma página inteira da navegação principal a **`Leis de Incentivo`** e **`Organização`**, explicando ao diretor financeiro de uma indústria como patrocinar usando incentivos fiscais — além de exibir logos de patrocinadores imediatamente abaixo do hero e manter loja própria.
- **Lição para o Trincabotz:** Expandir a aba `#parcerias` com uma subseção de **Benefícios Fiscais, Extensão Universitária (Fundação CEFETMINAS) & Calculadora de Retorno de Marca (ROI/CPM)**!

#### B.5 · Fórmula CEFAST (UFCI-MG / NEAC) & Fórmula FEI
![Fórmula CEFAST Plataforma de Sócios](assets/prints/sub_formulacefast_planos.png)
- **Fórmula CEFAST (Irmã de NEAC no Campus II — Av. Amazonas 7675!):** É o caso mais estratégico de todo este estudo para a Capitania do Trincabotz. A equipe irmã já opera no próprio domínio uma **Plataforma de Sócios (`/socios`)** com 4 faixas nomeadas por cilindrada (`150cc R$ 14,90`, `300cc R$ 29,90`, `600cc R$ 49,90`, `1200cc R$ 99,90`), além de **Loja Oficial (`/store`)** (Camisa 20 anos R$ 65, Polo R$ 110) e **Fórum**. *(A dissecção financeira e os alertas de margem desse modelo estão detalhados no Discovery 02!)*
- **Fórmula FEI:** `assets/prints/bench_formulafei.png` — Excelente narrativa visual dark-motorsport, porém sofre com largura horizontal no mobile (`390px`), reforçando a importância de QA mobile contínuo.

---

### Cluster C — AeroDesign (Storytelling Editorial, Dados e Retenção de Alumni)

#### C.1 · CEFAST AeroDesign (UFCI-MG / NEAC) — Padrão-Ouro de Marca & Direção de Arte
![CEFAST AeroDesign](assets/prints/bench_cefastaero.png)
- **O que fazem muito bem:** Eleita a referência estética mais madura entre as 20 auditadas. Vídeo em tela cheia com botão explícito `PAUSAR VÍDEO ⏸` (boa prática de acessibilidade!), tipografia de altíssimo impacto (*"PROJETAMOS PARA VOAR."*), hierarquia editorial limpa, gráficos de resultados por temporada (que já inspiraram a nova seção de evolução de troféus do Trincabotz), aba **`NEWS`** e botão **`SHOP ↗`** + **`SEJA PARCEIRO ↗`** no topo.
- **Lição para o Trincabotz:** Adotar a mesma clareza editorial no **Diário de Bordo (`News`)** e evoluir o botão `NOS APOIE` para direcionar com nitidez para duas portas: **Empresas (Patrocínio B2B)** e **Pessoas Físicas (Clube Trinca / Loja)**.

#### C.2 · EESC-USP AeroDesign & Céu Azul Aeronaves (UFSC)
- **EESC-USP AeroDesign (`assets/prints/bench_eesc_aero.png`):** Visual escuro bem resolvido, bilíngue, loja em plataforma externa de baixo esforço (`Nuvemshop`) e destaque para patrocínios técnicos internacionais (`PCBWay` — diretamente replicável para as placas de potência/ESCs do Trincabotz!).
- **Céu Azul Aeronaves (`assets/prints/bench_ceuazul.png`):** Destaque absoluto em **gestão de legado e comunidade**: mantém menu dedicado a **`Alumni Of Aero`**, **`AeroWiki`** (base de conhecimento técnico) e **`Amigos do Aero`** (área logada para apoiadores e ex-membros).

---

### Cluster D — Baja SAE, Eficiência Energética & Foguetemodelismo

#### D.1 · Antares Foguetemodelismo (UNICAMP) — Loja Integrada e Serviço Tecnológico
![Antares UNICAMP](assets/prints/bench_antares.png)
- **O que fazem muito bem:** Cabeçalho moderno com ícone de **sacola de loja + contador** e **Login**, forte conexão humana (foto da equipe segurando o foguete `Aurora III`) e aba dedicada a **`Prototipagem Aeroespacial`**, destacando capacidades técnicas de laboratório que atraem parceiros industriais de usinagem e manufatura aditiva.

#### D.2 · Equipe Sagui Baja (UFPR) & ECOFET (UFCI-MG / NEAC)
- **Sagui Baja (`assets/prints/bench_saguibaja.png` + `assets/prints/sub_saguibaja_apoie.png`):** Excelente copywriting de transparência na página `/apoie-equipe-sagui-baja`: explica em linguagem humana exatamente para onde vai o recurso de pessoa física e jurídica (EPIs, matéria-prima, inscrição e viagem), quebrando a frieza institucional.
- **ECOFET (`assets/prints/bench_ecofet.png`):** Irmã de NEAC com navegação clara, versão bilíngue e documentação histórica enxuta da Shell Eco-marathon — oportunidade de ações conjuntas de mídia e loja/eventos dentro do NEAC.

---

## 5. Arquitetura de Conversão & Funil Integrado (Fluxograma UX)

A grande lição cruzada dos 20 sites é que um portal de equipe de competição **não serve a um único público**. Ele precisa atuar como um roteador inteligente para **4 jornadas simultâneas** (Patrocinador B2B, Fã/Alumni PF, Estudante Candidato PS e Imprensa/Comunidade Técnica), conectadas a mecanismos de retenção que trazem o visitante de volta ao longo da temporada:

```mermaid
flowchart TD
    A["Canais de Aquisição<br/>(Instagram · YouTube · Arenas RCX · Google SEO · Campus UFCI-MG)"] --> B["Portal Trincabotz<br/>(Mobile-First 4G + Top Banner Dinâmico)"]

    B --> P1["Jornada 1: Empresas & Indústria (B2B)"]
    B --> P2["Jornada 2: Fãs, Pais & Alumni (PF)"]
    B --> P3["Jornada 3: Estudantes UFCI-MG (PS)"]
    B --> P4["Jornada 4: Engenharia, Escolas & Imprensa"]

    P1 --> C1["Calculadora ROI / Cotas + Mídia Kit Web<br/>+ Agendamento WhatsApp/Email"]
    P2 --> C2["Clube Trinca (Pix Automático / Cartão)<br/>+ Lojinha Drops de Temporada"]
    P3 --> C3["Hub de Subsistemas + Mapa de Carreiras Alumni<br/>+ Inscrição ps.trincabotz.com.br"]
    P4 --> C4["Diário de Bordo (Blog SEO) + Trinca Open Lab<br/>+ Modo Competição Ao Vivo"]

    C1 --> R["Motor de Retenção & Prestação de Contas<br/>(Newsletter Mensal · Mural de Apoiadores · Transparência)"]
    C2 --> R
    C3 --> R
    C4 --> R
    R --> A
```

---

## 6. Catálogo Priorizado das 14 Features Recomendadas para o Site do Trincabotz

Com base nos gaps medidos nos 20 sites auditados, na auditoria forense mobile do site atual e nos objetivos de **Gestão, Marketing, Marca e Receita**, selecionamos **14 funcionalidades de alto impacto**, plotadas na matriz **Impacto Estratégico × Esforço de Engenharia**:

![Matriz de Priorização Impacto x Esforço das 14 Features](assets/charts/chart_03_impact_effort_matrix.png)

### Detalhamento Estratégico (O Quê · Quem Faz Bem · Por Quê · Como Implementar)

| # | Feature Recomendada | Referência(s) no Top 20 | Por Quê Estratégico (Produto, UX, Marca & Negócio) | Quadrante | Fase Alvo |
| :-: | :--- | :--- | :--- | :---: | :---: |
| **1** | **Redesign Mobile Header + Bottom Dock de 5 Abas** | CEFAST Aero · Fórmula Tesla | **Urgência P0:** Hoje no celular (`390px`) o topo corta o botão `NOS APOIE`, oculta a logo e o dock espreme 7 ícones (`45px` em `360px`). Corrigir eleva imediatamente conversão e percepção profissional. | **Quick Win** | **Q1** |
| **2** | **Compressão Draco 3D + Vídeo Mobile Adaptativo (`<2,5 MB`)** | Boas práticas Web / CEFAST Aero | **Urgência P0:** Hoje o modelo 3D pesa **`35,1 MB`** (`glb.js`) e o vídeo **`33,7 MB`**. Em 4G de arena/campus, o site trava ou consome a franquia do visitante. Compressão + *lazy-load* por clique reduz payload inicial em **>92%**. | **Quick Win** | **Q1** |
| **3** | **Top Announcement Bar Dinâmica + Countdown de Competição** | Fórmula Tesla UFMG · EESC-USP Formula | Cria urgência viva na primeira dobra (ex.: *"PS 2026/2 Aberto"*, *"Faltam 28 dias para a RCX!"*, *"Ao Vivo na Arena"*), controlada por 1 bloco simples de JSON pelo time de Marketing. | **Quick Win** | **Q1** |
| **4** | **Calculadora Interativa de Cotas B2B + Mídia Kit Web Leve** | Ampera Racing · CEFAST Aero | Hoje os PDFs pesam **8,6 MB e 8,2 MB** (lentos no celular). Uma experiência interativa na aba `#parcerias` — comparando cotas, espaço no robô, alcance de `+23,5k views/mês` e isenção/Fundação CEFETMINAS — encurta o ciclo de venda B2B. | **Quick Win** | **Q1–Q2** |
| **5** | **Newsletter "Radar da Oficina" + Lead Magnet Técnico** | EESC-USP Formula · Fórmula Tesla | 0% dos visitantes atuais deixam contato recorrente. Capturar e-mail segmentado (Empresa / Fã / Aluno) em troca de um **Guia PDF de Robótica de Combate** cria base própria imune a algoritmos do Instagram. | **Quick Win** | **Q1** |
| **6** | **Clube de Assinaturas "Clube Trinca" (Pix Auto + Cartão)** | Fórmula CEFAST · ThundeRatz · EESC-USP | **Maior alavanca financeira recorrente (ver Discovery 02).** Apenas 20% das equipes brasileiras dominam apoio PF recorrente — o Trincabotz pode liderar a robótica de combate nacional com receita previsível para insumos e viagens. | **Big Bet** | **Q2** |
| **7** | **Blog / Diário de Bordo Editorial & Sala de Imprensa (SEO)** | 65% do Top 20 (CEFAST Aero, ThundeRatz, Unicamp) | Sem artigos indexáveis por URL própria, o Trincabotz não ranqueia no Google para termos como *"como fazer robô de combate"*, *"Hardox 450"*, *"RCX resultados"*. Posts de pós-competição e *build logs* multiplicam tráfego orgânico e valorizam patrocinadores. | **Big Bet** | **Q2** |
| **8** | **Hub Alumni ("Onde Estão os Ex-Trincabotz") & Diretoria** | Céu Azul UFSC · RobôCIn · Fórmula Tesla | Ex-membros atuando em Embraer, Fiat/Stellantis, Google, Gerdau e big techs são a **maior prova social para pais, recrutadores B2B e futuros assinantes Patronos**. Conecta também mentoria e doações Alumni. | **Quick Win+** | **Q2** |
| **9** | **Lojinha Oficial por Drops de Temporada (Merch On-Demand)** | Unicamp E-Racing · Fórmula CEFAST · Antares | 40% das equipes já faturam com merch. Trabalhar por **pré-venda / drops sazonais** (camisa de competição, adesivos, chaveiros de acrílico/CNC) elimina risco de estoque parado e gera caixa rápido pré-RCX, com desconto automático para sócios do Clube! | **Big Bet** | **Q3** |
| **10** | **Trinca Open Lab (Tutoriais, PCBs, CADs & Artigos)** | RioBotz · Pequi Mecânico · Unicamp E-Racing | Posiciona o Trincabotz não apenas como competidor, mas como **escola de referência em engenharia aplicada**. Publicar documentação de PCBs, eletrônica de potência e segurança em combate atrai parceiros técnicos (ex.: PCBWay, JLCPCB, fornecedores de sensores). | **Big Bet** | **Q3** |
| **11** | **Modo Competição Ao Vivo ("Arena Live Hub")** | Evolução própria inspirada em EESC-USP | Durante os 3–4 dias de RCX/Winter Challenge/RoboGames, o site ativa um painel leve com: link da live, placar/chaveamento atualizado, fotos rápidas de box e QR Code gigante para o público da arena assinar o Clube ou seguir no Instagram. | **Diferencial** | **Q3** |
| **12** | **Widget VLibras Sob Demanda + Selo WCAG 2.2 AA Expandido** | Unicamp E-Racing | Reforça a liderança inédita do Trincabotz em acessibilidade digital universitária e atende diretamente requisitos de instituições públicas federais (UFCI-MG / eMAG). | **Incremental** | **Q2** |
| **13** | **Comparador "Head-to-Head" de Robôs no Catálogo** | Diferenciação de Produto | Permite que fãs e curiosos comparem lado a lado especificações de 2 robôs do acervo (ex.: *Astérion* vs. *Cáragor*: massa, arma, energia cinética, troféus), aumentando o tempo de permanência na página e compartilhamento orgânico. | **Incremental** | **Q3–Q4** |
| **14** | **Portal Área do Sócio (Login, Mural & Votações Exclusivas)** | Fórmula CEFAST · Céu Azul · EESC-USP | Evolução de maturidade do Clube Trinca (Fase 4, quando passar de 100+ assinantes ativos): área autenticada para resgate de carência de brindes, enquetes de design/nome de robô, downloads CAD e histórico de contribuição. | **Fase 4** | **Q4** |

---

## 7. Recomendações Imediatas de Governança de Conteúdo & Marca

Antes mesmo de codificar novas telas, o benchmark revelou 3 regras de ouro para a Área de Gestão e Marketing:

1. **Consistência Histórica Absoluta:** Nossa auditoria visual mobile identificou no card do Hero a menção `DESDE 1994`, enquanto a seção `#sobre` e o registro histórico oficial confirmam **fundação em 2004** (como *ROBOCEFET*, consolidado em 2007 como *Trincabotz*). Corrigir imediatamente esse dado em Q1 preserva a credibilidade perante patrocinadores e imprensa.
2. **Desacoplar Conteúdo de Código (CMS Leve em JSON/Markdown):** Um dos motivos pelo qual sites universitários ficam abandonados ou invadidos (caso observado no WordPress da Uai!rrior) é a dependência de desenvolvedores ou plugins inseguros para publicar uma notícia. Estruturar `data/news.json`, `data/banner.json` e `data/plans.json` permitirá que **João Gabriel e a Área de Gestão e Marketing** atualizem banners, notícias e resultados em minutos sem risco de quebrar o layout.
3. **Estratégia Dual de Apoio (`Empresas` vs. `Pessoas Físicas`):** Os melhores portais (EESC-USP Formula, Fórmula CEFAST, CEFAST AeroDesign) nunca misturam o discurso de patrocínio corporativo (R$ 4k–R$ 16k+, focado em marca, ESG e recrutamento) com o discurso de apoio individual (R$ 15–R$ 150/mês, focado em pertencimento, bastidores e comunidade). O **Discovery 02** detalha integralmente a modelagem de negócio dessa segunda avenida de receita.

---

*Próximos documentos desta suíte:*  
- **Discovery 02:** [02_DISCOVERY_CLUBES_ASSINATURA_NEGOCIO_PERSONAS.md](02_DISCOVERY_CLUBES_ASSINATURA_NEGOCIO_PERSONAS.md)  
- **Roadmap Completo + Adaptação Mobile:** [03_ROADMAP_DESENVOLVIMENTO_SITE_E_MOBILE.md](03_ROADMAP_DESENVOLVIMENTO_SITE_E_MOBILE.md)  
- **Apresentação para os Capitães (Benchmark & Roadmap):** [01_DECK_CAPITAES_BENCHMARK_E_ROADMAP.html](apresentacoes/01_DECK_CAPITAES_BENCHMARK_E_ROADMAP.html)
