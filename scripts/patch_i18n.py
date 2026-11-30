#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Patch build_refined_site.py to implement full trilingual translation engine (PT, EN, ES):
- Preserves all anti-slop guidelines and ZERO EMOJIS rule.
- Implements fast SPA cycling between PT, EN, and ES.
- Injects data-i18n attributes across all sections.
- Dynamically updates Robot Modal technical spec labels.
"""

import sys

with open('scripts/build_refined_site.py', 'r', encoding='utf-8') as f:
    content = f.read()

# 1. Update Head Pre-render script for lang
old_head_script = """  <!-- PRE-RENDER THEME INITIALIZER (PREVINE FOUC · THEME_ENGINE_SPEC 4.1) -->
  <script>
    (function() {
      try {
        var t = localStorage.getItem('tb_theme') || 'dark';
        var d = document.documentElement;
        if (t === 'midnight') {
          d.classList.add('dark', 'theme-dark', 'theme-midnight');
        } else if (t === 'light') {
          d.classList.remove('dark', 'theme-dark', 'theme-midnight');
          d.classList.add('theme-light');
        } else {
          d.classList.add('dark', 'theme-dark');
          d.classList.remove('theme-midnight', 'theme-light');
        }
      } catch(e) {}
    })();
  </script>"""

new_head_script = """  <!-- PRE-RENDER THEME & LANGUAGE INITIALIZER (PREVINE FOUC · THEME_ENGINE_SPEC 4.1) -->
  <script>
    (function() {
      try {
        var t = localStorage.getItem('tb_theme') || 'dark';
        var d = document.documentElement;
        if (t === 'midnight') {
          d.classList.add('dark', 'theme-dark', 'theme-midnight');
        } else if (t === 'light') {
          d.classList.remove('dark', 'theme-dark', 'theme-midnight');
          d.classList.add('theme-light');
        } else {
          d.classList.add('dark', 'theme-dark');
          d.classList.remove('theme-midnight', 'theme-light');
        }

        var l = localStorage.getItem('tb_lang') || 'pt';
        if (l === 'en') d.setAttribute('lang', 'en');
        else if (l === 'es') d.setAttribute('lang', 'es');
        else d.setAttribute('lang', 'pt-BR');
      } catch(e) {}
    })();
  </script>"""

if old_head_script in content:
    content = content.replace(old_head_script, new_head_script)
    print("Updated head pre-render script")
else:
    print("WARNING: old_head_script not found")

# 2. Update robot cards metric labels with data-i18n
old_card_metrics = """                <div>
                  <span class="text-[10px] text-titanium-500 uppercase block tracking-wider">Massa</span>
                  <span class="text-titanium-200 font-medium">{r['weight']}</span>
                </div>
                <div>
                  <span class="text-[10px] text-titanium-500 uppercase block tracking-wider">Capacidade</span>
                  <span class="text-titanium-200 font-medium">{r['topSpeed']}</span>
                </div>"""

new_card_metrics = """                <div>
                  <span class="text-[10px] text-titanium-500 uppercase block tracking-wider" data-i18n="card_mass">Massa</span>
                  <span class="text-titanium-200 font-medium">{r['weight']}</span>
                </div>
                <div>
                  <span class="text-[10px] text-titanium-500 uppercase block tracking-wider" data-i18n="card_capacity">Capacidade</span>
                  <span class="text-titanium-200 font-medium">{r['topSpeed']}</span>
                </div>"""

if old_card_metrics in content:
    content = content.replace(old_card_metrics, new_card_metrics)
    print("Updated robot card metrics with data-i18n")
else:
    print("WARNING: old_card_metrics not found")

# 3. Hero Section data-i18n attributes
old_hero_badge = """            <span class="text-[11px] font-mono tracking-widest text-titanium-300 uppercase">
              CEFET-MG · NÚCLEO DE ENGENHARIA APLICADA A COMPETIÇÕES
            </span>
            <span class="text-titanium-600">·</span>
            <span class="text-[11px] font-mono text-titanium-400">DESDE 2004</span>"""

new_hero_badge = """            <span class="text-[11px] font-mono tracking-widest text-titanium-300 uppercase" data-i18n="hero_badge">
              CEFET-MG · NÚCLEO DE ENGENHARIA APLICADA A COMPETIÇÕES · DESDE 2004
            </span>"""

if old_hero_badge in content:
    content = content.replace(old_hero_badge, new_hero_badge)
    print("Updated hero badge with data-i18n")
else:
    print("WARNING: old_hero_badge not found")

old_hero_eyebrow_title = """          <div class="space-y-3 mb-8">
            <p class="font-mono text-xs sm:text-sm text-titanium-400 uppercase tracking-[0.25em]">
              ROBÓTICA DE ALTA PERFORMANCE
            </p>

            <h1 class="font-display font-black text-5xl sm:text-7xl lg:text-8xl tracking-[-0.03em] text-white uppercase leading-[0.92]">
              ENGENHARIA<br>
              <span class="text-white">DE COMBATE & AUTONOMIA</span>
            </h1>
          </div>

          <p class="max-w-2xl text-base sm:text-lg text-titanium-300 font-sans font-normal leading-relaxed mb-10">
            Equipe de robótica de competição do CEFET-MG. Projetamos e construímos robôs de combate em ligas balísticas e veículos autônomos de precisão milimétrica, unindo pesquisa aplicada, manufatura avançada e formação técnica.
          </p>"""

new_hero_eyebrow_title = """          <div class="space-y-3 mb-8">
            <p class="font-mono text-xs sm:text-sm text-titanium-400 uppercase tracking-[0.25em]" data-i18n="hero_eyebrow">
              ROBÓTICA DE ALTA PERFORMANCE
            </p>

            <h1 class="font-display font-black text-5xl sm:text-7xl lg:text-8xl tracking-[-0.03em] text-white uppercase leading-[0.92]">
              <span data-i18n="hero_title_1">ENGENHARIA</span><br>
              <span class="text-white" data-i18n="hero_title_2">DE COMBATE & AUTONOMIA</span>
            </h1>
          </div>

          <p class="max-w-2xl text-base sm:text-lg text-titanium-300 font-sans font-normal leading-relaxed mb-10" data-i18n="hero_desc">
            Equipe de robótica de competição do CEFET-MG. Projetamos e construímos robôs de combate em ligas balísticas e veículos autônomos de precisão milimétrica, unindo pesquisa aplicada, manufatura avançada e formação técnica.
          </p>"""

if old_hero_eyebrow_title in content:
    content = content.replace(old_hero_eyebrow_title, new_hero_eyebrow_title)
    print("Updated hero eyebrow, title, desc with data-i18n")
else:
    print("WARNING: old_hero_eyebrow_title not found")

old_hero_buttons = """          <div class="flex flex-wrap items-center gap-4">
            <a href="#projetos" class="touch-target agency-btn px-8 py-3.5 rounded font-mono font-bold text-xs uppercase tracking-wider text-white bg-primary hover:bg-primary-hover">
              <span>Ver Projetos</span>
              <span class="ml-2">{SVG_ARROW_RIGHT}</span>
            </a>

            <a href="#parcerias" class="touch-target agency-btn px-8 py-3.5 rounded font-mono font-bold text-xs uppercase tracking-wider text-titanium-200 bg-surface-raised border border-surface-border hover:border-titanium-400 hover:text-white">
              <span>Proposta de Parceria</span>
            </a>

            <a href="https://www.youtube.com/user/trincabotz" target="_blank" rel="noopener noreferrer" class="touch-target px-4 py-2 text-xs font-mono text-titanium-400 hover:text-white transition-colors">
              <span>Canal no YouTube</span>
              <span class="ml-1.5">{SVG_ARROW_UP_RIGHT}</span>
            </a>
          </div>"""

new_hero_buttons = """          <div class="flex flex-wrap items-center gap-4">
            <a href="#projetos" class="touch-target agency-btn px-8 py-3.5 rounded font-mono font-bold text-xs uppercase tracking-wider text-white bg-primary hover:bg-primary-hover">
              <span data-i18n="hero_btn_projects">Ver Projetos</span>
              <span class="ml-2">{SVG_ARROW_RIGHT}</span>
            </a>

            <a href="#parcerias" class="touch-target agency-btn px-8 py-3.5 rounded font-mono font-bold text-xs uppercase tracking-wider text-titanium-200 bg-surface-raised border border-surface-border hover:border-titanium-400 hover:text-white">
              <span data-i18n="hero_btn_partnership">Proposta de Parceria</span>
            </a>

            <a href="https://www.youtube.com/user/trincabotz" target="_blank" rel="noopener noreferrer" class="touch-target px-4 py-2 text-xs font-mono text-titanium-400 hover:text-white transition-colors">
              <span data-i18n="hero_btn_youtube">Canal no YouTube</span>
              <span class="ml-1.5">{SVG_ARROW_UP_RIGHT}</span>
            </a>
          </div>"""

if old_hero_buttons in content:
    content = content.replace(old_hero_buttons, new_hero_buttons)
    print("Updated hero action buttons with data-i18n")
else:
    print("WARNING: old_hero_buttons not found")

# Hero reel labels
old_reel_labels = """              <div class="flex items-center gap-2 px-2.5 py-1 rounded-full bg-black/60 backdrop-blur-md border border-white/10">
                <span class="w-1.5 h-1.5 rounded-full bg-primary animate-pulse"></span>
                <span class="text-[10px] font-mono tracking-widest text-titanium-200 uppercase">REEL · COMBATE</span>
              </div>"""

new_reel_labels = """              <div class="flex items-center gap-2 px-2.5 py-1 rounded-full bg-black/60 backdrop-blur-md border border-white/10">
                <span class="w-1.5 h-1.5 rounded-full bg-primary animate-pulse"></span>
                <span class="text-[10px] font-mono tracking-widest text-titanium-200 uppercase" data-i18n="hero_reel_badge">REEL · COMBATE</span>
              </div>"""

if old_reel_labels in content:
    content = content.replace(old_reel_labels, new_reel_labels)
    print("Updated hero reel badge with data-i18n")

old_mute_label = """                  <span id="hero-reel-mute-icon">{SVG_VOLUME_X}</span>
                  <span id="hero-reel-mute-label">Mudo</span>"""

new_mute_label = """                  <span id="hero-reel-mute-icon">{SVG_VOLUME_X}</span>
                  <span id="hero-reel-mute-label" data-i18n="hero_reel_mute">Mudo</span>"""

if old_mute_label in content:
    content = content.replace(old_mute_label, new_mute_label)
    print("Updated hero reel mute label with data-i18n")

# Hero Metrics
old_hero_metrics = """      <!-- HERO METRICS: PADRÃO EDITORIAL BIOPULSE (NÚMEROS DISPLAY COM DIVISÓRIAS LEVES) -->
      <div class="grid grid-cols-2 md:grid-cols-4 gap-6 pt-10 border-t border-surface-border">
        <div class="space-y-1">
          <span class="text-[10px] font-mono uppercase tracking-[0.2em] text-titanium-400 block">Fundação</span>
          <div class="font-display font-black text-3xl sm:text-4xl text-white tracking-tight">2004</div>
          <span class="text-xs text-titanium-400 font-sans block">CEFET-MG · Campus II</span>
        </div>
        <div class="space-y-1">
          <span class="text-[10px] font-mono uppercase tracking-[0.2em] text-titanium-400 block">Premiações</span>
          <div class="font-display font-black text-3xl sm:text-4xl text-white tracking-tight">+60 Pódios</div>
          <span class="text-xs text-titanium-400 font-sans block">RoboCore & Iron Cup</span>
        </div>
        <div class="space-y-1">
          <span class="text-[10px] font-mono uppercase tracking-[0.2em] text-titanium-400 block">Catálogo Ativo</span>
          <div class="font-display font-black text-3xl sm:text-4xl text-white tracking-tight">22 Robôs</div>
          <span class="text-xs text-titanium-400 font-sans block">Combate, Autonomia e Hardware</span>
        </div>
        <div class="space-y-1">
          <span class="text-[10px] font-mono uppercase tracking-[0.2em] text-titanium-400 block">Alcance Digital</span>
          <div class="font-display font-black text-3xl sm:text-4xl text-white tracking-tight">+23.500</div>
          <span class="text-xs text-titanium-400 font-sans block">Visualizações / Mês</span>
        </div>
      </div>"""

new_hero_metrics = """      <!-- HERO METRICS: PADRÃO EDITORIAL BIOPULSE (NÚMEROS DISPLAY COM DIVISÓRIAS LEVES) -->
      <div class="grid grid-cols-2 md:grid-cols-4 gap-6 pt-10 border-t border-surface-border">
        <div class="space-y-1">
          <span class="text-[10px] font-mono uppercase tracking-[0.2em] text-titanium-400 block" data-i18n="metric_1_label">Fundação</span>
          <div class="font-display font-black text-3xl sm:text-4xl text-white tracking-tight" data-i18n="metric_1_val">2004</div>
          <span class="text-xs text-titanium-400 font-sans block" data-i18n="metric_1_sub">CEFET-MG · Campus II</span>
        </div>
        <div class="space-y-1">
          <span class="text-[10px] font-mono uppercase tracking-[0.2em] text-titanium-400 block" data-i18n="metric_2_label">Premiações</span>
          <div class="font-display font-black text-3xl sm:text-4xl text-white tracking-tight" data-i18n="metric_2_val">+60 Pódios</div>
          <span class="text-xs text-titanium-400 font-sans block" data-i18n="metric_2_sub">RoboCore & Iron Cup</span>
        </div>
        <div class="space-y-1">
          <span class="text-[10px] font-mono uppercase tracking-[0.2em] text-titanium-400 block" data-i18n="metric_3_label">Catálogo Ativo</span>
          <div class="font-display font-black text-3xl sm:text-4xl text-white tracking-tight" data-i18n="metric_3_val">22 Robôs</div>
          <span class="text-xs text-titanium-400 font-sans block" data-i18n="metric_3_sub">Combate, Autonomia e Hardware</span>
        </div>
        <div class="space-y-1">
          <span class="text-[10px] font-mono uppercase tracking-[0.2em] text-titanium-400 block" data-i18n="metric_4_label">Alcance Digital</span>
          <div class="font-display font-black text-3xl sm:text-4xl text-white tracking-tight" data-i18n="metric_4_val">+23.500</div>
          <span class="text-xs text-titanium-400 font-sans block" data-i18n="metric_4_sub">Visualizações / Mês</span>
        </div>
      </div>"""

if old_hero_metrics in content:
    content = content.replace(old_hero_metrics, new_hero_metrics)
    print("Updated hero metrics with data-i18n")
else:
    print("WARNING: old_hero_metrics not found")

# 4. Section 02 - Sobre Nós
old_sobre_header = """      <div class="mb-12 border-b border-surface-border pb-8 max-w-3xl">
        <span class="text-xs font-mono font-bold tracking-[0.25em] text-primary uppercase block mb-2">01 · HISTÓRIA & ESTRUTURA</span>
        <h2 class="font-display font-black text-3xl sm:text-5xl text-white uppercase tracking-tight mb-4">
          DUAS DÉCADAS DE<br>
          <span class="text-titanium-300">ENGENHARIA APLICADA</span>
        </h2>
        <p class="text-sm text-titanium-400 font-sans leading-relaxed">
          Fundada em 2004 no CEFET-MG, a Trincabotz consolida conhecimentos acadêmicos em projetos mecânicos, firmware embarcado e gestão industrial.
        </p>
      </div>"""

new_sobre_header = """      <div class="mb-12 border-b border-surface-border pb-8 max-w-3xl">
        <span class="text-xs font-mono font-bold tracking-[0.25em] text-primary uppercase block mb-2" data-i18n="about_eyebrow">01 · HISTÓRIA & ESTRUTURA</span>
        <h2 class="font-display font-black text-3xl sm:text-5xl text-white uppercase tracking-tight mb-4">
          <span data-i18n="about_title_1">DUAS DÉCADAS DE</span><br>
          <span class="text-titanium-300" data-i18n="about_title_2">ENGENHARIA APLICADA</span>
        </h2>
        <p class="text-sm text-titanium-400 font-sans leading-relaxed" data-i18n="about_desc">
          Fundada em 2004 no CEFET-MG, a Trincabotz consolida conhecimentos acadêmicos em projetos mecânicos, firmware embarcado e gestão industrial.
        </p>
      </div>"""

if old_sobre_header in content:
    content = content.replace(old_sobre_header, new_sobre_header)
    print("Updated sobre header with data-i18n")

old_sobre_card1 = """          <div>
            <span class="text-[11px] font-mono uppercase tracking-widest text-titanium-400 block mb-2">Infraestrutura</span>
            <h3 class="font-display font-bold text-2xl text-white uppercase mb-4">
              Usinagem, Materiais e Simulação
            </h3>
            <div class="space-y-4 text-sm text-titanium-300 font-sans leading-relaxed">
              <p>
                No combate de robôs e em pistas de alta velocidade, forças mecânicas e acelerações extremas exigem rigor de projeto. Cada peça é modelada em SolidWorks, simulada por análise de elementos finitos (FEA) e usinada em ligas de alta tenacidade como Hardox 450/500, Titânio Ti-6Al-4V e Alumínio aeronáutico 7075-T6.
              </p>
              <p>
                Vinculada ao Departamento de Engenharia de Materiais (DEMAT) e ao Núcleo de Engenharia Aplicada a Competições (NEAC) do CEFET-MG, a equipe integra estudantes de graduação e ensino técnico que desenvolvem competências práticas voltadas para a indústria de ponta.
              </p>
            </div>
          </div>"""

new_sobre_card1 = """          <div>
            <span class="text-[11px] font-mono uppercase tracking-widest text-titanium-400 block mb-2" data-i18n="about_card1_tag">Infraestrutura</span>
            <h3 class="font-display font-bold text-2xl text-white uppercase mb-4" data-i18n="about_card1_title">
              Usinagem, Materiais e Simulação
            </h3>
            <div class="space-y-4 text-sm text-titanium-300 font-sans leading-relaxed">
              <p data-i18n="about_card1_p1">
                No combate de robôs e em pistas de alta velocidade, forças mecânicas e acelerações extremas exigem rigor de projeto. Cada peça é modelada em SolidWorks, simulada por análise de elementos finitos (FEA) e usinada em ligas de alta tenacidade como Hardox 450/500, Titânio Ti-6Al-4V e Alumínio aeronáutico 7075-T6.
              </p>
              <p data-i18n="about_card1_p2">
                Vinculada ao Departamento de Engenharia de Materiais (DEMAT) e ao Núcleo de Engenharia Aplicada a Competições (NEAC) do CEFET-MG, a equipe integra estudantes de graduação e ensino técnico que desenvolvem competências práticas voltadas para a indústria de ponta.
              </p>
            </div>
          </div>"""

if old_sobre_card1 in content:
    content = content.replace(old_sobre_card1, new_sobre_card1)
    print("Updated sobre card 1 with data-i18n")

old_sobre_card2 = """          <div>
            <div class="inline-flex items-center gap-2 px-2.5 py-1 rounded bg-surface border border-surface-border text-titanium-300 text-[11px] font-mono uppercase mb-4">
              Capitania Geral
            </div>
            <h4 class="font-display font-bold text-2xl text-white tracking-tight mb-1">Rian Victor</h4>
            <p class="text-xs font-mono text-primary font-medium uppercase mb-4">Engenharia Elétrica · CEFET-MG</p>
            <blockquote class="text-sm text-titanium-300 italic border-l-2 border-surface-border pl-4 py-1 mb-6">
              "Integramos as frentes de Mecânica, Eletrônica e Gestão com foco em transferência de conhecimento entre gerações de membros e desempenho da equipe."
            </blockquote>
          </div>
          <div class="pt-4 border-t border-surface-border text-xs font-mono text-titanium-400 flex items-center justify-between">
            <span>Membro desde 2024</span>
            <span class="text-titanium-300">Gestão 2024-2026</span>
          </div>"""

new_sobre_card2 = """          <div>
            <div class="inline-flex items-center gap-2 px-2.5 py-1 rounded bg-surface border border-surface-border text-titanium-300 text-[11px] font-mono uppercase mb-4" data-i18n="about_card2_tag">
              Capitania Geral
            </div>
            <h4 class="font-display font-bold text-2xl text-white tracking-tight mb-1">Rian Victor</h4>
            <p class="text-xs font-mono text-primary font-medium uppercase mb-4" data-i18n="about_card2_role">Engenharia Elétrica · CEFET-MG</p>
            <blockquote class="text-sm text-titanium-300 italic border-l-2 border-surface-border pl-4 py-1 mb-6" data-i18n="about_card2_quote">
              "Integramos as frentes de Mecânica, Eletrônica e Gestão com foco em transferência de conhecimento entre gerações de membros e desempenho da equipe."
            </blockquote>
          </div>
          <div class="pt-4 border-t border-surface-border text-xs font-mono text-titanium-400 flex items-center justify-between">
            <span data-i18n="about_card2_since">Membro desde 2024</span>
            <span class="text-titanium-300" data-i18n="about_card2_term">Gestão 2024-2026</span>
          </div>"""

if old_sobre_card2 in content:
    content = content.replace(old_sobre_card2, new_sobre_card2)
    print("Updated sobre card 2 with data-i18n")

# 5. Section 03 - Projetos Header, Search & Filters
old_proj_header = """      <div class="flex flex-col lg:flex-row lg:items-end justify-between mb-12 gap-6 border-b border-surface-border pb-8">
        <div>
          <span class="text-xs font-mono font-bold tracking-[0.25em] text-primary uppercase block mb-2">02 · PROJETOS TÉCNICOS</span>
          <h2 class="font-display font-black text-3xl sm:text-5xl text-white uppercase tracking-tight">
            CATÁLOGO DE ENGENHARIA<br>
            <span class="text-titanium-300">COMBATE, AUTONOMIA & HARDWARE</span>
          </h2>
          <p class="text-sm text-titanium-400 font-sans mt-2 max-w-xl">
            Projetos desenvolvidos pela equipe Trincabotz, divididos por limites de peso, requisitos de impacto e algoritmos de controle.
          </p>
        </div>

        <!-- TOOLBAR: BUSCA EM TEMPO REAL & ABAS (PADRÃO BIOPULSE) -->
        <div class="flex flex-col sm:flex-row items-stretch sm:items-center gap-3">
          <!-- INPUT BUSCA RÁPIDA -->
          <div class="relative min-w-[240px] sm:w-72">
            <span class="absolute left-3.5 top-1/2 -translate-y-1/2 text-titanium-400 pointer-events-none">{SVG_SEARCH}</span>
            <input
              id="project-search-input"
              type="text"
              placeholder="Buscar robô, arma, liga... (/)"
              oninput="handleProjectSearch(this.value)"
              class="w-full pl-9 pr-8 py-2 rounded-lg bg-surface border border-surface-border text-xs font-mono text-white placeholder-titanium-500 focus:border-primary transition-colors outline-none"
            >
            <button id="project-search-clear" onclick="clearProjectSearch()" class="absolute right-2.5 top-1/2 -translate-y-1/2 text-titanium-400 hover:text-white hidden p-1">
              {SVG_CLOSE}
            </button>
          </div>

          <!-- CATEGORY FILTER BUTTONS (TOUCH TARGET 44PX) -->
          <div class="flex flex-wrap items-center gap-1.5 p-1 rounded-xl bg-surface border border-surface-border">
            <button id="filter-btn-all" onclick="filterProjects('all')" class="filter-pill active touch-target px-3.5 py-1.5 rounded-lg text-xs font-mono uppercase tracking-wider bg-primary text-white transition-all">
              Todos (22)
            </button>
            <button id="filter-btn-combate" onclick="filterProjects('combate')" class="filter-pill touch-target px-3.5 py-1.5 rounded-lg text-xs font-mono uppercase tracking-wider text-titanium-400 hover:text-white transition-all">
              Combate (13)
            </button>
            <button id="filter-btn-autonomos" onclick="filterProjects('autonomos')" class="filter-pill touch-target px-3.5 py-1.5 rounded-lg text-xs font-mono uppercase tracking-wider text-titanium-400 hover:text-white transition-all">
              Autônomos (4)
            </button>
            <button id="filter-btn-sumo" onclick="filterProjects('sumo')" class="filter-pill touch-target px-3.5 py-1.5 rounded-lg text-xs font-mono uppercase tracking-wider text-titanium-400 hover:text-white transition-all">
              Sumô (3)
            </button>
            <button id="filter-btn-hardware" onclick="filterProjects('hardware')" class="filter-pill touch-target px-3.5 py-1.5 rounded-lg text-xs font-mono uppercase tracking-wider text-titanium-400 hover:text-white transition-all">
              Hardware (2)
            </button>
          </div>
        </div>
      </div>"""

new_proj_header = """      <div class="flex flex-col lg:flex-row lg:items-end justify-between mb-12 gap-6 border-b border-surface-border pb-8">
        <div>
          <span class="text-xs font-mono font-bold tracking-[0.25em] text-primary uppercase block mb-2" data-i18n="proj_eyebrow">02 · PROJETOS TÉCNICOS</span>
          <h2 class="font-display font-black text-3xl sm:text-5xl text-white uppercase tracking-tight">
            <span data-i18n="proj_title_1">CATÁLOGO DE ENGENHARIA</span><br>
            <span class="text-titanium-300" data-i18n="proj_title_2">COMBATE, AUTONOMIA & HARDWARE</span>
          </h2>
          <p class="text-sm text-titanium-400 font-sans mt-2 max-w-xl" data-i18n="proj_desc">
            Projetos desenvolvidos pela equipe Trincabotz, divididos por limites de peso, requisitos de impacto e algoritmos de controle.
          </p>
        </div>

        <!-- TOOLBAR: BUSCA EM TEMPO REAL & ABAS (PADRÃO BIOPULSE) -->
        <div class="flex flex-col sm:flex-row items-stretch sm:items-center gap-3">
          <!-- INPUT BUSCA RÁPIDA -->
          <div class="relative min-w-[240px] sm:w-72">
            <span class="absolute left-3.5 top-1/2 -translate-y-1/2 text-titanium-400 pointer-events-none">{SVG_SEARCH}</span>
            <input
              id="project-search-input"
              type="text"
              placeholder="Buscar robô, arma, liga... (/)"
              data-i18n-ph="search_ph"
              oninput="handleProjectSearch(this.value)"
              class="w-full pl-9 pr-8 py-2 rounded-lg bg-surface border border-surface-border text-xs font-mono text-white placeholder-titanium-500 focus:border-primary transition-colors outline-none"
            >
            <button id="project-search-clear" onclick="clearProjectSearch()" class="absolute right-2.5 top-1/2 -translate-y-1/2 text-titanium-400 hover:text-white hidden p-1">
              {SVG_CLOSE}
            </button>
          </div>

          <!-- CATEGORY FILTER BUTTONS (TOUCH TARGET 44PX) -->
          <div class="flex flex-wrap items-center gap-1.5 p-1 rounded-xl bg-surface border border-surface-border">
            <button id="filter-btn-all" onclick="filterProjects('all')" class="filter-pill active touch-target px-3.5 py-1.5 rounded-lg text-xs font-mono uppercase tracking-wider bg-primary text-white transition-all" data-i18n="filter_all">
              Todos (22)
            </button>
            <button id="filter-btn-combate" onclick="filterProjects('combate')" class="filter-pill touch-target px-3.5 py-1.5 rounded-lg text-xs font-mono uppercase tracking-wider text-titanium-400 hover:text-white transition-all" data-i18n="filter_combat">
              Combate (13)
            </button>
            <button id="filter-btn-autonomos" onclick="filterProjects('autonomos')" class="filter-pill touch-target px-3.5 py-1.5 rounded-lg text-xs font-mono uppercase tracking-wider text-titanium-400 hover:text-white transition-all" data-i18n="filter_autonomous">
              Autônomos (4)
            </button>
            <button id="filter-btn-sumo" onclick="filterProjects('sumo')" class="filter-pill touch-target px-3.5 py-1.5 rounded-lg text-xs font-mono uppercase tracking-wider text-titanium-400 hover:text-white transition-all" data-i18n="filter_sumo">
              Sumô (3)
            </button>
            <button id="filter-btn-hardware" onclick="filterProjects('hardware')" class="filter-pill touch-target px-3.5 py-1.5 rounded-lg text-xs font-mono uppercase tracking-wider text-titanium-400 hover:text-white transition-all" data-i18n="filter_hardware">
              Hardware (2)
            </button>
          </div>
        </div>
      </div>"""

if old_proj_header in content:
    content = content.replace(old_proj_header, new_proj_header)
    print("Updated proj header and filter buttons with data-i18n")

# Celeritas blueprint card
old_celeritas_box = """        <div class="flex flex-col lg:flex-row lg:items-center justify-between gap-6 mb-8 pb-6 border-b border-surface-border">
          <div>
            <div class="inline-flex items-center gap-2 px-3 py-1 rounded bg-surface-raised border border-surface-border text-titanium-300 text-xs font-mono uppercase mb-3">
              <span>Projeto em Destaque</span>
              <span>·</span>
              <span>Algoritmos Preditivos & Downforce</span>
            </div>
            <h3 class="font-display font-black text-4xl sm:text-5xl text-white uppercase tracking-tight">Celeritas</h3>
            <p class="text-sm font-mono text-titanium-400 mt-1">Seguidor de Linha Pro · Processador STM32 ARM Cortex-M4 a 170 MHz</p>
          </div>
          <div class="flex flex-wrap items-center gap-3 font-mono text-xs">
            <div class="px-4 py-2.5 rounded bg-surface-raised border border-surface-border text-left sm:text-right">
              <span class="text-[10px] text-titanium-400 uppercase block tracking-wider">Frequência da CPU</span>
              <span class="text-white font-medium">170 MHz · FPU Integrada</span>
            </div>
            <div class="px-4 py-2.5 rounded bg-surface-raised border border-surface-border text-left sm:text-right">
              <span class="text-[10px] text-titanium-400 uppercase block tracking-wider">Sensores Ópticos</span>
              <span class="text-white font-medium">16 Sensores Calibrados</span>
            </div>
            <button onclick="openRobotModal('celeritas')" class="touch-target agency-btn px-5 py-2.5 rounded bg-surface-raised hover:bg-surface border border-surface-border text-white font-mono text-xs uppercase tracking-wider transition-all">
              <span>Detalhes Técnicos</span>
              <span class="ml-1.5">{SVG_ARROW_RIGHT}</span>
            </button>
          </div>
        </div>

        <div class="grid grid-cols-1 lg:grid-cols-12 gap-8 items-center">
          <div class="lg:col-span-5 relative h-72 sm:h-80 rounded-xl overflow-hidden border border-surface-border bg-surface-raised agency-img-frame">
            <img src="assets/robos/celeritas.jpg" alt="Celeritas Seguidor de Linha" class="w-full h-full object-cover">
          </div>
          <div class="lg:col-span-7 grid grid-cols-1 sm:grid-cols-2 gap-4 text-xs font-mono">
            <div class="p-4 rounded-xl bg-surface-raised border border-surface-border">
              <span class="text-white font-medium block mb-1">01 · Mapeamento em Memória</span>
              <p class="text-titanium-400 text-xs font-sans leading-relaxed">Volta de reconhecimento inicial que armazena os trechos de curva, retas e marcadores na Flash do microcontrolador.</p>
            </div>
            <div class="p-4 rounded-xl bg-surface-raised border border-surface-border">
              <span class="text-white font-medium block mb-1">02 · Corrida Preditiva</span>
              <p class="text-titanium-400 text-xs font-sans leading-relaxed">Executa a volta principal no limite de aderência calculando aceleração e frenagem antes do início das curvas.</p>
            </div>
            <div class="p-4 rounded-xl bg-surface-raised border border-surface-border">
              <span class="text-white font-medium block mb-1">03 · Turbina de Sucção (Downforce)</span>
              <p class="text-titanium-400 text-xs font-sans leading-relaxed">Turbina aeroespacial a mais de 35.000 RPM que gera pressão negativa inferior, evitando derrapagens laterais.</p>
            </div>
            <div class="p-4 rounded-xl bg-surface-raised border border-surface-border">
              <span class="text-white font-medium block mb-1">04 · Controle PID Feedforward</span>
              <p class="text-titanium-400 text-xs font-sans leading-relaxed">Malha fechada com amostragem acima de 1 kHz para resposta contínua e correção de erro em alta velocidade.</p>
            </div>
          </div>
        </div>"""

new_celeritas_box = """        <div class="flex flex-col lg:flex-row lg:items-center justify-between gap-6 mb-8 pb-6 border-b border-surface-border">
          <div>
            <div class="inline-flex items-center gap-2 px-3 py-1 rounded bg-surface-raised border border-surface-border text-titanium-300 text-xs font-mono uppercase mb-3">
              <span data-i18n="feat_badge">Projeto em Destaque</span>
              <span>·</span>
              <span data-i18n="feat_sub">Algoritmos Preditivos & Downforce</span>
            </div>
            <h3 class="font-display font-black text-4xl sm:text-5xl text-white uppercase tracking-tight">Celeritas</h3>
            <p class="text-sm font-mono text-titanium-400 mt-1" data-i18n="feat_desc">Seguidor de Linha Pro · Processador STM32 ARM Cortex-M4 a 170 MHz</p>
          </div>
          <div class="flex flex-wrap items-center gap-3 font-mono text-xs">
            <div class="px-4 py-2.5 rounded bg-surface-raised border border-surface-border text-left sm:text-right">
              <span class="text-[10px] text-titanium-400 uppercase block tracking-wider" data-i18n="feat_cpu_label">Frequência da CPU</span>
              <span class="text-white font-medium" data-i18n="feat_cpu_val">170 MHz · FPU Integrada</span>
            </div>
            <div class="px-4 py-2.5 rounded bg-surface-raised border border-surface-border text-left sm:text-right">
              <span class="text-[10px] text-titanium-400 uppercase block tracking-wider" data-i18n="feat_sensors_label">Sensores Ópticos</span>
              <span class="text-white font-medium" data-i18n="feat_sensors_val">16 Sensores Calibrados</span>
            </div>
            <button onclick="openRobotModal('celeritas')" class="touch-target agency-btn px-5 py-2.5 rounded bg-surface-raised hover:bg-surface border border-surface-border text-white font-mono text-xs uppercase tracking-wider transition-all">
              <span data-i18n="feat_btn_details">Detalhes Técnicos</span>
              <span class="ml-1.5">{SVG_ARROW_RIGHT}</span>
            </button>
          </div>
        </div>

        <div class="grid grid-cols-1 lg:grid-cols-12 gap-8 items-center">
          <div class="lg:col-span-5 relative h-72 sm:h-80 rounded-xl overflow-hidden border border-surface-border bg-surface-raised agency-img-frame">
            <img src="assets/robos/celeritas.jpg" alt="Celeritas Seguidor de Linha" class="w-full h-full object-cover">
          </div>
          <div class="lg:col-span-7 grid grid-cols-1 sm:grid-cols-2 gap-4 text-xs font-mono">
            <div class="p-4 rounded-xl bg-surface-raised border border-surface-border">
              <span class="text-white font-medium block mb-1" data-i18n="feat_bento_1_title">01 · Mapeamento em Memória</span>
              <p class="text-titanium-400 text-xs font-sans leading-relaxed" data-i18n="feat_bento_1_desc">Volta de reconhecimento inicial que armazena os trechos de curva, retas e marcadores na Flash do microcontrolador.</p>
            </div>
            <div class="p-4 rounded-xl bg-surface-raised border border-surface-border">
              <span class="text-white font-medium block mb-1" data-i18n="feat_bento_2_title">02 · Corrida Preditiva</span>
              <p class="text-titanium-400 text-xs font-sans leading-relaxed" data-i18n="feat_bento_2_desc">Executa a volta principal no limite de aderência calculando aceleração e frenagem antes do início das curvas.</p>
            </div>
            <div class="p-4 rounded-xl bg-surface-raised border border-surface-border">
              <span class="text-white font-medium block mb-1" data-i18n="feat_bento_3_title">03 · Turbina de Sucção (Downforce)</span>
              <p class="text-titanium-400 text-xs font-sans leading-relaxed" data-i18n="feat_bento_3_desc">Turbina aeroespacial a mais de 35.000 RPM que gera pressão negativa inferior, evitando derrapagens laterais.</p>
            </div>
            <div class="p-4 rounded-xl bg-surface-raised border border-surface-border">
              <span class="text-white font-medium block mb-1" data-i18n="feat_bento_4_title">04 · Controle PID Feedforward</span>
              <p class="text-titanium-400 text-xs font-sans leading-relaxed" data-i18n="feat_bento_4_desc">Malha fechada com amostragem acima de 1 kHz para resposta contínua e correção de erro em alta velocidade.</p>
            </div>
          </div>
        </div>"""

if old_celeritas_box in content:
    content = content.replace(old_celeritas_box, new_celeritas_box)
    print("Updated celeritas blueprint box with data-i18n")

old_empty_state = """      <!-- EMPTY STATE (BEYOND HAPPY PATH) -->
      <div id="projects-empty-state" class="hidden p-12 text-center rounded-xl bg-surface border border-surface-border my-6">
        <p class="font-mono text-sm text-titanium-400 uppercase tracking-wider mb-2">Nenhum projeto registrado nesta categoria</p>
        <button onclick="filterProjects('all')" class="mt-4 px-4 py-2 rounded bg-surface-raised border border-surface-border text-xs font-mono text-titanium-200 hover:text-white transition-colors">Exibir catálogo completo (22)</button>
      </div>"""

new_empty_state = """      <!-- EMPTY STATE (BEYOND HAPPY PATH) -->
      <div id="projects-empty-state" class="hidden p-12 text-center rounded-xl bg-surface border border-surface-border my-6">
        <p class="font-mono text-sm text-titanium-400 uppercase tracking-wider mb-2" data-i18n="empty_projects_text">Nenhum projeto registrado nesta categoria</p>
        <button onclick="filterProjects('all')" class="mt-4 px-4 py-2 rounded bg-surface-raised border border-surface-border text-xs font-mono text-titanium-200 hover:text-white transition-colors" data-i18n="empty_projects_btn">Exibir catálogo completo (22)</button>
      </div>"""

if old_empty_state in content:
    content = content.replace(old_empty_state, new_empty_state)
    print("Updated empty state with data-i18n")

# 6. Section 04 - Ações & Eventos
old_acoes_block = """      <div class="mb-12 border-b border-surface-border pb-8 max-w-3xl">
        <span class="text-xs font-mono font-bold tracking-[0.25em] text-primary uppercase block mb-2">03 · EXTENSÃO & EVENTOS</span>
        <h2 class="font-display font-black text-3xl sm:text-5xl text-white uppercase tracking-tight mb-4">
          AÇÕES NA COMUNIDADE<br>
          <span class="text-titanium-300">& ARENAS COMPETITIVAS</span>
        </h2>
        <p class="text-sm text-titanium-400 font-sans leading-relaxed">
          Iniciativas de extensão levando kits didáticos e robótica para escolas públicas de Belo Horizonte e disputas no cenário nacional.
        </p>
      </div>

      <!-- HIERARQUIA ASSIMÉTRICA: HISTÓRIA PRINCIPAL + COMPANION -->
      <div class="grid grid-cols-1 lg:grid-cols-12 gap-8 mb-12">
        
        <!-- HISTÓRIA DESTAQUE: ESCOLA MADRE GERTRUDES (7 COLS) -->
        <div class="lg:col-span-7 rounded-xl bg-surface border border-surface-border overflow-hidden flex flex-col justify-between">
          <div class="relative h-72 sm:h-80 w-full overflow-hidden bg-surface-raised agency-img-frame">
            <img src="assets/acoes/oficina_madre_gertrudes.jpg" alt="Oficinas na Escola Madre Gertrudes" class="w-full h-full object-cover">
          </div>
          <div class="p-8">
            <div class="flex items-center gap-3 text-xs font-mono text-titanium-400 mb-3">
              <span>Oficinas Escolares</span>
              <span>·</span>
              <span>Belo Horizonte</span>
            </div>
            <h3 class="font-display font-bold text-2xl text-white uppercase mb-3">
              Oficinas de Robótica na Escola Madre Gertrudes
            </h3>
            <p class="text-sm text-titanium-300 font-sans leading-relaxed mb-6">
              Membros da equipe levaram circuitos eletrônicos, kits didáticos e demonstrações práticas para alunos da rede pública estadual e municipal, estimulando o raciocínio lógico, a matemática e o interesse pelas carreiras de engenharia.
            </p>
            <div class="grid grid-cols-3 gap-4 pt-6 border-t border-surface-border text-xs font-mono">
              <div>
                <span class="text-[10px] text-titanium-500 uppercase block tracking-wider">Atendidos</span>
                <span class="text-white font-medium text-lg">+350</span>
              </div>
              <div>
                <span class="text-[10px] text-titanium-500 uppercase block tracking-wider">Kits</span>
                <span class="text-white font-medium text-lg">40</span>
              </div>
              <div>
                <span class="text-[10px] text-titanium-500 uppercase block tracking-wider">Escolas</span>
                <span class="text-white font-medium text-lg">8</span>
              </div>
            </div>
          </div>
        </div>

        <!-- HISTÓRIAS SECUNDÁRIAS (5 COLS) -->
        <div class="lg:col-span-5 flex flex-col gap-6">
          
          <div class="p-6 rounded-xl bg-surface border border-surface-border flex-1 flex flex-col justify-between">
            <div>
              <div class="flex items-center gap-2 text-xs font-mono text-titanium-400 mb-2">
                <span>Competições Oficiais</span>
                <span>·</span>
                <span>RoboCore RCX</span>
              </div>
              <h4 class="font-display font-bold text-xl text-white uppercase mb-2">
                Expedição nas Arenas Nacionais
              </h4>
              <p class="text-xs text-titanium-300 font-sans leading-relaxed">
                Manutenção e reparos em ritmo acelerado nos boxes da RoboCore Experience e Winter Challenge, com presença de combatentes como Astérion, Cáragor e F-18.
              </p>
            </div>
            <div class="mt-4 pt-4 border-t border-surface-border text-xs font-mono text-titanium-400 flex items-center justify-between">
              <span>Circuito 2024 · 2025</span>
              <span class="text-titanium-300">Pódios Oficiais</span>
            </div>
          </div>

          <div class="p-6 rounded-xl bg-surface border border-surface-border flex-1 flex flex-col justify-between">
            <div>
              <div class="flex items-center gap-2 text-xs font-mono text-titanium-400 mb-2">
                <span>Divulgação Científica</span>
                <span>·</span>
                <span>Semana de C&T CEFET-MG</span>
              </div>
              <h4 class="font-display font-bold text-xl text-white uppercase mb-2">
                Mostras Técnicas e Oficinas Abertas
              </h4>
              <p class="text-xs text-titanium-300 font-sans leading-relaxed">
                Abertura das oficinas e laboratórios para a comunidade acadêmica e visitantes, com demonstrações de controle de motores brushless, sensores e conformação de materiais.
              </p>
            </div>
            <div class="mt-4 pt-4 border-t border-surface-border text-xs font-mono text-titanium-400 flex items-center justify-between">
              <span>+2.000 Visitantes</span>
              <span class="text-titanium-300">32 Horas de Oficinas</span>
            </div>
          </div>

        </div>"""

new_acoes_block = """      <div class="mb-12 border-b border-surface-border pb-8 max-w-3xl">
        <span class="text-xs font-mono font-bold tracking-[0.25em] text-primary uppercase block mb-2" data-i18n="actions_eyebrow">03 · EXTENSÃO & EVENTOS</span>
        <h2 class="font-display font-black text-3xl sm:text-5xl text-white uppercase tracking-tight mb-4">
          <span data-i18n="actions_title_1">AÇÕES NA COMUNIDADE</span><br>
          <span class="text-titanium-300" data-i18n="actions_title_2">& ARENAS COMPETITIVAS</span>
        </h2>
        <p class="text-sm text-titanium-400 font-sans leading-relaxed" data-i18n="actions_desc">
          Iniciativas de extensão levando kits didáticos e robótica para escolas públicas de Belo Horizonte e disputas no cenário nacional.
        </p>
      </div>

      <!-- HIERARQUIA ASSIMÉTRICA: HISTÓRIA PRINCIPAL + COMPANION -->
      <div class="grid grid-cols-1 lg:grid-cols-12 gap-8 mb-12">
        
        <!-- HISTÓRIA DESTAQUE: ESCOLA MADRE GERTRUDES (7 COLS) -->
        <div class="lg:col-span-7 rounded-xl bg-surface border border-surface-border overflow-hidden flex flex-col justify-between">
          <div class="relative h-72 sm:h-80 w-full overflow-hidden bg-surface-raised agency-img-frame">
            <img src="assets/acoes/oficina_madre_gertrudes.jpg" alt="Oficinas na Escola Madre Gertrudes" class="w-full h-full object-cover">
          </div>
          <div class="p-8">
            <div class="flex items-center gap-3 text-xs font-mono text-titanium-400 mb-3">
              <span data-i18n="action_1_cat">Oficinas Escolares · Belo Horizonte</span>
            </div>
            <h3 class="font-display font-bold text-2xl text-white uppercase mb-3" data-i18n="action_1_title">
              Oficinas de Robótica na Escola Madre Gertrudes
            </h3>
            <p class="text-sm text-titanium-300 font-sans leading-relaxed mb-6" data-i18n="action_1_desc">
              Membros da equipe levaram circuitos eletrônicos, kits didáticos e demonstrações práticas para alunos da rede pública estadual e municipal, estimulando o raciocínio lógico, a matemática e o interesse pelas carreiras de engenharia.
            </p>
            <div class="grid grid-cols-3 gap-4 pt-6 border-t border-surface-border text-xs font-mono">
              <div>
                <span class="text-[10px] text-titanium-500 uppercase block tracking-wider" data-i18n="action_1_m1">Atendidos</span>
                <span class="text-white font-medium text-lg">+350</span>
              </div>
              <div>
                <span class="text-[10px] text-titanium-500 uppercase block tracking-wider" data-i18n="action_1_m2">Kits</span>
                <span class="text-white font-medium text-lg">40</span>
              </div>
              <div>
                <span class="text-[10px] text-titanium-500 uppercase block tracking-wider" data-i18n="action_1_m3">Escolas</span>
                <span class="text-white font-medium text-lg">8</span>
              </div>
            </div>
          </div>
        </div>

        <!-- HISTÓRIAS SECUNDÁRIAS (5 COLS) -->
        <div class="lg:col-span-5 flex flex-col gap-6">
          
          <div class="p-6 rounded-xl bg-surface border border-surface-border flex-1 flex flex-col justify-between">
            <div>
              <div class="flex items-center gap-2 text-xs font-mono text-titanium-400 mb-2">
                <span data-i18n="action_2_cat">Competições Oficiais · RoboCore RCX</span>
              </div>
              <h4 class="font-display font-bold text-xl text-white uppercase mb-2" data-i18n="action_2_title">
                Expedição nas Arenas Nacionais
              </h4>
              <p class="text-xs text-titanium-300 font-sans leading-relaxed" data-i18n="action_2_desc">
                Manutenção e reparos em ritmo acelerado nos boxes da RoboCore Experience e Winter Challenge, com presença de combatentes como Astérion, Cáragor e F-18.
              </p>
            </div>
            <div class="mt-4 pt-4 border-t border-surface-border text-xs font-mono text-titanium-400 flex items-center justify-between">
              <span data-i18n="action_2_m1">Circuito 2024 · 2025</span>
              <span class="text-titanium-300" data-i18n="action_2_m2">Pódios Oficiais</span>
            </div>
          </div>

          <div class="p-6 rounded-xl bg-surface border border-surface-border flex-1 flex flex-col justify-between">
            <div>
              <div class="flex items-center gap-2 text-xs font-mono text-titanium-400 mb-2">
                <span data-i18n="action_3_cat">Divulgação Científica · Semana de C&T CEFET-MG</span>
              </div>
              <h4 class="font-display font-bold text-xl text-white uppercase mb-2" data-i18n="action_3_title">
                Mostras Técnicas e Oficinas Abertas
              </h4>
              <p class="text-xs text-titanium-300 font-sans leading-relaxed" data-i18n="action_3_desc">
                Abertura das oficinas e laboratórios para a comunidade acadêmica e visitantes, com demonstrações de controle de motores brushless, sensores e conformação de materiais.
              </p>
            </div>
            <div class="mt-4 pt-4 border-t border-surface-border text-xs font-mono text-titanium-400 flex items-center justify-between">
              <span data-i18n="action_3_m1">+2.000 Visitantes</span>
              <span class="text-titanium-300" data-i18n="action_3_m2">32 Horas de Oficinas</span>
            </div>
          </div>

        </div>"""

if old_acoes_block in content:
    content = content.replace(old_acoes_block, new_acoes_block)
    print("Updated acoes block with data-i18n")

# 7. Section 05 - Parcerias
old_parcerias_header = """      <div class="mb-12 border-b border-surface-border pb-8 max-w-3xl">
        <span class="text-xs font-mono font-bold tracking-[0.25em] text-primary uppercase block mb-2">04 · PARCERIAS INSTITUCIONAIS</span>
        <h2 class="font-display font-black text-3xl sm:text-5xl text-white uppercase tracking-tight mb-4">
          PLANO DE COTAS 2025<br>
          <span class="text-titanium-300">INDÚSTRIA & TECNOLOGIA</span>
        </h2>
        <p class="text-sm text-titanium-400 font-sans leading-relaxed">
          Não atuamos com orçamentos comerciais; construímos parcerias com empresas que buscam visibilidade técnica em competições e acesso direto aos estudantes de engenharia do CEFET-MG.
        </p>
      </div>

      <!-- DOWNLOAD OFFICIAL DOCUMENTS CALLOUT -->
      <div class="mb-12 p-6 rounded-xl bg-surface border border-surface-border flex flex-col sm:flex-row sm:items-center justify-between gap-4">
        <div class="flex items-center gap-4">
          <div class="w-10 h-10 rounded-lg bg-surface-raised border border-surface-border flex items-center justify-center text-primary shrink-0">
            {SVG_DOWNLOAD}
          </div>
          <div>
            <h4 class="font-display font-bold text-white text-base uppercase">Documentação Oficial de Parceria</h4>
            <p class="text-xs text-titanium-400 font-sans">Acesse a proposta completa com detalhamento de contrapartidas, alcance nas redes (+23.500 visualizações) e cotas.</p>
          </div>
        </div>
        <div class="flex flex-wrap items-center gap-3">
          <a href="assets/docs/proposta_parceria_trincabotz_2025.pdf" download class="touch-target agency-btn px-4 py-2 rounded bg-surface-raised hover:bg-surface border border-surface-border text-xs font-mono text-white transition-all">
            <span>Proposta 2025 (PDF)</span>
            <span class="ml-2">{SVG_DOWNLOAD}</span>
          </a>
          <a href="assets/docs/midia_kit_trincabotz.pdf" download class="touch-target agency-btn px-4 py-2 rounded bg-surface-raised hover:bg-surface border border-surface-border text-xs font-mono text-white transition-all">
            <span>Mídia Kit (PDF)</span>
            <span class="ml-2">{SVG_DOWNLOAD}</span>
          </a>
        </div>
      </div>"""

new_parcerias_header = """      <div class="mb-12 border-b border-surface-border pb-8 max-w-3xl">
        <span class="text-xs font-mono font-bold tracking-[0.25em] text-primary uppercase block mb-2" data-i18n="part_eyebrow">04 · PARCERIAS INSTITUCIONAIS</span>
        <h2 class="font-display font-black text-3xl sm:text-5xl text-white uppercase tracking-tight mb-4">
          <span data-i18n="part_title_1">PLANO DE COTAS 2025</span><br>
          <span class="text-titanium-300" data-i18n="part_title_2">INDÚSTRIA & TECNOLOGIA</span>
        </h2>
        <p class="text-sm text-titanium-400 font-sans leading-relaxed" data-i18n="part_desc">
          Não atuamos com orçamentos comerciais; construímos parcerias com empresas que buscam visibilidade técnica em competições e acesso direto aos estudantes de engenharia do CEFET-MG.
        </p>
      </div>

      <!-- DOWNLOAD OFFICIAL DOCUMENTS CALLOUT -->
      <div class="mb-12 p-6 rounded-xl bg-surface border border-surface-border flex flex-col sm:flex-row sm:items-center justify-between gap-4">
        <div class="flex items-center gap-4">
          <div class="w-10 h-10 rounded-lg bg-surface-raised border border-surface-border flex items-center justify-center text-primary shrink-0">
            {SVG_DOWNLOAD}
          </div>
          <div>
            <h4 class="font-display font-bold text-white text-base uppercase" data-i18n="part_callout_title">Documentação Oficial de Parceria</h4>
            <p class="text-xs text-titanium-400 font-sans" data-i18n="part_callout_desc">Acesse a proposta completa com detalhamento de contrapartidas, alcance nas redes (+23.500 visualizações) e cotas.</p>
          </div>
        </div>
        <div class="flex flex-wrap items-center gap-3">
          <a href="assets/docs/proposta_parceria_trincabotz_2025.pdf" download class="touch-target agency-btn px-4 py-2 rounded bg-surface-raised hover:bg-surface border border-surface-border text-xs font-mono text-white transition-all">
            <span data-i18n="part_btn_prop">Proposta 2025 (PDF)</span>
            <span class="ml-2">{SVG_DOWNLOAD}</span>
          </a>
          <a href="assets/docs/midia_kit_trincabotz.pdf" download class="touch-target agency-btn px-4 py-2 rounded bg-surface-raised hover:bg-surface border border-surface-border text-xs font-mono text-white transition-all">
            <span data-i18n="part_btn_media">Mídia Kit (PDF)</span>
            <span class="ml-2">{SVG_DOWNLOAD}</span>
          </a>
        </div>
      </div>"""

if old_parcerias_header in content:
    content = content.replace(old_parcerias_header, new_parcerias_header)
    print("Updated parcerias header and callout with data-i18n")

# Cotas Cards
old_cotas_block = """        <!-- COTA APOIO -->
        <div class="p-6 rounded-xl bg-surface border border-surface-border flex flex-col justify-between group hover:-translate-y-0.5 transition-transform">
          <div>
            <span class="text-[10px] font-mono uppercase tracking-wider text-titanium-400 block mb-2">01 · Apoio</span>
            <div class="font-display font-bold text-xl text-white uppercase mb-1">Até R$ 1.500</div>
            <h3 class="font-mono text-xs text-titanium-300 uppercase mb-3">Insumos & Permuta</h3>
            <p class="text-xs text-titanium-400 font-sans leading-relaxed mb-4">Fornecimento de ferramentas, componentes, insumos e serviços de corte essenciais para a equipe.</p>
            <div class="space-y-2 pt-4 border-t border-surface-border text-xs text-titanium-300 font-sans">
              <div class="flex items-start gap-2">{SVG_CHECK} <span>Certificado anual</span></div>
              <div class="flex items-start gap-2">{SVG_CHECK} <span>Logo no site oficial</span></div>
              <div class="flex items-start gap-2">{SVG_CHECK} <span>Divulgação nas redes</span></div>
            </div>
          </div>
          <div class="mt-6 pt-3">
            <a href="#contato-form" class="touch-target block text-center py-2 rounded bg-surface-raised border border-surface-border text-xs font-mono text-titanium-200 hover:text-white hover:border-titanium-400 transition-all">Selecionar</a>
          </div>
        </div>

        <!-- COTA BRONZE -->
        <div class="p-6 rounded-xl bg-surface border border-surface-border flex flex-col justify-between group hover:-translate-y-0.5 transition-transform">
          <div>
            <span class="text-[10px] font-mono uppercase tracking-wider text-titanium-400 block mb-2">02 · Bronze</span>
            <div class="font-display font-bold text-xl text-white uppercase mb-1">R$ 1.5k a 4k</div>
            <h3 class="font-mono text-xs text-titanium-300 uppercase mb-3">Exposição Regional</h3>
            <p class="text-xs text-titanium-400 font-sans leading-relaxed mb-4">Divulgação em banners de eventos, feiras tecnológicas e nos vídeos do YouTube (+9.200 views/ano).</p>
            <div class="space-y-2 pt-4 border-t border-surface-border text-xs text-titanium-300 font-sans">
              <div class="flex items-start gap-2">{SVG_CHECK} <span>Benefícios Apoio</span></div>
              <div class="flex items-start gap-2">{SVG_CHECK} <span>Banner em eventos</span></div>
              <div class="flex items-start gap-2">{SVG_CHECK} <span>Vídeos no YouTube</span></div>
            </div>
          </div>
          <div class="mt-6 pt-3">
            <a href="#contato-form" class="touch-target block text-center py-2 rounded bg-surface-raised border border-surface-border text-xs font-mono text-titanium-200 hover:text-white hover:border-titanium-400 transition-all">Selecionar</a>
          </div>
        </div>

        <!-- COTA PRATA -->
        <div class="p-6 rounded-xl bg-surface border border-surface-border flex flex-col justify-between group hover:-translate-y-0.5 transition-transform">
          <div>
            <span class="text-[10px] font-mono uppercase tracking-wider text-titanium-400 block mb-2">03 · Prata</span>
            <div class="font-display font-bold text-xl text-white uppercase mb-1">R$ 4k a 8k</div>
            <h3 class="font-mono text-xs text-titanium-300 uppercase mb-3">Camisa Oficial</h3>
            <p class="text-xs text-titanium-400 font-sans leading-relaxed mb-4">Logomarca estampada na camisa oficial anual e presença em torneios nacionais com relatório.</p>
            <div class="space-y-2 pt-4 border-t border-surface-border text-xs text-titanium-300 font-sans">
              <div class="flex items-start gap-2">{SVG_CHECK} <span>Benefícios Bronze</span></div>
              <div class="flex items-start gap-2">{SVG_CHECK} <span>Camisa da equipe</span></div>
              <div class="flex items-start gap-2">{SVG_CHECK} <span>Relatório anual</span></div>
            </div>
          </div>
          <div class="mt-6 pt-3">
            <a href="#contato-form" class="touch-target block text-center py-2 rounded bg-surface-raised border border-surface-border text-xs font-mono text-titanium-200 hover:text-white hover:border-titanium-400 transition-all">Selecionar</a>
          </div>
        </div>

        <!-- COTA OURO (DESTAQUE) -->
        <div class="p-6 rounded-xl bg-surface border border-primary/40 flex flex-col justify-between group hover:-translate-y-0.5 transition-transform">
          <div>
            <span class="text-[10px] font-mono uppercase tracking-wider text-primary font-bold block mb-2">04 · Ouro</span>
            <div class="font-display font-bold text-xl text-white uppercase mb-1">R$ 8k a 16k</div>
            <h3 class="font-mono text-xs text-titanium-300 uppercase mb-3">Logo nas Armaduras</h3>
            <p class="text-xs text-titanium-400 font-sans leading-relaxed mb-4">Logomarca adesivada diretamente nos robôs de combate em arena (Astérion, Celeritas, F-18).</p>
            <div class="space-y-2 pt-4 border-t border-surface-border text-xs text-titanium-300 font-sans">
              <div class="flex items-start gap-2">{SVG_CHECK} <span>Benefícios Prata</span></div>
              <div class="flex items-start gap-2">{SVG_CHECK} <span>Logo nas armaduras</span></div>
              <div class="flex items-start gap-2">{SVG_CHECK} <span>Posição na camisa</span></div>
            </div>
          </div>
          <div class="mt-6 pt-3">
            <a href="#contato-form" class="touch-target block text-center py-2 rounded bg-surface-raised border border-surface-border text-xs font-mono text-titanium-200 hover:text-white hover:border-titanium-400 transition-all">Selecionar</a>
          </div>
        </div>

        <!-- COTA DIAMANTE (MASTER) -->
        <div class="p-6 rounded-xl bg-surface-raised border border-primary/60 flex flex-col justify-between group hover:-translate-y-0.5 transition-transform">
          <div>
            <span class="text-[10px] font-mono uppercase tracking-wider text-primary font-bold block mb-2">05 · Diamante Master</span>
            <div class="font-display font-bold text-xl text-white uppercase mb-1">A partir R$ 16k</div>
            <h3 class="font-mono text-xs text-titanium-300 uppercase mb-3">Naming Rights</h3>
            <p class="text-xs text-titanium-400 font-sans leading-relaxed mb-4">Parceria estratégica máxima com naming rights de projetos e recrutamento prioritário no CEFET.</p>
            <div class="space-y-2 pt-4 border-t border-surface-border text-xs text-titanium-300 font-sans">
              <div class="flex items-start gap-2">{SVG_CHECK} <span>Benefícios Ouro</span></div>
              <div class="flex items-start gap-2">{SVG_CHECK} <span>Naming rights de robô</span></div>
              <div class="flex items-start gap-2">{SVG_CHECK} <span>Acesso a talentos</span></div>
            </div>
          </div>
          <div class="mt-6 pt-3">
            <a href="#contato-form" class="touch-target agency-btn block text-center py-2 rounded bg-primary text-white text-xs font-mono font-bold hover:bg-primary-hover transition-all">Selecionar</a>
          </div>
        </div>"""

new_cotas_block = """        <!-- COTA APOIO -->
        <div class="p-6 rounded-xl bg-surface border border-surface-border flex flex-col justify-between group hover:-translate-y-0.5 transition-transform">
          <div>
            <span class="text-[10px] font-mono uppercase tracking-wider text-titanium-400 block mb-2" data-i18n="cota_1_tag">01 · Apoio</span>
            <div class="font-display font-bold text-xl text-white uppercase mb-1" data-i18n="cota_1_val">Até R$ 1.500</div>
            <h3 class="font-mono text-xs text-titanium-300 uppercase mb-3" data-i18n="cota_1_name">Insumos & Permuta</h3>
            <p class="text-xs text-titanium-400 font-sans leading-relaxed mb-4" data-i18n="cota_1_desc">Fornecimento de ferramentas, componentes, insumos e serviços de corte essenciais para a equipe.</p>
            <div class="space-y-2 pt-4 border-t border-surface-border text-xs text-titanium-300 font-sans">
              <div class="flex items-start gap-2">{SVG_CHECK} <span data-i18n="cota_1_b1">Certificado anual</span></div>
              <div class="flex items-start gap-2">{SVG_CHECK} <span data-i18n="cota_1_b2">Logo no site oficial</span></div>
              <div class="flex items-start gap-2">{SVG_CHECK} <span data-i18n="cota_1_b3">Divulgação nas redes</span></div>
            </div>
          </div>
          <div class="mt-6 pt-3">
            <a href="#contato-form" class="touch-target block text-center py-2 rounded bg-surface-raised border border-surface-border text-xs font-mono text-titanium-200 hover:text-white hover:border-titanium-400 transition-all" data-i18n="cota_select_btn">Selecionar</a>
          </div>
        </div>

        <!-- COTA BRONZE -->
        <div class="p-6 rounded-xl bg-surface border border-surface-border flex flex-col justify-between group hover:-translate-y-0.5 transition-transform">
          <div>
            <span class="text-[10px] font-mono uppercase tracking-wider text-titanium-400 block mb-2" data-i18n="cota_2_tag">02 · Bronze</span>
            <div class="font-display font-bold text-xl text-white uppercase mb-1" data-i18n="cota_2_val">R$ 1.5k a 4k</div>
            <h3 class="font-mono text-xs text-titanium-300 uppercase mb-3" data-i18n="cota_2_name">Exposição Regional</h3>
            <p class="text-xs text-titanium-400 font-sans leading-relaxed mb-4" data-i18n="cota_2_desc">Divulgação em banners de eventos, feiras tecnológicas e nos vídeos do YouTube (+9.200 views/ano).</p>
            <div class="space-y-2 pt-4 border-t border-surface-border text-xs text-titanium-300 font-sans">
              <div class="flex items-start gap-2">{SVG_CHECK} <span data-i18n="cota_2_b1">Benefícios Apoio</span></div>
              <div class="flex items-start gap-2">{SVG_CHECK} <span data-i18n="cota_2_b2">Banner em eventos</span></div>
              <div class="flex items-start gap-2">{SVG_CHECK} <span data-i18n="cota_2_b3">Vídeos no YouTube</span></div>
            </div>
          </div>
          <div class="mt-6 pt-3">
            <a href="#contato-form" class="touch-target block text-center py-2 rounded bg-surface-raised border border-surface-border text-xs font-mono text-titanium-200 hover:text-white hover:border-titanium-400 transition-all" data-i18n="cota_select_btn">Selecionar</a>
          </div>
        </div>

        <!-- COTA PRATA -->
        <div class="p-6 rounded-xl bg-surface border border-surface-border flex flex-col justify-between group hover:-translate-y-0.5 transition-transform">
          <div>
            <span class="text-[10px] font-mono uppercase tracking-wider text-titanium-400 block mb-2" data-i18n="cota_3_tag">03 · Prata</span>
            <div class="font-display font-bold text-xl text-white uppercase mb-1" data-i18n="cota_3_val">R$ 4k a 8k</div>
            <h3 class="font-mono text-xs text-titanium-300 uppercase mb-3" data-i18n="cota_3_name">Camisa Oficial</h3>
            <p class="text-xs text-titanium-400 font-sans leading-relaxed mb-4" data-i18n="cota_3_desc">Logomarca estampada na camisa oficial anual e presença em torneios nacionais com relatório.</p>
            <div class="space-y-2 pt-4 border-t border-surface-border text-xs text-titanium-300 font-sans">
              <div class="flex items-start gap-2">{SVG_CHECK} <span data-i18n="cota_3_b1">Benefícios Bronze</span></div>
              <div class="flex items-start gap-2">{SVG_CHECK} <span data-i18n="cota_3_b2">Camisa da equipe</span></div>
              <div class="flex items-start gap-2">{SVG_CHECK} <span data-i18n="cota_3_b3">Relatório anual</span></div>
            </div>
          </div>
          <div class="mt-6 pt-3">
            <a href="#contato-form" class="touch-target block text-center py-2 rounded bg-surface-raised border border-surface-border text-xs font-mono text-titanium-200 hover:text-white hover:border-titanium-400 transition-all" data-i18n="cota_select_btn">Selecionar</a>
          </div>
        </div>

        <!-- COTA OURO (DESTAQUE) -->
        <div class="p-6 rounded-xl bg-surface border border-primary/40 flex flex-col justify-between group hover:-translate-y-0.5 transition-transform">
          <div>
            <span class="text-[10px] font-mono uppercase tracking-wider text-primary font-bold block mb-2" data-i18n="cota_4_tag">04 · Ouro</span>
            <div class="font-display font-bold text-xl text-white uppercase mb-1" data-i18n="cota_4_val">R$ 8k a 16k</div>
            <h3 class="font-mono text-xs text-titanium-300 uppercase mb-3" data-i18n="cota_4_name">Logo nas Armaduras</h3>
            <p class="text-xs text-titanium-400 font-sans leading-relaxed mb-4" data-i18n="cota_4_desc">Logomarca adesivada diretamente nos robôs de combate em arena (Astérion, Celeritas, F-18).</p>
            <div class="space-y-2 pt-4 border-t border-surface-border text-xs text-titanium-300 font-sans">
              <div class="flex items-start gap-2">{SVG_CHECK} <span data-i18n="cota_4_b1">Benefícios Prata</span></div>
              <div class="flex items-start gap-2">{SVG_CHECK} <span data-i18n="cota_4_b2">Logo nas armaduras</span></div>
              <div class="flex items-start gap-2">{SVG_CHECK} <span data-i18n="cota_4_b3">Posição na camisa</span></div>
            </div>
          </div>
          <div class="mt-6 pt-3">
            <a href="#contato-form" class="touch-target block text-center py-2 rounded bg-surface-raised border border-surface-border text-xs font-mono text-titanium-200 hover:text-white hover:border-titanium-400 transition-all" data-i18n="cota_select_btn">Selecionar</a>
          </div>
        </div>

        <!-- COTA DIAMANTE (MASTER) -->
        <div class="p-6 rounded-xl bg-surface-raised border border-primary/60 flex flex-col justify-between group hover:-translate-y-0.5 transition-transform">
          <div>
            <span class="text-[10px] font-mono uppercase tracking-wider text-primary font-bold block mb-2" data-i18n="cota_5_tag">05 · Diamante Master</span>
            <div class="font-display font-bold text-xl text-white uppercase mb-1" data-i18n="cota_5_val">A partir R$ 16k</div>
            <h3 class="font-mono text-xs text-titanium-300 uppercase mb-3" data-i18n="cota_5_name">Naming Rights</h3>
            <p class="text-xs text-titanium-400 font-sans leading-relaxed mb-4" data-i18n="cota_5_desc">Parceria estratégica máxima com naming rights de projetos e recrutamento prioritário no CEFET.</p>
            <div class="space-y-2 pt-4 border-t border-surface-border text-xs text-titanium-300 font-sans">
              <div class="flex items-start gap-2">{SVG_CHECK} <span data-i18n="cota_5_b1">Benefícios Ouro</span></div>
              <div class="flex items-start gap-2">{SVG_CHECK} <span data-i18n="cota_5_b2">Naming rights de robô</span></div>
              <div class="flex items-start gap-2">{SVG_CHECK} <span data-i18n="cota_5_b3">Acesso a talentos</span></div>
            </div>
          </div>
          <div class="mt-6 pt-3">
            <a href="#contato-form" class="touch-target agency-btn block text-center py-2 rounded bg-primary text-white text-xs font-mono font-bold hover:bg-primary-hover transition-all" data-i18n="cota_select_btn">Selecionar</a>
          </div>
        </div>"""

if old_cotas_block in content:
    content = content.replace(old_cotas_block, new_cotas_block)
    print("Updated cotas block with data-i18n")

# Contact Info and Form
old_contact_block = """        <!-- DIRECT INFO (5 COLS) -->
        <div class="lg:col-span-5 rounded-xl bg-surface border border-surface-border p-8 flex flex-col justify-between">
          <div>
            <span class="text-xs font-mono text-titanium-400 uppercase tracking-widest block mb-2">Contato Corporativo</span>
            <h3 class="font-display font-bold text-2xl text-white uppercase mb-4">Fale com a Diretoria</h3>
            <p class="text-xs text-titanium-300 font-sans leading-relaxed mb-6">
              Agende uma visita técnica à equipe no CEFET-MG ou uma reunião com a diretoria para alinhar formatos de aporte financeiro ou permuta de materiais.
            </p>
            <div class="space-y-3 text-xs font-mono text-titanium-300">
              <div class="p-3.5 rounded bg-surface-raised border border-surface-border flex items-center gap-3">
                <span class="text-primary">{SVG_MAIL}</span>
                <a href="mailto:equipe@trincabotz.com.br" class="text-white hover:text-primary transition-colors">equipe@trincabotz.com.br</a>
              </div>
              <div class="p-3.5 rounded bg-surface-raised border border-surface-border flex items-center gap-3">
                <span class="text-primary">{SVG_PHONE}</span>
                <span class="text-white">+55 (31) 97264-2554 (WhatsApp Oficial)</span>
              </div>
              <div class="p-3.5 rounded bg-surface-raised border border-surface-border flex items-start gap-3">
                <span class="text-primary mt-0.5">{SVG_LOCATION}</span>
                <span class="text-titanium-300 leading-tight">Av. Amazonas, 7675 · Campus II, Nova Gameleira, Belo Horizonte - MG (NEAC / DEMAT)</span>
              </div>
            </div>
          </div>
          <div class="pt-6 mt-6 border-t border-surface-border flex items-center justify-between text-xs font-mono text-titanium-400">
            <span>CEFET-MG · Desde 2004</span>
            <span class="text-titanium-300">Diretoria Ativa 2025</span>
          </div>
        </div>

        <!-- FORMULÁRIO (7 COLS) -->
        <div class="lg:col-span-7 rounded-xl bg-surface border border-surface-border p-8">
          <h4 class="font-display font-bold text-xl text-white uppercase mb-2">Envie uma Proposta de Parceria</h4>
          <p class="text-xs text-titanium-400 font-sans mb-6">Preencha o formulário para receber nossa proposta completa e agendar uma reunião técnica.</p>
          
          <form onsubmit="handlePartnershipSubmit(event)" class="space-y-4">
            <div class="grid grid-cols-1 sm:grid-cols-2 gap-4">
              <input type="text" required placeholder="Nome da Empresa *" class="w-full h-11 px-3.5 rounded bg-surface-raised border border-surface-border text-xs text-white placeholder-titanium-500 focus:outline-none focus:border-primary">
              <input type="text" required placeholder="Representante ou Cargo *" class="w-full h-11 px-3.5 rounded bg-surface-raised border border-surface-border text-xs text-white placeholder-titanium-500 focus:outline-none focus:border-primary">
            </div>
            <div class="grid grid-cols-1 sm:grid-cols-2 gap-4">
              <input type="email" required placeholder="E-mail Corporativo *" class="w-full h-11 px-3.5 rounded bg-surface-raised border border-surface-border text-xs text-white placeholder-titanium-500 focus:outline-none focus:border-primary">
              <select class="w-full h-11 px-3.5 rounded bg-surface-raised border border-surface-border text-xs text-white focus:outline-none focus:border-primary">
                <option>Cota Diamante (A partir de R$ 16k)</option>
                <option>Cota Ouro (R$ 8k a 16k)</option>
                <option>Cota Prata (R$ 4k a 8k)</option>
                <option>Cota Bronze (R$ 1.5k a 4k)</option>
                <option>Cota Apoio (Até R$ 1.5k)</option>
                <option>Permuta: Aço Hardox, Titânio ou Alumínio</option>
                <option>Permuta: Usinagem CNC ou Corte a Jato</option>
                <option>Permuta: Eletrônica, PCBs e Baterias</option>
              </select>
            </div>
            <textarea rows="4" required placeholder="Descreva brevemente o formato de interesse da sua empresa..." class="w-full p-3.5 rounded bg-surface-raised border border-surface-border text-xs text-white placeholder-titanium-500 focus:outline-none focus:border-primary"></textarea>
            <button type="submit" class="w-full touch-target agency-btn py-3 rounded bg-primary hover:bg-primary-hover text-white font-mono font-bold text-xs uppercase tracking-wider transition-all">
              <span>Registrar Contato</span>
              <span class="ml-2">{SVG_ARROW_RIGHT}</span>
            </button>
          </form>
          <div id="partnership-success" class="hidden mt-4 p-4 rounded bg-surface-raised border border-emerald-500/40 text-emerald-400 text-xs font-mono text-center">
            Proposta enviada com sucesso. A diretoria da Trincabotz entrará em contato em breve.
          </div>
        </div>"""

new_contact_block = """        <!-- DIRECT INFO (5 COLS) -->
        <div class="lg:col-span-5 rounded-xl bg-surface border border-surface-border p-8 flex flex-col justify-between">
          <div>
            <span class="text-xs font-mono text-titanium-400 uppercase tracking-widest block mb-2" data-i18n="contact_corp_tag">Contato Corporativo</span>
            <h3 class="font-display font-bold text-2xl text-white uppercase mb-4" data-i18n="contact_corp_title">Fale com a Diretoria</h3>
            <p class="text-xs text-titanium-300 font-sans leading-relaxed mb-6" data-i18n="contact_corp_desc">
              Agende uma visita técnica à equipe no CEFET-MG ou uma reunião com a diretoria para alinhar formatos de aporte financeiro ou permuta de materiais.
            </p>
            <div class="space-y-3 text-xs font-mono text-titanium-300">
              <div class="p-3.5 rounded bg-surface-raised border border-surface-border flex items-center gap-3">
                <span class="text-primary">{SVG_MAIL}</span>
                <a href="mailto:equipe@trincabotz.com.br" class="text-white hover:text-primary transition-colors">equipe@trincabotz.com.br</a>
              </div>
              <div class="p-3.5 rounded bg-surface-raised border border-surface-border flex items-center gap-3">
                <span class="text-primary">{SVG_PHONE}</span>
                <span class="text-white">+55 (31) 97264-2554 (WhatsApp Oficial)</span>
              </div>
              <div class="p-3.5 rounded bg-surface-raised border border-surface-border flex items-start gap-3">
                <span class="text-primary mt-0.5">{SVG_LOCATION}</span>
                <span class="text-titanium-300 leading-tight">Av. Amazonas, 7675 · Campus II, Nova Gameleira, Belo Horizonte - MG (NEAC / DEMAT)</span>
              </div>
            </div>
          </div>
          <div class="pt-6 mt-6 border-t border-surface-border flex items-center justify-between text-xs font-mono text-titanium-400">
            <span>CEFET-MG · Desde 2004</span>
            <span class="text-titanium-300">Diretoria Ativa 2025</span>
          </div>
        </div>

        <!-- FORMULÁRIO (7 COLS) -->
        <div class="lg:col-span-7 rounded-xl bg-surface border border-surface-border p-8">
          <h4 class="font-display font-bold text-xl text-white uppercase mb-2" data-i18n="form_title">Envie uma Proposta de Parceria</h4>
          <p class="text-xs text-titanium-400 font-sans mb-6" data-i18n="form_sub">Preencha o formulário para receber nossa proposta completa e agendar uma reunião técnica.</p>
          
          <form onsubmit="handlePartnershipSubmit(event)" class="space-y-4">
            <div class="grid grid-cols-1 sm:grid-cols-2 gap-4">
              <input type="text" required placeholder="Nome da Empresa *" data-i18n-ph="form_ph_company" class="w-full h-11 px-3.5 rounded bg-surface-raised border border-surface-border text-xs text-white placeholder-titanium-500 focus:outline-none focus:border-primary">
              <input type="text" required placeholder="Representante ou Cargo *" data-i18n-ph="form_ph_rep" class="w-full h-11 px-3.5 rounded bg-surface-raised border border-surface-border text-xs text-white placeholder-titanium-500 focus:outline-none focus:border-primary">
            </div>
            <div class="grid grid-cols-1 sm:grid-cols-2 gap-4">
              <input type="email" required placeholder="E-mail Corporativo *" data-i18n-ph="form_ph_email" class="w-full h-11 px-3.5 rounded bg-surface-raised border border-surface-border text-xs text-white placeholder-titanium-500 focus:outline-none focus:border-primary">
              <select id="form-tier-select" class="w-full h-11 px-3.5 rounded bg-surface-raised border border-surface-border text-xs text-white focus:outline-none focus:border-primary">
                <option value="dia" data-i18n="opt_cota_dia">Cota Diamante (A partir de R$ 16k)</option>
                <option value="ouro" data-i18n="opt_cota_gold">Cota Ouro (R$ 8k a 16k)</option>
                <option value="prata" data-i18n="opt_cota_silver">Cota Prata (R$ 4k a 8k)</option>
                <option value="bronze" data-i18n="opt_cota_bronze">Cota Bronze (R$ 1.5k a 4k)</option>
                <option value="apoio" data-i18n="opt_cota_supp">Cota Apoio (Até R$ 1.5k)</option>
                <option value="aco" data-i18n="opt_cota_mat">Permuta: Aço Hardox, Titânio ou Alumínio</option>
                <option value="cnc" data-i18n="opt_cota_cnc">Permuta: Usinagem CNC ou Corte a Jato</option>
                <option value="elec" data-i18n="opt_cota_elec">Permuta: Eletrônica, PCBs e Baterias</option>
              </select>
            </div>
            <textarea rows="4" required placeholder="Descreva brevemente o formato de interesse da sua empresa..." data-i18n-ph="form_ph_msg" class="w-full p-3.5 rounded bg-surface-raised border border-surface-border text-xs text-white placeholder-titanium-500 focus:outline-none focus:border-primary"></textarea>
            <button type="submit" class="w-full touch-target agency-btn py-3 rounded bg-primary hover:bg-primary-hover text-white font-mono font-bold text-xs uppercase tracking-wider transition-all">
              <span data-i18n="form_submit_btn">Registrar Contato</span>
              <span class="ml-2">{SVG_ARROW_RIGHT}</span>
            </button>
          </form>
          <div id="partnership-success" class="hidden mt-4 p-4 rounded bg-surface-raised border border-emerald-500/40 text-emerald-400 text-xs font-mono text-center" data-i18n="form_success_msg">
            Proposta enviada com sucesso. A diretoria da Trincabotz entrará em contato em breve.
          </div>
        </div>"""

if old_contact_block in content:
    content = content.replace(old_contact_block, new_contact_block)
    print("Updated contact info and form with data-i18n")

# 8. Section 06 - Equipe & PS
old_equipe_block = """      <div class="mb-12 border-b border-surface-border pb-8 max-w-3xl">
        <span class="text-xs font-mono font-bold tracking-[0.25em] text-primary uppercase block mb-2">05 · NÚCLEOS TÉCNICOS</span>
        <h2 class="font-display font-black text-3xl sm:text-5xl text-white uppercase tracking-tight mb-4">
          ESTRUTURA OPERACIONAL<br>
          <span class="text-titanium-300">& PROCESSO SELETIVO</span>
        </h2>
        <p class="text-sm text-titanium-400 font-sans leading-relaxed">
          Estrutura dividida em três frentes principais de formação técnica e capacitação semestral para novos alunos do CEFET-MG.
        </p>
      </div>

      <!-- 3 NÚCLEOS (HIERÁRQUICOS) -->
      <div class="grid grid-cols-1 md:grid-cols-3 gap-6 mb-16">
        <div class="p-8 rounded-xl bg-surface border border-surface-border">
          <span class="text-[10px] font-mono uppercase tracking-widest text-titanium-400 block mb-2">Núcleo 01</span>
          <h3 class="font-display font-bold text-2xl text-white uppercase mb-1">Mecânica</h3>
          <p class="text-xs font-mono text-primary font-medium uppercase mb-4">CAD, FEA, Usinagem & Resistência</p>
          <p class="text-xs text-titanium-400 font-sans leading-relaxed">
            Modelagem 3D em SolidWorks, análise por elementos finitos, dimensionamento de eixos e mancais, cortes CNC a jato d'água e soldagem TIG em aços balísticos.
          </p>
        </div>
        <div class="p-8 rounded-xl bg-surface border border-surface-border">
          <span class="text-[10px] font-mono uppercase tracking-widest text-titanium-400 block mb-2">Núcleo 02</span>
          <h3 class="font-display font-bold text-2xl text-white uppercase mb-1">Eletrônica</h3>
          <p class="text-xs font-mono text-primary font-medium uppercase mb-4">PCBs, Firmware & Potência</p>
          <p class="text-xs text-titanium-400 font-sans leading-relaxed">
            Projeto de placas de circuito impresso multicamadas, firmware em C/C++ para STM32, dimensionamento de pontes H de alta corrente e segurança em baterias LiPo.
          </p>
        </div>
        <div class="p-8 rounded-xl bg-surface border border-surface-border">
          <span class="text-[10px] font-mono uppercase tracking-widest text-titanium-400 block mb-2">Núcleo 03</span>
          <h3 class="font-display font-bold text-2xl text-white uppercase mb-1">Gestão & Mídia</h3>
          <p class="text-xs font-mono text-primary font-medium uppercase mb-4">Parcerias & Operações</p>
          <p class="text-xs text-titanium-400 font-sans leading-relaxed">
            Captação de patrocínios industriais, prestação de contas, produção audiovisual dos combates, gestão de logística e cronograma de torneios.
          </p>
        </div>
      </div>

      <!-- PORTAL DO PROCESSO SELETIVO (4 ETAPAS REAIS) -->
      <div class="rounded-2xl bg-surface border border-surface-border p-8 sm:p-12 relative overflow-hidden">
        <div class="max-w-3xl">
          <span class="text-xs font-mono uppercase tracking-widest text-primary font-bold block mb-2">
            Processo Seletivo Semestral · CEFET-MG
          </span>
          <h3 class="font-display font-black text-3xl sm:text-4xl text-white uppercase tracking-tight mb-4">
            Ingresse na Equipe de Competição
          </h3>
          <p class="text-sm text-titanium-300 font-sans leading-relaxed mb-8">
            Processo voltado a discentes dos cursos técnicos e de graduação do CEFET-MG. O programa capacita o trainee nos fundamentos da engenharia mecânica, eletrônica e de projetos antes da atuação nas arenas.
          </p>

          <!-- 4 ETAPAS -->
          <div class="grid grid-cols-2 sm:grid-cols-4 gap-4 mb-8 text-xs font-mono">
            <div class="p-3.5 rounded bg-surface-raised border border-surface-border">
              <span class="text-titanium-500 block mb-1">Etapa 01</span>
              <span class="text-white font-medium">Inscrições</span>
            </div>
            <div class="p-3.5 rounded bg-surface-raised border border-surface-border">
              <span class="text-titanium-500 block mb-1">Etapa 02</span>
              <span class="text-white font-medium">Dinâmica em Grupo</span>
            </div>
            <div class="p-3.5 rounded bg-surface-raised border border-surface-border">
              <span class="text-titanium-500 block mb-1">Etapa 03</span>
              <span class="text-white font-medium">Desafio Técnico</span>
            </div>
            <div class="p-3.5 rounded bg-surface-raised border border-surface-border">
              <span class="text-titanium-500 block mb-1">Etapa 04</span>
              <span class="text-white font-medium">Entrevistas</span>
            </div>
          </div>

          <div class="flex flex-wrap items-center gap-4">
            <a href="https://ps.trincabotz.com.br/" target="_blank" rel="noopener noreferrer" class="touch-target agency-btn px-8 py-3.5 rounded bg-primary hover:bg-primary-hover text-white font-mono font-bold text-xs uppercase tracking-wider transition-all">
              <span>Portal Oficial do Trainee</span>
              <span class="ml-2">{SVG_ARROW_UP_RIGHT}</span>
            </a>
            <a href="https://www.instagram.com/trincabotz/" target="_blank" rel="noopener noreferrer" class="touch-target px-6 py-3.5 rounded bg-surface-raised border border-surface-border hover:border-titanium-400 font-mono text-xs text-titanium-300 hover:text-white transition-all">
              <span>Acompanhar Editais no Instagram</span>
              <span class="ml-1.5">{SVG_ARROW_UP_RIGHT}</span>
            </a>
          </div>
        </div>
      </div>"""

new_equipe_block = """      <div class="mb-12 border-b border-surface-border pb-8 max-w-3xl">
        <span class="text-xs font-mono font-bold tracking-[0.25em] text-primary uppercase block mb-2" data-i18n="team_eyebrow">05 · NÚCLEOS TÉCNICOS</span>
        <h2 class="font-display font-black text-3xl sm:text-5xl text-white uppercase tracking-tight mb-4">
          <span data-i18n="team_title_1">ESTRUTURA OPERACIONAL</span><br>
          <span class="text-titanium-300" data-i18n="team_title_2">& PROCESSO SELETIVO</span>
        </h2>
        <p class="text-sm text-titanium-400 font-sans leading-relaxed" data-i18n="team_desc">
          Estrutura dividida em três frentes principais de formação técnica e capacitação semestral para novos alunos do CEFET-MG.
        </p>
      </div>

      <!-- 3 NÚCLEOS (HIERÁRQUICOS) -->
      <div class="grid grid-cols-1 md:grid-cols-3 gap-6 mb-16">
        <div class="p-8 rounded-xl bg-surface border border-surface-border">
          <span class="text-[10px] font-mono uppercase tracking-widest text-titanium-400 block mb-2" data-i18n="div_1_tag">Núcleo 01</span>
          <h3 class="font-display font-bold text-2xl text-white uppercase mb-1" data-i18n="div_1_title">Mecânica</h3>
          <p class="text-xs font-mono text-primary font-medium uppercase mb-4" data-i18n="div_1_sub">CAD, FEA, Usinagem & Resistência</p>
          <p class="text-xs text-titanium-400 font-sans leading-relaxed" data-i18n="div_1_desc">
            Modelagem 3D em SolidWorks, análise por elementos finitos, dimensionamento de eixos e mancais, cortes CNC a jato d'água e soldagem TIG em aços balísticos.
          </p>
        </div>
        <div class="p-8 rounded-xl bg-surface border border-surface-border">
          <span class="text-[10px] font-mono uppercase tracking-widest text-titanium-400 block mb-2" data-i18n="div_2_tag">Núcleo 02</span>
          <h3 class="font-display font-bold text-2xl text-white uppercase mb-1" data-i18n="div_2_title">Eletrônica</h3>
          <p class="text-xs font-mono text-primary font-medium uppercase mb-4" data-i18n="div_2_sub">PCBs, Firmware & Potência</p>
          <p class="text-xs text-titanium-400 font-sans leading-relaxed" data-i18n="div_2_desc">
            Projeto de placas de circuito impresso multicamadas, firmware em C/C++ para STM32, dimensionamento de pontes H de alta corrente e segurança em baterias LiPo.
          </p>
        </div>
        <div class="p-8 rounded-xl bg-surface border border-surface-border">
          <span class="text-[10px] font-mono uppercase tracking-widest text-titanium-400 block mb-2" data-i18n="div_3_tag">Núcleo 03</span>
          <h3 class="font-display font-bold text-2xl text-white uppercase mb-1" data-i18n="div_3_title">Gestão & Mídia</h3>
          <p class="text-xs font-mono text-primary font-medium uppercase mb-4" data-i18n="div_3_sub">Parcerias & Operações</p>
          <p class="text-xs text-titanium-400 font-sans leading-relaxed" data-i18n="div_3_desc">
            Captação de patrocínios industriais, prestação de contas, produção audiovisual dos combates, gestão de logística e cronograma de torneios.
          </p>
        </div>
      </div>

      <!-- PORTAL DO PROCESSO SELETIVO (4 ETAPAS REAIS) -->
      <div class="rounded-2xl bg-surface border border-surface-border p-8 sm:p-12 relative overflow-hidden">
        <div class="max-w-3xl">
          <span class="text-xs font-mono uppercase tracking-widest text-primary font-bold block mb-2" data-i18n="ps_eyebrow">
            Processo Seletivo Semestral · CEFET-MG
          </span>
          <h3 class="font-display font-black text-3xl sm:text-4xl text-white uppercase tracking-tight mb-4" data-i18n="ps_title">
            Ingresse na Equipe de Competição
          </h3>
          <p class="text-sm text-titanium-300 font-sans leading-relaxed mb-8" data-i18n="ps_desc">
            Processo voltado a discentes dos cursos técnicos e de graduação do CEFET-MG. O programa capacita o trainee nos fundamentos da engenharia mecânica, eletrônica e de projetos antes da atuação nas arenas.
          </p>

          <!-- 4 ETAPAS -->
          <div class="grid grid-cols-2 sm:grid-cols-4 gap-4 mb-8 text-xs font-mono">
            <div class="p-3.5 rounded bg-surface-raised border border-surface-border">
              <span class="text-titanium-500 block mb-1" data-i18n="ps_s1_label">Etapa 01</span>
              <span class="text-white font-medium" data-i18n="ps_s1_name">Inscrições</span>
            </div>
            <div class="p-3.5 rounded bg-surface-raised border border-surface-border">
              <span class="text-titanium-500 block mb-1" data-i18n="ps_s2_label">Etapa 02</span>
              <span class="text-white font-medium" data-i18n="ps_s2_name">Dinâmica em Grupo</span>
            </div>
            <div class="p-3.5 rounded bg-surface-raised border border-surface-border">
              <span class="text-titanium-500 block mb-1" data-i18n="ps_s3_label">Etapa 03</span>
              <span class="text-white font-medium" data-i18n="ps_s3_name">Desafio Técnico</span>
            </div>
            <div class="p-3.5 rounded bg-surface-raised border border-surface-border">
              <span class="text-titanium-500 block mb-1" data-i18n="ps_s4_label">Etapa 04</span>
              <span class="text-white font-medium" data-i18n="ps_s4_name">Entrevistas</span>
            </div>
          </div>

          <div class="flex flex-wrap items-center gap-4">
            <a href="https://ps.trincabotz.com.br/" target="_blank" rel="noopener noreferrer" class="touch-target agency-btn px-8 py-3.5 rounded bg-primary hover:bg-primary-hover text-white font-mono font-bold text-xs uppercase tracking-wider transition-all">
              <span data-i18n="ps_btn_portal">Portal Oficial do Trainee</span>
              <span class="ml-2">{SVG_ARROW_UP_RIGHT}</span>
            </a>
            <a href="https://www.instagram.com/trincabotz/" target="_blank" rel="noopener noreferrer" class="touch-target px-6 py-3.5 rounded bg-surface-raised border border-surface-border hover:border-titanium-400 font-mono text-xs text-titanium-300 hover:text-white transition-all">
              <span data-i18n="ps_btn_insta">Acompanhar Editais no Instagram</span>
              <span class="ml-1.5">{SVG_ARROW_UP_RIGHT}</span>
            </a>
          </div>
        </div>
      </div>"""

if old_equipe_block in content:
    content = content.replace(old_equipe_block, new_equipe_block)
    print("Updated equipe block with data-i18n")

# 9. Footer & Mobile Dock
old_footer_block = """        <div class="lg:col-span-5 space-y-4">
          <img src="assets/logos/logo_inline.png" alt="Trincabotz CEFET-MG" class="h-8 w-auto">
          <p class="text-xs text-titanium-400 font-sans max-w-sm leading-relaxed">
            Equipe de Robótica de Competição do Centro Federal de Educação Tecnológica de Minas Gerais (CEFET-MG). Vinculada ao NEAC e ao DEMAT. Fundada em 2004.
          </p>
        </div>

        <div class="lg:col-span-3 space-y-3">
          <h4 class="text-xs font-mono uppercase tracking-widest text-titanium-400">Navegação</h4>
          <ul class="space-y-2 text-xs font-mono">
            <li><a href="#hero" class="text-titanium-300 hover:text-white transition-colors">Início</a></li>
            <li><a href="#sobre" class="text-titanium-300 hover:text-white transition-colors">Sobre Nós</a></li>
            <li><a href="#projetos" class="text-titanium-300 hover:text-white transition-colors">Catálogo de Projetos</a></li>
            <li><a href="#acoes" class="text-titanium-300 hover:text-white transition-colors">Ações & Eventos</a></li>
            <li><a href="#parcerias" class="text-titanium-300 hover:text-white transition-colors">Parcerias</a></li>
            <li><a href="#equipe" class="text-titanium-300 hover:text-white transition-colors">Equipe & PS</a></li>
          </ul>
        </div>

        <div class="lg:col-span-4 space-y-3">
          <h4 class="text-xs font-mono uppercase tracking-widest text-titanium-400">Contato & Localização</h4>
          <div class="space-y-2 text-xs font-mono text-titanium-300">
            <p class="flex items-center gap-2">{SVG_LOCATION} <span>Av. Amazonas, 7675 · Campus II, Nova Gameleira, BH - MG</span></p>
            <p class="flex items-center gap-2">{SVG_MAIL} <a href="mailto:equipe@trincabotz.com.br" class="hover:text-white transition-colors">equipe@trincabotz.com.br</a></p>
            <p class="flex items-center gap-2">{SVG_PHONE} <a href="https://wa.me/5531972642554" target="_blank" class="hover:text-white transition-colors">+55 (31) 97264-2554</a></p>
          </div>
          <div class="pt-3 flex flex-wrap items-center gap-2">
            <a href="assets/docs/proposta_parceria_trincabotz_2025.pdf" download class="touch-target px-3 py-1.5 rounded bg-surface-raised border border-surface-border text-xs font-mono hover:text-white transition-colors">
              <span>Proposta 2025 (PDF)</span>
              <span class="ml-1.5">{SVG_DOWNLOAD}</span>
            </a>
            <a href="assets/docs/midia_kit_trincabotz.pdf" download class="touch-target px-3 py-1.5 rounded bg-surface-raised border border-surface-border text-xs font-mono hover:text-white transition-colors">
              <span>Mídia Kit (PDF)</span>
              <span class="ml-1.5">{SVG_DOWNLOAD}</span>
            </a>
            <a href="https://www.instagram.com/trincabotz/" target="_blank" class="touch-target px-3 py-1.5 rounded bg-surface-raised border border-surface-border text-xs font-mono hover:text-white transition-colors">
              <span>Instagram</span>
              <span class="ml-1.5">{SVG_ARROW_UP_RIGHT}</span>
            </a>
          </div>
        </div>

      </div>

      <div class="pt-8 flex flex-col sm:flex-row items-center justify-between gap-4 text-xs font-mono text-titanium-500">
        <p>© 2026 Equipe Trincabotz CEFET-MG. Todos os direitos reservados.</p>
        <button onclick="window.scrollTo({top:0, behavior:'smooth'})" class="text-titanium-400 hover:text-white transition-colors">
          Voltar ao Topo
        </button>
      </div>"""

new_footer_block = """        <div class="lg:col-span-5 space-y-4">
          <img src="assets/logos/logo_inline.png" alt="Trincabotz CEFET-MG" class="h-8 w-auto">
          <p class="text-xs text-titanium-400 font-sans max-w-sm leading-relaxed" data-i18n="footer_desc">
            Equipe de Robótica de Competição do Centro Federal de Educação Tecnológica de Minas Gerais (CEFET-MG). Vinculada ao NEAC e ao DEMAT. Fundada em 2004.
          </p>
        </div>

        <div class="lg:col-span-3 space-y-3">
          <h4 class="text-xs font-mono uppercase tracking-widest text-titanium-400" data-i18n="footer_nav_title">Navegação</h4>
          <ul class="space-y-2 text-xs font-mono">
            <li><a href="#hero" class="text-titanium-300 hover:text-white transition-colors" data-i18n="nav_home">Início</a></li>
            <li><a href="#sobre" class="text-titanium-300 hover:text-white transition-colors" data-i18n="nav_about">Sobre Nós</a></li>
            <li><a href="#projetos" class="text-titanium-300 hover:text-white transition-colors" data-i18n="nav_projects">Catálogo de Projetos</a></li>
            <li><a href="#acoes" class="text-titanium-300 hover:text-white transition-colors" data-i18n="nav_actions">Ações & Eventos</a></li>
            <li><a href="#parcerias" class="text-titanium-300 hover:text-white transition-colors" data-i18n="nav_partnerships">Parcerias</a></li>
            <li><a href="#equipe" class="text-titanium-300 hover:text-white transition-colors" data-i18n="nav_team">Equipe & PS</a></li>
          </ul>
        </div>

        <div class="lg:col-span-4 space-y-3">
          <h4 class="text-xs font-mono uppercase tracking-widest text-titanium-400" data-i18n="footer_contact_title">Contato & Localização</h4>
          <div class="space-y-2 text-xs font-mono text-titanium-300">
            <p class="flex items-center gap-2">{SVG_LOCATION} <span>Av. Amazonas, 7675 · Campus II, Nova Gameleira, BH - MG</span></p>
            <p class="flex items-center gap-2">{SVG_MAIL} <a href="mailto:equipe@trincabotz.com.br" class="hover:text-white transition-colors">equipe@trincabotz.com.br</a></p>
            <p class="flex items-center gap-2">{SVG_PHONE} <a href="https://wa.me/5531972642554" target="_blank" class="hover:text-white transition-colors">+55 (31) 97264-2554</a></p>
          </div>
          <div class="pt-3 flex flex-wrap items-center gap-2">
            <a href="assets/docs/proposta_parceria_trincabotz_2025.pdf" download class="touch-target px-3 py-1.5 rounded bg-surface-raised border border-surface-border text-xs font-mono hover:text-white transition-colors">
              <span data-i18n="part_btn_prop">Proposta 2025 (PDF)</span>
              <span class="ml-1.5">{SVG_DOWNLOAD}</span>
            </a>
            <a href="assets/docs/midia_kit_trincabotz.pdf" download class="touch-target px-3 py-1.5 rounded bg-surface-raised border border-surface-border text-xs font-mono hover:text-white transition-colors">
              <span data-i18n="part_btn_media">Mídia Kit (PDF)</span>
              <span class="ml-1.5">{SVG_DOWNLOAD}</span>
            </a>
            <a href="https://www.instagram.com/trincabotz/" target="_blank" class="touch-target px-3 py-1.5 rounded bg-surface-raised border border-surface-border text-xs font-mono hover:text-white transition-colors">
              <span>Instagram</span>
              <span class="ml-1.5">{SVG_ARROW_UP_RIGHT}</span>
            </a>
          </div>
        </div>

      </div>

      <div class="pt-8 flex flex-col sm:flex-row items-center justify-between gap-4 text-xs font-mono text-titanium-500">
        <p data-i18n="footer_rights">© 2026 Equipe Trincabotz CEFET-MG. Todos os direitos reservados.</p>
        <button onclick="window.scrollTo({top:0, behavior:'smooth'})" class="text-titanium-400 hover:text-white transition-colors" data-i18n="footer_back_top">
          Voltar ao Topo
        </button>
      </div>"""

if old_footer_block in content:
    content = content.replace(old_footer_block, new_footer_block)
    print("Updated footer block with data-i18n")

old_mobile_dock = """  <!-- MOBILE FLOATING THUMB DOCK (ZONA DE POLEGAR ERGONÔMICA · PADRÃO WCAG 44x44px) -->
  <nav id="mobile-dock" class="md:hidden fixed bottom-3 inset-x-3 z-40 flex items-center justify-around px-2 py-1.5 rounded-2xl bg-[#0D0E12]/90 backdrop-blur-xl border border-white/10 shadow-[0_12px_32px_rgba(0,0,0,0.85)] pb-[calc(0.4rem+env(safe-area-inset-bottom,0px))]">
    <a href="#hero" class="mobile-dock-item flex flex-col items-center justify-center w-14 h-11 text-titanium-400 hover:text-white transition-all active:scale-95" data-section="hero">
      <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="m3 9 9-7 9 7v11a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2z"/><polyline points="9 22 9 12 15 12 15 22"/></svg>
      <span class="text-[9px] font-mono uppercase tracking-wider mt-0.5">Início</span>
    </a>
    <a href="#sobre" class="mobile-dock-item flex flex-col items-center justify-center w-14 h-11 text-titanium-400 hover:text-white transition-all active:scale-95" data-section="sobre">
      <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><circle cx="12" cy="12" r="10"/><path d="M12 16v-4"/><path d="M12 8h.01"/></svg>
      <span class="text-[9px] font-mono uppercase tracking-wider mt-0.5">Sobre</span>
    </a>
    <a href="#projetos" class="mobile-dock-item flex flex-col items-center justify-center w-14 h-11 text-titanium-400 hover:text-white transition-all active:scale-95" data-section="projetos">
      <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><rect width="16" height="16" x="4" y="4" rx="2"/><rect width="6" height="6" x="9" y="9"/><path d="M15 2v2"/><path d="M15 20v2"/><path d="M2 15h2"/><path d="M2 9h2"/><path d="M20 15h2"/><path d="M20 9h2"/><path d="M9 2v2"/><path d="M9 20v2"/></svg>
      <span class="text-[9px] font-mono uppercase tracking-wider mt-0.5">Robôs</span>
    </a>
    <a href="#acoes" class="mobile-dock-item flex flex-col items-center justify-center w-14 h-11 text-titanium-400 hover:text-white transition-all active:scale-95" data-section="acoes">
      <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M6 9H4.5a2.5 2.5 0 0 1 0-5H6"/><path d="M18 9h1.5a2.5 2.5 0 0 0 0-5H18"/><path d="M4 22h16"/><path d="M10 14.66V17c0 .55-.47.98-.97 1.21C7.85 18.75 7 20.24 7 22"/><path d="M14 14.66V17c0 .55.47.98.97 1.21C16.15 18.75 17 20.24 17 22"/><path d="M18 2H6v7a6 6 0 0 0 12 0V2Z"/></svg>
      <span class="text-[9px] font-mono uppercase tracking-wider mt-0.5">Ações</span>
    </a>
    <a href="#parcerias" class="mobile-dock-item flex flex-col items-center justify-center w-14 h-11 text-titanium-400 hover:text-white transition-all active:scale-95" data-section="parcerias">
      <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="m11 17 2 2a1 1 0 0 0 1.4 0l6.6-6.6a2 2 0 0 0 0-2.8l-4.6-4.6a2 2 0 0 0-2.8 0L7 11.6"/><path d="m3.5 15.5 4 4"/><path d="m2 17 3 3"/><path d="m14 2 2 2"/></svg>
      <span class="text-[9px] font-mono uppercase tracking-wider mt-0.5">Apoio</span>
    </a>
  </nav>"""

new_mobile_dock = """  <!-- MOBILE FLOATING THUMB DOCK (ZONA DE POLEGAR ERGONÔMICA · PADRÃO WCAG 44x44px) -->
  <nav id="mobile-dock" class="md:hidden fixed bottom-3 inset-x-3 z-40 flex items-center justify-around px-2 py-1.5 rounded-2xl bg-[#0D0E12]/90 backdrop-blur-xl border border-white/10 shadow-[0_12px_32px_rgba(0,0,0,0.85)] pb-[calc(0.4rem+env(safe-area-inset-bottom,0px))]">
    <a href="#hero" class="mobile-dock-item flex flex-col items-center justify-center w-14 h-11 text-titanium-400 hover:text-white transition-all active:scale-95" data-section="hero">
      <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="m3 9 9-7 9 7v11a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2z"/><polyline points="9 22 9 12 15 12 15 22"/></svg>
      <span class="text-[9px] font-mono uppercase tracking-wider mt-0.5" data-i18n="dock_home">Início</span>
    </a>
    <a href="#sobre" class="mobile-dock-item flex flex-col items-center justify-center w-14 h-11 text-titanium-400 hover:text-white transition-all active:scale-95" data-section="sobre">
      <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><circle cx="12" cy="12" r="10"/><path d="M12 16v-4"/><path d="M12 8h.01"/></svg>
      <span class="text-[9px] font-mono uppercase tracking-wider mt-0.5" data-i18n="dock_about">Sobre</span>
    </a>
    <a href="#projetos" class="mobile-dock-item flex flex-col items-center justify-center w-14 h-11 text-titanium-400 hover:text-white transition-all active:scale-95" data-section="projetos">
      <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><rect width="16" height="16" x="4" y="4" rx="2"/><rect width="6" height="6" x="9" y="9"/><path d="M15 2v2"/><path d="M15 20v2"/><path d="M2 15h2"/><path d="M2 9h2"/><path d="M20 15h2"/><path d="M20 9h2"/><path d="M9 2v2"/><path d="M9 20v2"/></svg>
      <span class="text-[9px] font-mono uppercase tracking-wider mt-0.5" data-i18n="dock_robots">Robôs</span>
    </a>
    <a href="#acoes" class="mobile-dock-item flex flex-col items-center justify-center w-14 h-11 text-titanium-400 hover:text-white transition-all active:scale-95" data-section="acoes">
      <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M6 9H4.5a2.5 2.5 0 0 1 0-5H6"/><path d="M18 9h1.5a2.5 2.5 0 0 0 0-5H18"/><path d="M4 22h16"/><path d="M10 14.66V17c0 .55-.47.98-.97 1.21C7.85 18.75 7 20.24 7 22"/><path d="M14 14.66V17c0 .55.47.98.97 1.21C16.15 18.75 17 20.24 17 22"/><path d="M18 2H6v7a6 6 0 0 0 12 0V2Z"/></svg>
      <span class="text-[9px] font-mono uppercase tracking-wider mt-0.5" data-i18n="dock_actions">Ações</span>
    </a>
    <a href="#parcerias" class="mobile-dock-item flex flex-col items-center justify-center w-14 h-11 text-titanium-400 hover:text-white transition-all active:scale-95" data-section="parcerias">
      <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="m11 17 2 2a1 1 0 0 0 1.4 0l6.6-6.6a2 2 0 0 0 0-2.8l-4.6-4.6a2 2 0 0 0-2.8 0L7 11.6"/><path d="m3.5 15.5 4 4"/><path d="m2 17 3 3"/><path d="m14 2 2 2"/></svg>
      <span class="text-[9px] font-mono uppercase tracking-wider mt-0.5" data-i18n="dock_support">Apoio</span>
    </a>
  </nav>"""

if old_mobile_dock in content:
    content = content.replace(old_mobile_dock, new_mobile_dock)
    print("Updated mobile dock with data-i18n")

# 10. Update openRobotModal function in JS to use MODAL_I18N
old_modal_render = """        <div class="grid grid-cols-1 sm:grid-cols-2 gap-3 pt-4 border-t border-surface-border mb-6 font-mono text-xs">
          <div class="p-3.5 rounded-lg bg-surface-raised border border-surface-border">
            <span class="text-[10px] text-titanium-500 uppercase block mb-1">Arma / Princípio</span>
            <span class="text-white font-medium">${r.weapon}</span>
          </div>
          <div class="p-3.5 rounded-lg bg-surface-raised border border-surface-border">
            <span class="text-[10px] text-titanium-500 uppercase block mb-1">Blindagem / Material</span>
            <span class="text-white font-medium">${r.armor}</span>
          </div>
          <div class="p-3.5 rounded-lg bg-surface-raised border border-surface-border">
            <span class="text-[10px] text-titanium-500 uppercase block mb-1">Chassi / Estrutura</span>
            <span class="text-titanium-200 font-medium">${r.chassis}</span>
          </div>
          <div class="p-3.5 rounded-lg bg-surface-raised border border-surface-border">
            <span class="text-[10px] text-titanium-500 uppercase block mb-1">Capacidade / Velocidade</span>
            <span class="text-white font-medium">${r.speed}</span>
          </div>
        </div>
        
        <div>
          <h4 class="text-xs font-mono uppercase tracking-widest text-titanium-400 mb-3">Especificações & Manufatura</h4>
          <div class="grid grid-cols-1 sm:grid-cols-2 gap-2 text-xs font-mono text-titanium-300">
            ${r.features.map(f => `<div class="p-2.5 rounded bg-surface-raised border border-surface-border flex items-center gap-2"><span class="w-1.5 h-1.5 rounded-full bg-primary shrink-0"></span><span>${f}</span></div>`).join('')}
          </div>
        </div>"""

new_modal_render = """        <div class="grid grid-cols-1 sm:grid-cols-2 gap-3 pt-4 border-t border-surface-border mb-6 font-mono text-xs">
          <div class="p-3.5 rounded-lg bg-surface-raised border border-surface-border">
            <span class="text-[10px] text-titanium-500 uppercase block mb-1">${MODAL_I18N[currentAppLang].weapon}</span>
            <span class="text-white font-medium">${r.weapon}</span>
          </div>
          <div class="p-3.5 rounded-lg bg-surface-raised border border-surface-border">
            <span class="text-[10px] text-titanium-500 uppercase block mb-1">${MODAL_I18N[currentAppLang].armor}</span>
            <span class="text-white font-medium">${r.armor}</span>
          </div>
          <div class="p-3.5 rounded-lg bg-surface-raised border border-surface-border">
            <span class="text-[10px] text-titanium-500 uppercase block mb-1">${MODAL_I18N[currentAppLang].chassis}</span>
            <span class="text-titanium-200 font-medium">${r.chassis}</span>
          </div>
          <div class="p-3.5 rounded-lg bg-surface-raised border border-surface-border">
            <span class="text-[10px] text-titanium-500 uppercase block mb-1">${MODAL_I18N[currentAppLang].speed}</span>
            <span class="text-white font-medium">${r.speed}</span>
          </div>
        </div>
        
        <div>
          <h4 class="text-xs font-mono uppercase tracking-widest text-titanium-400 mb-3">${MODAL_I18N[currentAppLang].specs}</h4>
          <div class="grid grid-cols-1 sm:grid-cols-2 gap-2 text-xs font-mono text-titanium-300">
            ${r.features.map(f => `<div class="p-2.5 rounded bg-surface-raised border border-surface-border flex items-center gap-2"><span class="w-1.5 h-1.5 rounded-full bg-primary shrink-0"></span><span>${f}</span></div>`).join('')}
          </div>
        </div>"""

if old_modal_render in content:
    content = content.replace(old_modal_render, new_modal_render)
    print("Updated openRobotModal with dynamic translated labels")
else:
    print("WARNING: old_modal_render not found")

# 11. Add Translation dictionaries and switcher logic right after initThemeEngine()
theme_engine_end = """    (function initThemeEngine() {
      let saved = 'dark';
      try {
        saved = localStorage.getItem('tb_theme') || 'dark';
      } catch(e) {}
      applyAppTheme(saved, false);
    })();"""

i18n_code_block = """    (function initThemeEngine() {
      let saved = 'dark';
      try {
        saved = localStorage.getItem('tb_theme') || 'dark';
      } catch(e) {}
      applyAppTheme(saved, false);
    })();

    // ==========================================
    // TRILINGUAL TRANSLATION ENGINE (PT, EN, ES)
    // Instantaneous client-side SPA translation with ZERO EMOJIS
    // ==========================================
    const APP_LANGUAGES = ['pt', 'en', 'es'];
    const LANG_CODES = { pt: 'PT', en: 'EN', es: 'ES' };
    const LANG_HTML = { pt: 'pt-BR', en: 'en', es: 'es' };
    const LANG_TITLES = {
      pt: 'Idioma: Português (Clique para alternar)',
      en: 'Language: English (Click to toggle)',
      es: 'Idioma: Español (Haga clic para cambiar)'
    };

    let currentAppLang = 'pt';

    const MODAL_I18N = {
      pt: {
        weapon: 'Arma / Princípio',
        armor: 'Blindagem / Material',
        chassis: 'Chassi / Estrutura',
        speed: 'Capacidade / Velocidade',
        specs: 'Especificações & Manufatura'
      },
      en: {
        weapon: 'Weapon / Principle',
        armor: 'Armor / Material',
        chassis: 'Chassis / Structure',
        speed: 'Capacity / Top Speed',
        specs: 'Specifications & Manufacturing'
      },
      es: {
        weapon: 'Arma / Principio',
        armor: 'Blindaje / Material',
        chassis: 'Chasis / Estructura',
        speed: 'Capacidad / Velocidad',
        specs: 'Especificaciones & Manufactura'
      }
    };

    const I18N = {
      pt: {
        nav_home: 'Início',
        nav_about: 'Sobre',
        nav_projects: 'Projetos',
        nav_actions: 'Ações & Eventos',
        nav_partnerships: 'Parcerias',
        nav_team: 'Equipe & PS',
        nav_partner_cta: 'Seja Parceiro',
        hero_badge: 'CEFET-MG · NÚCLEO DE ENGENHARIA APLICADA A COMPETIÇÕES · DESDE 2004',
        hero_eyebrow: 'ROBÓTICA DE ALTA PERFORMANCE',
        hero_title_1: 'ENGENHARIA',
        hero_title_2: 'DE COMBATE & AUTONOMIA',
        hero_desc: 'Equipe de robótica de competição do CEFET-MG. Projetamos e construímos robôs de combate em ligas balísticas e veículos autônomos de precisão milimétrica, unindo pesquisa aplicada, manufatura avançada e formação técnica.',
        hero_btn_projects: 'Ver Projetos',
        hero_btn_partnership: 'Proposta de Parceria',
        hero_btn_youtube: 'Canal no YouTube',
        hero_reel_badge: 'REEL · COMBATE',
        hero_reel_mute: 'Mudo',
        metric_1_label: 'Fundação',
        metric_1_val: '2004',
        metric_1_sub: 'CEFET-MG · Campus II',
        metric_2_label: 'Premiações',
        metric_2_val: '+60 Pódios',
        metric_2_sub: 'RoboCore & Iron Cup',
        metric_3_label: 'Catálogo Ativo',
        metric_3_val: '22 Robôs',
        metric_3_sub: 'Combate, Autonomia e Hardware',
        metric_4_label: 'Alcance Digital',
        metric_4_val: '+23.500',
        metric_4_sub: 'Visualizações / Mês',
        about_eyebrow: '01 · HISTÓRIA & ESTRUTURA',
        about_title_1: 'DUAS DÉCADAS DE',
        about_title_2: 'ENGENHARIA APLICADA',
        about_desc: 'Fundada em 2004 no CEFET-MG, a Trincabotz consolida conhecimentos acadêmicos em projetos mecânicos, firmware embarcado e gestão industrial.',
        about_card1_tag: 'Infraestrutura',
        about_card1_title: 'Usinagem, Materiais e Simulação',
        about_card1_p1: 'No combate de robôs e em pistas de alta velocidade, forças mecânicas e acelerações extremas exigem rigor de projeto. Cada peça é modelada em SolidWorks, simulada por análise de elementos finitos (FEA) e usinada em ligas de alta tenacidade como Hardox 450/500, Titânio Ti-6Al-4V e Alumínio aeronáutico 7075-T6.',
        about_card1_p2: 'Vinculada ao Departamento de Engenharia de Materiais (DEMAT) e ao Núcleo de Engenharia Aplicada a Competições (NEAC) do CEFET-MG, a equipe integra estudantes de graduação e ensino técnico que desenvolvem competências práticas voltadas para a indústria de ponta.',
        about_card2_tag: 'Capitania Geral',
        about_card2_role: 'Engenharia Elétrica · CEFET-MG',
        about_card2_quote: '"Integramos as frentes de Mecânica, Eletrônica e Gestão com foco em transferência de conhecimento entre gerações de membros e desempenho da equipe."',
        about_card2_since: 'Membro desde 2024',
        about_card2_term: 'Gestão 2024-2026',
        proj_eyebrow: '02 · PROJETOS TÉCNICOS',
        proj_title_1: 'CATÁLOGO DE ENGENHARIA',
        proj_title_2: 'COMBATE, AUTONOMIA & HARDWARE',
        proj_desc: 'Projetos desenvolvidos pela equipe Trincabotz, divididos por limites de peso, requisitos de impacto e algoritmos de controle.',
        search_ph: 'Buscar robô, arma, liga... (/)',
        filter_all: 'Todos (22)',
        filter_combat: 'Combate (13)',
        filter_autonomous: 'Autônomos (4)',
        filter_sumo: 'Sumô (3)',
        filter_hardware: 'Hardware (2)',
        feat_badge: 'Projeto em Destaque',
        feat_sub: 'Algoritmos Preditivos & Downforce',
        feat_desc: 'Seguidor de Linha Pro · Processador STM32 ARM Cortex-M4 a 170 MHz',
        feat_cpu_label: 'Frequência da CPU',
        feat_cpu_val: '170 MHz · FPU Integrada',
        feat_sensors_label: 'Sensores Ópticos',
        feat_sensors_val: '16 Sensores Calibrados',
        feat_btn_details: 'Detalhes Técnicos',
        feat_bento_1_title: '01 · Mapeamento em Memória',
        feat_bento_1_desc: 'Volta de reconhecimento inicial que armazena os trechos de curva, retas e marcadores na Flash do microcontrolador.',
        feat_bento_2_title: '02 · Corrida Preditiva',
        feat_bento_2_desc: 'Executa a volta principal no limite de aderência calculando aceleração e frenagem antes do início das curvas.',
        feat_bento_3_title: '03 · Turbina de Sucção (Downforce)',
        feat_bento_3_desc: 'Turbina aeroespacial a mais de 35.000 RPM que gera pressão negativa inferior, evitando derrapagens laterais.',
        feat_bento_4_title: '04 · Controle PID Feedforward',
        feat_bento_4_desc: 'Malha fechada com amostragem acima de 1 kHz para resposta contínua e correção de erro em alta velocidade.',
        card_mass: 'Massa',
        card_capacity: 'Capacidade',
        empty_projects_text: 'Nenhum projeto registrado nesta categoria',
        empty_projects_btn: 'Exibir catálogo completo (22)',
        actions_eyebrow: '03 · EXTENSÃO & EVENTOS',
        actions_title_1: 'AÇÕES NA COMUNIDADE',
        actions_title_2: '& ARENAS COMPETITIVAS',
        actions_desc: 'Iniciativas de extensão levando kits didáticos e robótica para escolas públicas de Belo Horizonte e disputas no cenário nacional.',
        action_1_cat: 'Oficinas Escolares · Belo Horizonte',
        action_1_title: 'Oficinas de Robótica na Escola Madre Gertrudes',
        action_1_desc: 'Membros da equipe levaram circuitos eletrônicos, kits didáticos e demonstrações práticas para alunos da rede pública estadual e municipal, estimulando o raciocínio lógico, a matemática e o interesse pelas carreiras de engenharia.',
        action_1_m1: 'Atendidos',
        action_1_m2: 'Kits',
        action_1_m3: 'Escolas',
        action_2_cat: 'Competições Oficiais · RoboCore RCX',
        action_2_title: 'Expedição nas Arenas Nacionais',
        action_2_desc: 'Manutenção e reparos em ritmo acelerado nos boxes da RoboCore Experience e Winter Challenge, com presença de combatentes como Astérion, Cáragor e F-18.',
        action_2_m1: 'Circuito 2024 · 2025',
        action_2_m2: 'Pódios Oficiais',
        action_3_cat: 'Divulgação Científica · Semana de C&T CEFET-MG',
        action_3_title: 'Mostras Técnicas e Oficinas Abertas',
        action_3_desc: 'Abertura das oficinas e laboratórios para a comunidade acadêmica e visitantes, com demonstrações de controle de motores brushless, sensores e conformação de materiais.',
        action_3_m1: '+2.000 Visitantes',
        action_3_m2: '32 Horas de Oficinas',
        part_eyebrow: '04 · PARCERIAS INSTITUCIONAIS',
        part_title_1: 'PLANO DE COTAS 2025',
        part_title_2: 'INDÚSTRIA & TECNOLOGIA',
        part_desc: 'Não atuamos com orçamentos comerciais; construímos parcerias com empresas que buscam visibilidade técnica em competições e acesso direto aos estudantes de engenharia do CEFET-MG.',
        part_callout_title: 'Documentação Oficial de Parceria',
        part_callout_desc: 'Acesse a proposta completa com detalhamento de contrapartidas, alcance nas redes (+23.500 visualizações) e cotas.',
        part_btn_prop: 'Proposta 2025 (PDF)',
        part_btn_media: 'Mídia Kit (PDF)',
        cota_select_btn: 'Selecionar',
        cota_1_tag: '01 · Apoio',
        cota_1_val: 'Até R$ 1.500',
        cota_1_name: 'Insumos & Permuta',
        cota_1_desc: 'Fornecimento de ferramentas, componentes, insumos e serviços de corte essenciais para a equipe.',
        cota_1_b1: 'Certificado anual',
        cota_1_b2: 'Logo no site oficial',
        cota_1_b3: 'Divulgação nas redes',
        cota_2_tag: '02 · Bronze',
        cota_2_val: 'R$ 1.5k a 4k',
        cota_2_name: 'Exposição Regional',
        cota_2_desc: 'Divulgação em banners de eventos, feiras tecnológicas e nos vídeos do YouTube (+9.200 views/ano).',
        cota_2_b1: 'Benefícios Apoio',
        cota_2_b2: 'Banner em eventos',
        cota_2_b3: 'Vídeos no YouTube',
        cota_3_tag: '03 · Prata',
        cota_3_val: 'R$ 4k a 8k',
        cota_3_name: 'Camisa Oficial',
        cota_3_desc: 'Logomarca estampada na camisa oficial anual e presença em torneios nacionais com relatório.',
        cota_3_b1: 'Benefícios Bronze',
        cota_3_b2: 'Camisa da equipe',
        cota_3_b3: 'Relatório anual',
        cota_4_tag: '04 · Ouro',
        cota_4_val: 'R$ 8k a 16k',
        cota_4_name: 'Logo nas Armaduras',
        cota_4_desc: 'Logomarca adesivada diretamente nos robôs de combate em arena (Astérion, Celeritas, F-18).',
        cota_4_b1: 'Benefícios Prata',
        cota_4_b2: 'Logo nas armaduras',
        cota_4_b3: 'Posição na camisa',
        cota_5_tag: '05 · Diamante Master',
        cota_5_val: 'A partir R$ 16k',
        cota_5_name: 'Naming Rights',
        cota_5_desc: 'Parceria estratégica máxima com naming rights de projetos e recrutamento prioritário no CEFET.',
        cota_5_b1: 'Benefícios Ouro',
        cota_5_b2: 'Naming rights de robô',
        cota_5_b3: 'Acesso a talentos',
        contact_corp_tag: 'Contato Corporativo',
        contact_corp_title: 'Fale com a Diretoria',
        contact_corp_desc: 'Agende uma visita técnica à equipe no CEFET-MG ou uma reunião com a diretoria para alinhar formatos de aporte financeiro ou permuta de materiais.',
        form_title: 'Envie uma Proposta de Parceria',
        form_sub: 'Preencha o formulário para receber nossa proposta completa e agendar uma reunião técnica.',
        form_ph_company: 'Nome da Empresa *',
        form_ph_rep: 'Representante ou Cargo *',
        form_ph_email: 'E-mail Corporativo *',
        form_ph_msg: 'Descreva brevemente o formato de interesse da sua empresa...',
        opt_cota_dia: 'Cota Diamante (A partir de R$ 16k)',
        opt_cota_gold: 'Cota Ouro (R$ 8k a 16k)',
        opt_cota_silver: 'Cota Prata (R$ 4k a 8k)',
        opt_cota_bronze: 'Cota Bronze (R$ 1.5k a 4k)',
        opt_cota_supp: 'Cota Apoio (Até R$ 1.5k)',
        opt_cota_mat: 'Permuta: Aço Hardox, Titânio ou Alumínio',
        opt_cota_cnc: 'Permuta: Usinagem CNC ou Corte a Jato',
        opt_cota_elec: 'Permuta: Eletrônica, PCBs e Baterias',
        form_submit_btn: 'Registrar Contato',
        form_success_msg: 'Proposta enviada com sucesso. A diretoria da Trincabotz entrará em contato em breve.',
        team_eyebrow: '05 · NÚCLEOS TÉCNICOS',
        team_title_1: 'ESTRUTURA OPERACIONAL',
        team_title_2: '& PROCESSO SELETIVO',
        team_desc: 'Estrutura dividida em três frentes principais de formação técnica e capacitação semestral para novos alunos do CEFET-MG.',
        div_1_tag: 'Núcleo 01',
        div_1_title: 'Mecânica',
        div_1_sub: 'CAD, FEA, Usinagem & Resistência',
        div_1_desc: 'Modelagem 3D em SolidWorks, análise por elementos finitos, dimensionamento de eixos e mancais, cortes CNC a jato d\'água e soldagem TIG em aços balísticos.',
        div_2_tag: 'Núcleo 02',
        div_2_title: 'Eletrônica',
        div_2_sub: 'PCBs, Firmware & Potência',
        div_2_desc: 'Projeto de placas de circuito impresso multicamadas, firmware em C/C++ para STM32, dimensionamento de pontes H de alta corrente e segurança em baterias LiPo.',
        div_3_tag: 'Núcleo 03',
        div_3_title: 'Gestão & Mídia',
        div_3_sub: 'Parcerias & Operações',
        div_3_desc: 'Captação de patrocínios industriais, prestação de contas, produção audiovisual dos combates, gestão de logística e cronograma de torneios.',
        ps_eyebrow: 'Processo Seletivo Semestral · CEFET-MG',
        ps_title: 'Ingresse na Equipe de Competição',
        ps_desc: 'Processo voltado a discentes dos cursos técnicos e de graduação do CEFET-MG. O programa capacita o trainee nos fundamentos da engenharia mecânica, eletrônica e de projetos antes da atuação nas arenas.',
        ps_s1_label: 'Etapa 01',
        ps_s1_name: 'Inscrições',
        ps_s2_label: 'Etapa 02',
        ps_s2_name: 'Dinâmica em Grupo',
        ps_s3_label: 'Etapa 03',
        ps_s3_name: 'Desafio Técnico',
        ps_s4_label: 'Etapa 04',
        ps_s4_name: 'Entrevistas',
        ps_btn_portal: 'Portal Oficial do Trainee',
        ps_btn_insta: 'Acompanhar Editais no Instagram',
        footer_desc: 'Equipe de Robótica de Competição do Centro Federal de Educação Tecnológica de Minas Gerais (CEFET-MG). Vinculada ao NEAC e ao DEMAT. Fundada em 2004.',
        footer_nav_title: 'Navegação',
        footer_contact_title: 'Contato & Localização',
        footer_rights: '© 2026 Equipe Trincabotz CEFET-MG. Todos os direitos reservados.',
        footer_back_top: 'Voltar ao Topo',
        dock_home: 'Início',
        dock_about: 'Sobre',
        dock_robots: 'Robôs',
        dock_actions: 'Ações',
        dock_support: 'Apoio'
      },
      en: {
        nav_home: 'Home',
        nav_about: 'About',
        nav_projects: 'Projects',
        nav_actions: 'Outreach & Events',
        nav_partnerships: 'Partnerships',
        nav_team: 'Team & Recruitment',
        nav_partner_cta: 'Partner With Us',
        hero_badge: 'CEFET-MG · COMPETITIVE APPLIED ENGINEERING CENTER · SINCE 2004',
        hero_eyebrow: 'HIGH-PERFORMANCE ROBOTICS',
        hero_title_1: 'COMBAT & AUTONOMOUS',
        hero_title_2: 'ROBOTIC ENGINEERING',
        hero_desc: 'CEFET-MG competitive robotics team. We design and build combat robots with ballistic alloys and millimeter-precision autonomous vehicles, uniting applied research, advanced manufacturing, and technical training.',
        hero_btn_projects: 'Explore Projects',
        hero_btn_partnership: 'Partnership Proposal',
        hero_btn_youtube: 'YouTube Channel',
        hero_reel_badge: 'REEL · COMBAT',
        hero_reel_mute: 'Mute',
        metric_1_label: 'Founded',
        metric_1_val: '2004',
        metric_1_sub: 'CEFET-MG · Campus II',
        metric_2_label: 'Awards',
        metric_2_val: '60+ Podiums',
        metric_2_sub: 'RoboCore & Iron Cup',
        metric_3_label: 'Active Catalog',
        metric_3_val: '22 Robots',
        metric_3_sub: 'Combat, Autonomous & Hardware',
        metric_4_label: 'Digital Reach',
        metric_4_val: '23,500+',
        metric_4_sub: 'Views / Month',
        about_eyebrow: '01 · HISTORY & STRUCTURE',
        about_title_1: 'TWO DECADES OF',
        about_title_2: 'APPLIED ENGINEERING',
        about_desc: 'Founded in 2004 at CEFET-MG, Trincabotz consolidates academic knowledge into mechanical projects, embedded firmware, and industrial management.',
        about_card1_tag: 'Infrastructure',
        about_card1_title: 'Machining, Materials & Simulation',
        about_card1_p1: 'In robot combat and high-speed tracks, extreme mechanical forces and accelerations demand design rigor. Every part is modeled in SolidWorks, simulated via finite element analysis (FEA), and machined in high-toughness alloys such as Hardox 450/500, Titanium Ti-6Al-4V, and aerospace Aluminum 7075-T6.',
        about_card1_p2: 'Affiliated with the Department of Materials Engineering (DEMAT) and the Competitive Applied Engineering Center (NEAC) of CEFET-MG, the team integrates undergraduate and technical students developing hands-on skills for advanced industry.',
        about_card2_tag: 'Team Captaincy',
        about_card2_role: 'Electrical Engineering · CEFET-MG',
        about_card2_quote: '"We integrate Mechanical, Electronic, and Management fronts with a focus on knowledge transfer across member generations and bench performance."',
        about_card2_since: 'Member since 2024',
        about_card2_term: 'Term 2024-2026',
        proj_eyebrow: '02 · TECHNICAL PROJECTS',
        proj_title_1: 'ENGINEERING CATALOG',
        proj_title_2: 'COMBAT, AUTONOMY & HARDWARE',
        proj_desc: 'Projects engineered at Trincabotz workbench, classified by weight limits, impact requirements, and control algorithms.',
        search_ph: 'Search robot, weapon, alloy... (/)',
        filter_all: 'All (22)',
        filter_combat: 'Combat (13)',
        filter_autonomous: 'Autonomous (4)',
        filter_sumo: 'Sumo (3)',
        filter_hardware: 'Hardware (2)',
        feat_badge: 'Featured Project',
        feat_sub: 'Predictive Algorithms & Downforce',
        feat_desc: 'Line Follower Pro · STM32 ARM Cortex-M4 processor at 170 MHz',
        feat_cpu_label: 'CPU Frequency',
        feat_cpu_val: '170 MHz · Integrated FPU',
        feat_sensors_label: 'Optical Sensors',
        feat_sensors_val: '16 Calibrated Sensors',
        feat_btn_details: 'Technical Specs',
        feat_bento_1_title: '01 · Memory Mapping',
        feat_bento_1_desc: 'Initial reconnaissance lap storing curve sections, straights, and markers in microcontroller Flash.',
        feat_bento_2_title: '02 · Predictive Racing',
        feat_bento_2_desc: 'Runs the main lap at traction limit by computing acceleration and braking prior to entering curves.',
        feat_bento_3_title: '03 · Suction Turbine (Downforce)',
        feat_bento_3_desc: 'Aerospace turbine operating over 35,000 RPM generating ground-effect negative pressure to prevent lateral slip.',
        feat_bento_4_title: '04 · Feedforward PID Control',
        feat_bento_4_desc: 'Closed loop sampled at over 1 kHz for continuous response and high-speed trajectory correction.',
        card_mass: 'Weight',
        card_capacity: 'Speed',
        empty_projects_text: 'No projects found in this category',
        empty_projects_btn: 'Show complete catalog (22)',
        actions_eyebrow: '03 · OUTREACH & EVENTS',
        actions_title_1: 'COMMUNITY OUTREACH',
        actions_title_2: '& COMPETITIVE ARENAS',
        actions_desc: 'Outreach initiatives bringing educational kits and robotics to public schools in Belo Horizonte and national tournament competitions.',
        action_1_cat: 'School Workshops · Belo Horizonte',
        action_1_title: 'Robotics Workshops at Madre Gertrudes School',
        action_1_desc: 'Team members brought electronic circuits, educational kits, and hands-on demos to public school students, stimulating logical reasoning, mathematics, and engineering interest.',
        action_1_m1: 'Students',
        action_1_m2: 'Kits',
        action_1_m3: 'Schools',
        action_2_cat: 'Official Tournaments · RoboCore RCX',
        action_2_title: 'National Arenas Expedition',
        action_2_desc: 'High-tempo pit maintenance and repairs at RoboCore Experience and Winter Challenge, featuring combatants like Astérion, Cáragor, and F-18.',
        action_2_m1: 'Circuit 2024 · 2025',
        action_2_m2: 'Official Podiums',
        action_3_cat: 'Science Outreach · CEFET-MG S&T Week',
        action_3_title: 'Technical Exhibitions & Open Workbench',
        action_3_desc: 'Opening the laboratory workbench to students and visitors, with live demos of brushless motor control, sensor telemetry, and materials testing.',
        action_3_m1: '2,000+ Visitors',
        action_3_m2: '32 Workshop Hours',
        part_eyebrow: '04 · INSTITUTIONAL PARTNERSHIPS',
        part_title_1: '2025 SPONSORSHIP TIERS',
        part_title_2: 'INDUSTRY & TECHNOLOGY',
        part_desc: 'We do not operate with commercial markups; we build partnerships with organizations seeking technical brand visibility and direct recruiting access to CEFET-MG engineering talent.',
        part_callout_title: 'Official Partnership Documentation',
        part_callout_desc: 'Access the comprehensive proposal with deliverable breakdowns, digital audience reach (23,500+ views), and tier allocations.',
        part_btn_prop: '2025 Proposal (PDF)',
        part_btn_media: 'Media Kit (PDF)',
        cota_select_btn: 'Select Tier',
        cota_1_tag: '01 · Supporter',
        cota_1_val: 'Up to R$ 1,500',
        cota_1_name: 'Supplies & Barter',
        cota_1_desc: 'Provision of tools, electronic parts, raw materials, and cutting services vital to our workshop.',
        cota_1_b1: 'Annual certificate',
        cota_1_b2: 'Logo on official site',
        cota_1_b3: 'Social media promo',
        cota_2_tag: '02 · Bronze',
        cota_2_val: 'R$ 1.5k to 4k',
        cota_2_name: 'Regional Exposure',
        cota_2_desc: 'Branding on event banners, science fairs, and YouTube videos (9,200+ views/year).',
        cota_2_b1: 'Supporter perks',
        cota_2_b2: 'Event banners',
        cota_2_b3: 'YouTube videos',
        cota_3_tag: '03 · Silver',
        cota_3_val: 'R$ 4k to 8k',
        cota_3_name: 'Official Team Jersey',
        cota_3_desc: 'Logo printed on the official team jersey and presence across national tournaments with yearly report.',
        cota_3_b1: 'Bronze perks',
        cota_3_b2: 'Team jersey branding',
        cota_3_b3: 'Yearly report',
        cota_4_tag: '04 · Gold',
        cota_4_val: 'R$ 8k to 16k',
        cota_4_name: 'Armor Logo Placement',
        cota_4_desc: 'Direct logo placement on combat robot armor inside battle arenas (Astérion, Celeritas, F-18).',
        cota_4_b1: 'Silver perks',
        cota_4_b2: 'Logo on robot armor',
        cota_4_b3: 'Jersey prominence',
        cota_5_tag: '05 · Diamond Master',
        cota_5_val: 'From R$ 16k',
        cota_5_name: 'Naming Rights',
        cota_5_desc: 'Ultimate strategic sponsorship with robot naming rights and priority talent recruiting at CEFET.',
        cota_5_b1: 'Gold perks',
        cota_5_b2: 'Robot naming rights',
        cota_5_b3: 'Priority hiring access',
        contact_corp_tag: 'Corporate Contact',
        contact_corp_title: 'Contact the Board',
        contact_corp_desc: 'Schedule a technical visit to our CEFET-MG workshop or a meeting with our board to explore financial or in-kind sponsorship.',
        form_title: 'Submit a Partnership Proposal',
        form_sub: 'Fill in the form to receive our full dossier and arrange a technical meeting.',
        form_ph_company: 'Company Name *',
        form_ph_rep: 'Contact Name or Title *',
        form_ph_email: 'Corporate Email *',
        form_ph_msg: 'Briefly describe your company\'s sponsorship interest...',
        opt_cota_dia: 'Diamond Tier (From R$ 16k)',
        opt_cota_gold: 'Gold Tier (R$ 8k to 16k)',
        opt_cota_silver: 'Silver Tier (R$ 4k to 8k)',
        opt_cota_bronze: 'Bronze Tier (R$ 1.5k to 4k)',
        opt_cota_supp: 'Supporter Tier (Up to R$ 1.5k)',
        opt_cota_mat: 'Barter: Hardox Steel, Titanium or Aluminum',
        opt_cota_cnc: 'Barter: CNC Machining or Waterjet Cutting',
        opt_cota_elec: 'Barter: Electronics, PCBs & Batteries',
        form_submit_btn: 'Submit Request',
        form_success_msg: 'Proposal submitted successfully. Trincabotz leadership will reach out shortly.',
        team_eyebrow: '05 · TECHNICAL DIVISIONS',
        team_title_1: 'OPERATIONAL STRUCTURE',
        team_title_2: '& RECRUITMENT',
        team_desc: 'Structure organized into three main technical divisions with semester-based training for new CEFET-MG students.',
        div_1_tag: 'Division 01',
        div_1_title: 'Mechanics',
        div_1_sub: 'CAD, FEA, Machining & Toughness',
        div_1_desc: '3D modeling in SolidWorks, finite element simulation, shaft and bearing sizing, CNC waterjet cutting, and TIG welding on armor steels.',
        div_2_tag: 'Division 02',
        div_2_title: 'Electronics',
        div_2_sub: 'PCBs, Firmware & Power Systems',
        div_2_desc: 'Multi-layer PCB design, C/C++ firmware on STM32 microcontrollers, high-current H-bridge sizing, and LiPo battery safety engineering.',
        div_3_tag: 'Division 03',
        div_3_title: 'Management & Media',
        div_3_sub: 'Partnerships & Operations',
        div_3_desc: 'Corporate sponsorship procurement, financial accounting, fight video production, logistics management, and tournament scheduling.',
        ps_eyebrow: 'Semester Recruitment · CEFET-MG',
        ps_title: 'Join Our Competition Workbench',
        ps_desc: 'Recruitment open to CEFET-MG technical and undergraduate students. The trainee program teaches core mechanical, electronics, and design engineering principles before arena deployment.',
        ps_s1_label: 'Stage 01',
        ps_s1_name: 'Registrations',
        ps_s2_label: 'Stage 02',
        ps_s2_name: 'Group Dynamic',
        ps_s3_label: 'Stage 03',
        ps_s3_name: 'Technical Challenge',
        ps_s4_label: 'Stage 04',
        ps_s4_name: 'Interviews',
        ps_btn_portal: 'Official Trainee Portal',
        ps_btn_insta: 'Follow Calls on Instagram',
        footer_desc: 'Competitive Robotics Team of the Federal Center for Technological Education of Minas Gerais (CEFET-MG). Linked to NEAC and DEMAT. Founded in 2004.',
        footer_nav_title: 'Navigation',
        footer_contact_title: 'Contact & Location',
        footer_rights: '© 2026 Trincabotz CEFET-MG Team. All rights reserved.',
        footer_back_top: 'Back to Top',
        dock_home: 'Home',
        dock_about: 'About',
        dock_robots: 'Robots',
        dock_actions: 'Events',
        dock_support: 'Sponsor'
      },
      es: {
        nav_home: 'Inicio',
        nav_about: 'Acerca',
        nav_projects: 'Proyectos',
        nav_actions: 'Acciones & Eventos',
        nav_partnerships: 'Alianzas',
        nav_team: 'Equipo & Selección',
        nav_partner_cta: 'Sea Patrocinador',
        hero_badge: 'CEFET-MG · NÚCLEO DE INGENIERÍA APLICADA A COMPETENCIAS · DESDE 2004',
        hero_eyebrow: 'ROBÓTICA DE ALTO RENDIMIENTO',
        hero_title_1: 'INGENIERÍA',
        hero_title_2: 'DE COMBATE & AUTONOMÍA',
        hero_desc: 'Equipo de robótica de competencia del CEFET-MG. Diseñamos y construimos robots de combate en aleaciones balísticas y vehículos autónomos de precisión milimétrica, uniendo investigación aplicada, manufactura avanzada y formación técnica.',
        hero_btn_projects: 'Ver Proyectos',
        hero_btn_partnership: 'Propuesta de Alianza',
        hero_btn_youtube: 'Canal de YouTube',
        hero_reel_badge: 'REEL · COMBATE',
        hero_reel_mute: 'Silenciar',
        metric_1_label: 'Fundación',
        metric_1_val: '2004',
        metric_1_sub: 'CEFET-MG · Campus II',
        metric_2_label: 'Premios',
        metric_2_val: '+60 Podios',
        metric_2_sub: 'RoboCore & Iron Cup',
        metric_3_label: 'Catálogo Activo',
        metric_3_val: '22 Robots',
        metric_3_sub: 'Combate, Autonomía y Hardware',
        metric_4_label: 'Alcance Digital',
        metric_4_val: '+23.500',
        metric_4_sub: 'Vistas / Mes',
        about_eyebrow: '01 · HISTORIA Y ESTRUCTURA',
        about_title_1: 'DOS DÉCADAS DE',
        about_title_2: 'INGENIERÍA APLICADA',
        about_desc: 'Fundada en 2004 en el CEFET-MG, Trincabotz consolida conocimientos académicos en proyectos mecánicos, firmware embebido y gestión industrial.',
        about_card1_tag: 'Infraestructura',
        about_card1_title: 'Mecanizado, Materiales y Simulación',
        about_card1_p1: 'En el combate de robots y pistas de alta velocidad, las fuerzas mecánicas y aceleraciones extremas exigen rigor de diseño. Cada pieza es modelada en SolidWorks, simulada por análisis de elementos finitos (FEA) y mecanizada en aleaciones de alta tenacidad como Hardox 450/500, Titanio Ti-6Al-4V y Aluminio aeroespacial 7075-T6.',
        about_card1_p2: 'Vinculada al Departamento de Ingeniería de Materiales (DEMAT) y al Núcleo de Ingeniería Aplicada a Competencias (NEAC) del CEFET-MG, el equipo integra estudiantes universitarios y técnicos que desarrollan competencias prácticas para la industria avanzada.',
        about_card2_tag: 'Capitanía General',
        about_card2_role: 'Ingeniería Eléctrica · CEFET-MG',
        about_card2_quote: '"Integramos las áreas de Mecánica, Electrónica y Gestión con enfoque en la transferencia de conocimiento intergeneracional y desempeño en banco de pruebas."',
        about_card2_since: 'Miembro desde 2024',
        about_card2_term: 'Gestión 2024-2026',
        proj_eyebrow: '02 · PROYECTOS TÉCNICOS',
        proj_title_1: 'CATÁLOGO DE INGENIERÍA',
        proj_title_2: 'COMBATE, AUTONOMÍA & HARDWARE',
        proj_desc: 'Proyectos desarrollados en el banco de pruebas de Trincabotz, clasificados por límites de peso, requisitos de impacto y algoritmos de control.',
        search_ph: 'Buscar robot, arma, aleación... (/)',
        filter_all: 'Todos (22)',
        filter_combat: 'Combate (13)',
        filter_autonomous: 'Autónomos (4)',
        filter_sumo: 'Sumo (3)',
        filter_hardware: 'Hardware (2)',
        feat_badge: 'Proyecto Destacado',
        feat_sub: 'Algoritmos Predictivos & Downforce',
        feat_desc: 'Seguidor de Línea Pro · Procesador STM32 ARM Cortex-M4 a 170 MHz',
        feat_cpu_label: 'Frecuencia de CPU',
        feat_cpu_val: '170 MHz · FPU Integrada',
        feat_sensors_label: 'Sensores Ópticos',
        feat_sensors_val: '16 Sensores Calibrados',
        feat_btn_details: 'Detalles Técnicos',
        feat_bento_1_title: '01 · Mapeo en Memoria',
        feat_bento_1_desc: 'Vuelta de reconocimiento inicial que almacena curvas, rectas y marcadores en la Flash del microcontrolador.',
        feat_bento_2_title: '02 · Carrera Predictiva',
        feat_bento_2_desc: 'Ejecuta la vuelta principal al límite de tracción calculando aceleración y frenado antes de las curvas.',
        feat_bento_3_title: '03 · Turbina de Succión (Downforce)',
        feat_bento_3_desc: 'Turbina aeroespacial a más de 35.000 RPM que genera presión negativa inferior, evitando derrapes laterales.',
        feat_bento_4_title: '04 · Control PID Feedforward',
        feat_bento_4_desc: 'Lazo cerrado muestreado a más de 1 kHz para respuesta continua y corrección de error a alta velocidad.',
        card_mass: 'Masa',
        card_capacity: 'Velocidad',
        empty_projects_text: 'Ningún proyecto registrado en esta categoría',
        empty_projects_btn: 'Mostrar catálogo completo (22)',
        actions_eyebrow: '03 · EXTENSIÓN Y EVENTOS',
        actions_title_1: 'ACCIONES COMUNITARIAS',
        actions_title_2: '& ARENAS COMPETITIVAS',
        actions_desc: 'Iniciativas de extensión llevando kits didácticos y robótica a escuelas públicas de Belo Horizonte y torneos nacionales.',
        action_1_cat: 'Talleres Escolares · Belo Horizonte',
        action_1_title: 'Talleres de Robótica en la Escuela Madre Gertrudes',
        action_1_desc: 'Miembros del equipo llevaron circuitos electrónicos, kits didácticos y demostraciones prácticas a alumnos de escuelas públicas, estimulando el razonamiento lógico y vocaciones de ingeniería.',
        action_1_m1: 'Beneficiarios',
        action_1_m2: 'Kits',
        action_1_m3: 'Escuelas',
        action_2_cat: 'Competencias Oficiales · RoboCore RCX',
        action_2_title: 'Expedición en Arenas Nacionales',
        action_2_desc: 'Mantenimiento y reparaciones intensivas en boxes de RoboCore Experience y Winter Challenge, con combatientes como Astérion, Cáragor y F-18.',
        action_2_m1: 'Circuito 2024 · 2025',
        action_2_m2: 'Podios Oficiales',
        action_3_cat: 'Divulgación Científica · Semana de C&T CEFET-MG',
        action_3_title: 'Muestras Técnicas y Banco Abierto',
        action_3_desc: 'Apertura de talleres para la comunidad académica y visitantes, con demostraciones de motores brushless, sensores y ensayo de materiales.',
        action_3_m1: '+2.000 Visitantes',
        action_3_m2: '32 Horas de Talleres',
        part_eyebrow: '04 · ALIANZAS INSTITUCIONALES',
        part_title_1: 'PLAN DE CUOTAS 2025',
        part_title_2: 'INDUSTRIA Y TECNOLOGÍA',
        part_desc: 'No operamos con fines comerciales; forjamos alianzas con empresas que buscan visibilidad técnica y acceso directo a talentos de ingeniería de CEFET-MG.',
        part_callout_title: 'Documentación Oficial de Alianza',
        part_callout_desc: 'Consulte la propuesta completa con desglose de contrapartidas, alcance digital (+23.500 vistas) y cuotas.',
        part_btn_prop: 'Propuesta 2025 (PDF)',
        part_btn_media: 'Kit de Medios (PDF)',
        cota_select_btn: 'Seleccionar',
        cota_1_tag: '01 · Apoyo',
        cota_1_val: 'Hasta R$ 1.500',
        cota_1_name: 'Insumos y Permuta',
        cota_1_desc: 'Suministro de herramientas, componentes, insumos y servicios de corte esenciales.',
        cota_1_b1: 'Certificado anual',
        cota_1_b2: 'Logotipo en web',
        cota_1_b3: 'Difusión en redes',
        cota_2_tag: '02 · Bronce',
        cota_2_val: 'R$ 1.5k a 4k',
        cota_2_name: 'Exposición Regional',
        cota_2_desc: 'Difusión en banners de eventos, ferias tecnológicas y videos de YouTube (+9.200 views/año).',
        cota_2_b1: 'Beneficios Apoyo',
        cota_2_b2: 'Banners en eventos',
        cota_2_b3: 'Videos de YouTube',
        cota_3_tag: '03 · Plata',
        cota_3_val: 'R$ 4k a 8k',
        cota_3_name: 'Camiseta Oficial',
        cota_3_desc: 'Logotipo impreso en la camiseta oficial del equipo y presencia en torneos nacionales con informe anual.',
        cota_3_b1: 'Beneficios Bronce',
        cota_3_b2: 'Camiseta de equipo',
        cota_3_b3: 'Informe anual',
        cota_4_tag: '04 · Oro',
        cota_4_val: 'R$ 8k a 16k',
        cota_4_name: 'Logotipo en Armaduras',
        cota_4_desc: 'Logotipo aplicado directamente en las armaduras de los robots de combate (Astérion, Celeritas, F-18).',
        cota_4_b1: 'Beneficios Plata',
        cota_4_b2: 'Logo en armadura',
        cota_4_b3: 'Presencia camiseta',
        cota_5_tag: '05 · Diamante Master',
        cota_5_val: 'A partir de R$ 16k',
        cota_5_name: 'Naming Rights',
        cota_5_desc: 'Alianza estratégica máxima con derechos de nombre (naming rights) y reclutamiento preferencial.',
        cota_5_b1: 'Beneficios Oro',
        cota_5_b2: 'Naming rights robot',
        cota_5_b3: 'Acceso a talentos',
        contact_corp_tag: 'Contacto Corporativo',
        contact_corp_title: 'Hable con la Directiva',
        contact_corp_desc: 'Programe una visita técnica al taller en CEFET-MG o una reunión con la directiva para evaluar opciones de patrocinio o permuta.',
        form_title: 'Envíe una Propuesta de Alianza',
        form_sub: 'Complete el formulario para recibir nuestra propuesta completa y agendar una reunión técnica.',
        form_ph_company: 'Nombre de la Empresa *',
        form_ph_rep: 'Representante o Cargo *',
        form_ph_email: 'Correo Corporativo *',
        form_ph_msg: 'Describa brevemente el interés o propuesta de su empresa...',
        opt_cota_dia: 'Cuota Diamante (A partir de R$ 16k)',
        opt_cota_gold: 'Cuota Oro (R$ 8k a 16k)',
        opt_cota_silver: 'Cuota Plata (R$ 4k a 8k)',
        opt_cota_bronze: 'Cuota Bronce (R$ 1.5k a 4k)',
        opt_cota_supp: 'Cuota Apoyo (Hasta R$ 1.5k)',
        opt_cota_mat: 'Permuta: Acero Hardox, Titanio o Aluminio',
        opt_cota_cnc: 'Permuta: Mecanizado CNC o Corte por Chorro de Agua',
        opt_cota_elec: 'Permuta: Electrónica, PCBs y Baterías',
        form_submit_btn: 'Registrar Contacto',
        form_success_msg: 'Propuesta enviada con éxito. La directiva de Trincabotz se pondrá en contacto pronto.',
        team_eyebrow: '05 · NÚCLEOS TÉCNICOS',
        team_title_1: 'ESTRUCTURA OPERATIVA',
        team_title_2: '& PROCESO DE SELECCIÓN',
        team_desc: 'Estructura dividida en tres áreas de formación técnica y capacitación semestral para nuevos estudiantes de CEFET-MG.',
        div_1_tag: 'Núcleo 01',
        div_1_title: 'Mecánica',
        div_1_sub: 'CAD, FEA, Mecanizado & Resistencia',
        div_1_desc: 'Modelado 3D en SolidWorks, simulación por elementos finitos, dimensionado de ejes, corte por chorro de agua y soldadura TIG en aceros balísticos.',
        div_2_tag: 'Núcleo 02',
        div_2_title: 'Electrónica',
        div_2_sub: 'PCBs, Firmware & Potencia',
        div_2_desc: 'Diseño de placas multicapa (PCB), firmware en C/C++ para STM32, puentes H de alta corriente y protocolos de seguridad con baterías LiPo.',
        div_3_tag: 'Núcleo 03',
        div_3_title: 'Gestión & Medios',
        div_3_sub: 'Alianzas & Operaciones',
        div_3_desc: 'Captación de patrocinios, rendición de cuentas, producción audiovisual, logística y coordinación en torneos.',
        ps_eyebrow: 'Proceso de Selección Semestral · CEFET-MG',
        ps_title: 'Únete al Equipo de Competencia',
        ps_desc: 'Proceso dirigido a estudiantes técnicos y universitarios de CEFET-MG. El programa capacita a los aspirantes en mecánica, electrónica y proyectos antes de la pista.',
        ps_s1_label: 'Etapa 01',
        ps_s1_name: 'Inscripciones',
        ps_s2_label: 'Etapa 02',
        ps_s2_name: 'Dinámica Grupal',
        ps_s3_label: 'Etapa 03',
        ps_s3_name: 'Desafío Técnico',
        ps_s4_label: 'Etapa 04',
        ps_s4_name: 'Entrevistas',
        ps_btn_portal: 'Portal Oficial del Trainee',
        ps_btn_insta: 'Seguir Convocatorias en Instagram',
        footer_desc: 'Equipo de Robótica de Competencia del Centro Federal de Educación Tecnológica de Minas Gerais (CEFET-MG). Vinculado al NEAC y DEMAT. Fundado en 2004.',
        footer_nav_title: 'Navegación',
        footer_contact_title: 'Contacto y Ubicación',
        footer_rights: '© 2026 Equipo Trincabotz CEFET-MG. Todos los derechos reservados.',
        footer_back_top: 'Volver Arriba',
        dock_home: 'Inicio',
        dock_about: 'Acerca',
        dock_robots: 'Robots',
        dock_actions: 'Eventos',
        dock_support: 'Alianzas'
      }
    };

    function applyAppLang(lang, save) {
      if (!APP_LANGUAGES.includes(lang)) lang = 'pt';
      currentAppLang = lang;

      // Update HTML lang attribute
      document.documentElement.setAttribute('lang', LANG_HTML[lang]);

      // Update Header Button UI
      const label = document.getElementById('lang-toggle-label');
      const btn = document.getElementById('lang-toggle-btn');
      if (label) label.textContent = LANG_CODES[lang];
      if (btn) btn.setAttribute('title', LANG_TITLES[lang]);

      // Translate all [data-i18n] text nodes
      const dict = I18N[lang] || I18N['pt'];
      const elements = document.querySelectorAll('[data-i18n]');
      elements.forEach(el => {
        const key = el.getAttribute('data-i18n');
        if (dict[key]) {
          el.textContent = dict[key];
        }
      });

      // Translate all [data-i18n-ph] input placeholders
      const phElements = document.querySelectorAll('[data-i18n-ph]');
      phElements.forEach(el => {
        const key = el.getAttribute('data-i18n-ph');
        if (dict[key]) {
          el.setAttribute('placeholder', dict[key]);
        }
      });

      if (save) {
        try {
          localStorage.setItem('tb_lang', lang);
        } catch(e) {}
      }
    }

    function cycleAppLang() {
      const idx = APP_LANGUAGES.indexOf(currentAppLang);
      const nextLang = APP_LANGUAGES[(idx + 1) % APP_LANGUAGES.length];
      applyAppLang(nextLang, true);
    }

    (function initLangEngine() {
      let saved = 'pt';
      try {
        saved = localStorage.getItem('tb_lang') || 'pt';
      } catch(e) {}
      applyAppLang(saved, false);
    })();"""

if theme_engine_end in content:
    content = content.replace(theme_engine_end, i18n_code_block)
    print("Injected trilingual translation engine script")
else:
    print("WARNING: theme_engine_end not found")

with open('scripts/build_refined_site.py', 'w', encoding='utf-8') as f:
    f.write(content)

print("SUCCESS: scripts/build_refined_site.py successfully updated with Trilingual Translation System")
