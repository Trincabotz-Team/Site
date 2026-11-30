import re

with open('scripts/build_refined_site.py', 'r', encoding='utf-8') as f:
    c = f.read()

# 1. Add CSS rules for hero journey card
journey_css = '''
    /* BANNER FAÇA PARTE DA NOSSA JORNADA (HERO BANNER) */
    .hero-journey-card {{
      background: linear-gradient(135deg, #EC3136 0%, #B91C1C 50%, #7F1D1D 100%) !important;
      border-radius: 1.5rem;
      padding: 2.5rem 2rem;
      position: relative;
      overflow: hidden;
      box-shadow: 0 20px 45px -10px rgba(236, 49, 54, 0.35);
      border: 1px solid rgba(255, 255, 255, 0.15);
    }}
    @media (min-width: 768px) {{
      .hero-journey-card {{
        padding: 3.5rem 3.5rem;
      }}
    }}
    .hero-journey-inner {{
      display: flex;
      flex-direction: column;
      gap: 2rem;
      position: relative;
      z-index: 2;
    }}
    @media (min-width: 1024px) {{
      .hero-journey-inner {{
        flex-direction: row;
        align-items: center;
        justify-content: space-between;
      }}
    }}
    .hero-journey-content {{
      max-width: 44rem;
    }}
    .hero-journey-actions {{
      display: flex;
      flex-direction: column;
      gap: 0.875rem;
      shrink: 0;
      min-width: 15rem;
    }}
    @media (min-width: 640px) and (max-width: 1023px) {{
      .hero-journey-actions {{
        flex-direction: row;
      }}
    }}
'''

target_css = '    /* TABS DE PRINCÍPIOS (ESTILO FÓRMULA CEFAST / TRINCABOTZ) */'
if target_css in c and '.hero-journey-card' not in c:
    c = c.replace(target_css, journey_css + '\n' + target_css)
    print('Journey CSS added successfully!')

# 2. Update HTML of hero journey section
old_journey_html = '''    <!-- ========================================================= -->
    <!-- 4. FAÇA PARTE DA NOSSA JORNADA                            -->
    <!-- ========================================================= -->
    <div class="max-w-7xl mx-auto w-full mt-20 mb-6">
      <div class="rounded-3xl bg-gradient-to-r from-primary via-primary-hover to-red-900 text-white p-8 sm:p-14 relative overflow-hidden shadow-2xl">
        <!-- Background Pattern Decor -->
        <div class="absolute inset-0 bg-black/25 pointer-events-none"></div>
        <div class="absolute -right-10 -bottom-10 w-96 h-96 rounded-full bg-white/5 blur-3xl pointer-events-none"></div>

        <div class="relative z-10 grid grid-cols-1 lg:grid-cols-12 gap-8 items-center">
          <div class="lg:col-span-8 space-y-4">
            <span class="text-xs font-mono font-bold uppercase tracking-[0.2em] text-red-200 block" data-i18n="hero_journey_eyebrow">
              CONEXÃO &amp; PARCERIAS ESTRATÉGICAS
            </span>
            <h2 class="font-display font-black text-3xl sm:text-5xl text-white uppercase tracking-tight" data-i18n="hero_journey_title">
              Faça Parte da Nossa Jornada
            </h2>
            <p class="text-sm sm:text-base text-red-100 font-sans leading-relaxed max-w-2xl" data-i18n="hero_journey_desc">
              Junte-se aos nossos apoiadores e impulsione a robótica competitiva e a inovação tecnológica da UFCI-MG (antigo CEFET-MG). Juntos, formamos novos talentos de engenharia e levamos a tecnologia brasileira ao topo do mundo.
            </p>
          </div>
          
          <div class="lg:col-span-4 flex flex-col sm:flex-row lg:flex-col gap-4 justify-center">
            <a href="#parcerias" onclick="switchView('parcerias');" class="touch-target px-6 py-4 rounded-xl bg-white text-slate-950 hover:bg-slate-100 font-mono text-xs uppercase tracking-wider font-bold transition-all text-center shadow-lg active:scale-95">
              <span data-i18n="hero_journey_btn_sponsors">Ver Apoiadores &amp; Cotas</span>
            </a>
            <a href="#contato" onclick="switchView('contato');" class="touch-target px-6 py-4 rounded-xl bg-black/30 hover:bg-black/50 border border-white/25 text-white font-mono text-xs uppercase tracking-wider font-semibold transition-all text-center active:scale-95">
              <span data-i18n="hero_journey_btn_contact">Fale Conosco</span>
            </a>
          </div>
        </div>
      </div>
    </div>'''

new_journey_html = '''    <!-- ========================================================= -->
    <!-- 4. FAÇA PARTE DA NOSSA JORNADA                            -->
    <!-- ========================================================= -->
    <div class="max-w-7xl mx-auto w-full mt-20 mb-6">
      <div class="hero-journey-card text-white">
        <!-- Subtle Pattern Decor -->
        <div class="absolute inset-0 bg-black/20 pointer-events-none"></div>
        <div class="absolute -right-10 -bottom-10 w-96 h-96 rounded-full bg-white/10 blur-3xl pointer-events-none"></div>

        <div class="hero-journey-inner">
          <div class="hero-journey-content space-y-4">
            <span class="text-xs font-mono font-bold uppercase tracking-[0.2em] text-red-200 block" data-i18n="hero_journey_eyebrow">
              CONEXÃO &amp; PARCERIAS ESTRATÉGICAS
            </span>
            <h2 class="font-display font-black text-3xl sm:text-4xl lg:text-5xl text-white uppercase tracking-tight" data-i18n="hero_journey_title">
              Faça Parte da Nossa Jornada
            </h2>
            <p class="text-sm sm:text-base text-red-100 font-sans leading-relaxed" data-i18n="hero_journey_desc">
              Junte-se aos nossos apoiadores e impulsione a robótica competitiva e a inovação tecnológica da UFCI-MG (antigo CEFET-MG). Juntos, formamos novos talentos de engenharia e levamos a tecnologia brasileira ao topo do mundo.
            </p>
          </div>
          
          <div class="hero-journey-actions">
            <a href="#parcerias" onclick="switchView('parcerias');" class="touch-target px-6 py-3.5 rounded-xl bg-white text-slate-950 hover:bg-slate-100 font-mono text-xs uppercase tracking-wider font-bold transition-all text-center shadow-lg active:scale-95 whitespace-nowrap">
              <span data-i18n="hero_journey_btn_sponsors">Ver Apoiadores &amp; Cotas</span>
            </a>
            <a href="#contato" onclick="switchView('contato');" class="touch-target px-6 py-3.5 rounded-xl bg-black/35 hover:bg-black/55 border border-white/25 text-white font-mono text-xs uppercase tracking-wider font-semibold transition-all text-center active:scale-95 whitespace-nowrap">
              <span data-i18n="hero_journey_btn_contact">Fale Conosco</span>
            </a>
          </div>
        </div>
      </div>
    </div>'''

if old_journey_html in c:
    c = c.replace(old_journey_html, new_journey_html)
    print('HTML for journey updated successfully!')

with open('scripts/build_refined_site.py', 'w', encoding='utf-8') as f:
    f.write(c)
