import re

with open('scripts/build_refined_site.py', 'r', encoding='utf-8') as f:
    c = f.read()

# 1. Update CSS
old_css = '''    .hero-metrics-glass {{
      background-color: rgba(22, 27, 51, 0.56);
      backdrop-filter: blur(18px) saturate(180%);
      -webkit-backdrop-filter: blur(18px) saturate(180%);
      border: 1px solid var(--color-border);
      border-radius: 1rem;
      padding: 1.5rem;
    }}'''

new_css = '''    .hero-metrics-glass {{
      background-color: rgba(22, 27, 51, 0.56);
      backdrop-filter: blur(18px) saturate(180%);
      -webkit-backdrop-filter: blur(18px) saturate(180%);
      border: 1px solid var(--color-border);
      border-radius: 0.875rem;
      padding: 0.875rem 1.15rem;
    }}
    .hero-metric-card .hero-metric-val {{
      font-size: 1.25rem !important;
      line-height: 1.15 !important;
      margin-top: 0.15rem;
      margin-bottom: 0.15rem;
    }}
    @media (min-width: 640px) {{
      .hero-metric-card .hero-metric-val {{
        font-size: 1.375rem !important;
      }}
    }}
    .hero-metric-card .hero-metric-sub {{
      font-size: 0.6875rem !important;
      line-height: 1.35 !important;
    }}
    .hero-metric-card .hero-metric-label {{
      font-size: 0.5625rem !important;
      letter-spacing: 0.16em !important;
    }}'''

if old_css in c:
    c = c.replace(old_css, new_css, 1)
    print('CSS for hero-metrics-glass replaced successfully.')
else:
    print('old_css not found!')

# 2. Update HTML
old_html = '''          <!-- HERO METRICS: LOGO ABAIXO DOS BOTÕES NA COLUNA ESQUERDA -->
          <div class="hero-metrics-glass grid grid-cols-2 sm:grid-cols-4 gap-4">
            <div class="hero-metric-card space-y-1">
              <span class="text-[10px] font-mono uppercase tracking-[0.18em] text-titanium-400 block" data-i18n="metric_1_label">Desde</span>
              <div class="hero-metric-val font-display font-black text-2xl sm:text-3xl text-white tracking-tight leading-none" data-i18n="metric_1_val" data-count-target="2004" data-count-prefix="" data-count-suffix="" data-count-sep="false">2004</div>
              <span class="text-xs text-titanium-400 font-sans block pt-0.5" data-i18n="metric_1_sub">Fomentando o cenário em Minas e no mundo!</span>
            </div>
            <div class="hero-metric-card space-y-1">
              <span class="text-[10px] font-mono uppercase tracking-[0.18em] text-titanium-400 block" data-i18n="metric_2_label">Premiações</span>
              <div class="hero-metric-val font-display font-black text-2xl sm:text-3xl text-white tracking-tight leading-none" data-i18n="metric_2_val" data-count-target="100" data-count-prefix="+" data-count-suffix=" Pódios" data-count-sep="false">+100 Pódios</div>
              <span class="text-xs text-titanium-400 font-sans block pt-0.5" data-i18n="metric_2_sub">Competições nacionais e internacionais</span>
            </div>
            <div class="hero-metric-card space-y-1">
              <span class="text-[10px] font-mono uppercase tracking-[0.18em] text-titanium-400 block" data-i18n="metric_3_label">Em 20 anos</span>
              <div class="hero-metric-val font-display font-black text-2xl sm:text-3xl text-white tracking-tight leading-none" data-i18n="metric_3_val" data-count-target="40" data-count-prefix="+" data-count-suffix=" robôs" data-count-sep="false">+40 robôs</div>
              <span class="text-xs text-titanium-400 font-sans block pt-0.5" data-i18n="metric_3_sub">Combate, autônomos e RC</span>
            </div>
            <div class="hero-metric-card space-y-1">
              <span class="text-[10px] font-mono uppercase tracking-[0.18em] text-titanium-400 block" data-i18n="metric_4_label">Alcance Digital</span>
              <div class="hero-metric-val font-display font-black text-2xl sm:text-3xl text-white tracking-tight leading-none" data-i18n="metric_4_val" data-count-target="23500" data-count-prefix="+" data-count-suffix="" data-count-sep="true">+23.500</div>
              <span class="text-xs text-titanium-400 font-sans block pt-0.5" data-i18n="metric_4_sub">Visualizações / Mês</span>
            </div>
          </div>'''

new_html = '''          <!-- HERO METRICS: LOGO ABAIXO DOS BOTÕES NA COLUNA ESQUERDA -->
          <div class="hero-metrics-glass grid grid-cols-2 sm:grid-cols-4 gap-3 sm:gap-4 max-w-2xl">
            <div class="hero-metric-card space-y-0.5">
              <span class="hero-metric-label font-mono uppercase text-titanium-400 block" data-i18n="metric_1_label">Desde</span>
              <div class="hero-metric-val font-display font-black text-white tracking-tight leading-none" data-i18n="metric_1_val" data-count-target="2004" data-count-prefix="" data-count-suffix="" data-count-sep="false">2004</div>
              <span class="hero-metric-sub text-titanium-400 font-sans block pt-0.5" data-i18n="metric_1_sub">Fomentando o cenário em Minas e no mundo!</span>
            </div>
            <div class="hero-metric-card space-y-0.5">
              <span class="hero-metric-label font-mono uppercase text-titanium-400 block" data-i18n="metric_2_label">Premiações</span>
              <div class="hero-metric-val font-display font-black text-white tracking-tight leading-none" data-i18n="metric_2_val" data-count-target="100" data-count-prefix="+" data-count-suffix=" Pódios" data-count-sep="false">+100 Pódios</div>
              <span class="hero-metric-sub text-titanium-400 font-sans block pt-0.5" data-i18n="metric_2_sub">Competições nacionais e internacionais</span>
            </div>
            <div class="hero-metric-card space-y-0.5">
              <span class="hero-metric-label font-mono uppercase text-titanium-400 block" data-i18n="metric_3_label">Em 20 anos</span>
              <div class="hero-metric-val font-display font-black text-white tracking-tight leading-none" data-i18n="metric_3_val" data-count-target="40" data-count-prefix="+" data-count-suffix=" robôs" data-count-sep="false">+40 robôs</div>
              <span class="hero-metric-sub text-titanium-400 font-sans block pt-0.5" data-i18n="metric_3_sub">Combate, autônomos e RC</span>
            </div>
            <div class="hero-metric-card space-y-0.5">
              <span class="hero-metric-label font-mono uppercase text-titanium-400 block" data-i18n="metric_4_label">Alcance Digital</span>
              <div class="hero-metric-val font-display font-black text-white tracking-tight leading-none" data-i18n="metric_4_val" data-count-target="23500" data-count-prefix="+" data-count-suffix="" data-count-sep="true">+23.500</div>
              <span class="hero-metric-sub text-titanium-400 font-sans block pt-0.5" data-i18n="metric_4_sub">Visualizações / Mês</span>
            </div>
          </div>'''

if old_html in c:
    c = c.replace(old_html, new_html, 1)
    print('HTML for hero-metrics replaced successfully.')
else:
    print('old_html not found!')

with open('scripts/build_refined_site.py', 'w', encoding='utf-8') as f:
    f.write(c)
