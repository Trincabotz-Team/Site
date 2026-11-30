import json
import re

with open('src/data/live_data.json', 'r', encoding='utf-8') as f:
    data = json.load(f)

robots = data['robots']

cards_html = []
for r in robots:
    badge_color = 'bg-amber-500/20 text-amber-300 border-amber-500/40' if 'Campeão' in r.get('status', '') else ('bg-electric/20 text-electric border-electric/40' if r['group'] == 'autonomos' else 'bg-primary/20 text-primary border-primary/40')
    
    card = f'''          <!-- CARD: {r['name']} -->
          <div data-group="{r['group']}" onclick="openRobotModal('{r['id']}')" class="project-card agency-card group rounded-xl bg-surface/90 border border-surface-border hover:border-primary/60 transition-all duration-300 overflow-hidden cursor-pointer flex flex-col justify-between hover:-translate-y-1 relative">
            <div class="relative h-56 w-full overflow-hidden bg-surface-raised agency-img-frame">
              <img src="{r['image']}" alt="{r['name']}" class="w-full h-full object-cover transition-transform duration-700 group-hover:scale-105">
              <div class="absolute inset-0 bg-gradient-to-t from-surface via-surface/30 to-transparent"></div>
              <span class="absolute top-3 left-3 text-[10px] font-mono font-bold uppercase px-2.5 py-1 rounded border {badge_color}">{r.get('status', 'Ativo')}</span>
              <span class="absolute top-3 right-3 text-[11px] font-mono text-titanium-300 bg-surface/90 px-2 py-0.5 rounded border border-surface-border">{r['category']}</span>
            </div>
            <div class="p-5 flex-1 flex flex-col justify-between">
              <div>
                <div class="flex items-center justify-between">
                  <h3 class="font-display font-black text-2xl text-white uppercase tracking-tight group-hover:text-primary transition-colors">
                    {r['name']}
                  </h3>
                  <span class="text-titanium-500 group-hover:text-primary transition-colors text-lg font-mono font-bold">→</span>
                </div>
                <p class="text-xs text-titanium-400 font-sans mt-2 line-clamp-2 leading-relaxed">{r['description']}</p>
              </div>
              <div class="mt-5 pt-4 border-t border-surface-border/60 grid grid-cols-2 gap-2 text-xs font-mono">
                <div>
                  <span class="text-[10px] text-titanium-500 uppercase block">Peso / Classe</span>
                  <span class="text-titanium-200 font-semibold">{r['weight']}</span>
                </div>
                <div>
                  <span class="text-[10px] text-titanium-500 uppercase block">Velocidade / Taxa</span>
                  <span class="text-titanium-200 font-semibold">{r['topSpeed']}</span>
                </div>
              </div>
            </div>
          </div>'''
    cards_html.append(card)

projects_grid_str = '\n'.join(cards_html)

new_projects_section = f'''  <!-- 03. PROJETOS (CATÁLOGO COMPLETO - 22 PROJETOS) -->
  <section id="projetos" class="relative py-28 px-4 sm:px-6 lg:px-8 z-10 overflow-hidden">
    
    <!-- ADESIVOS DE PROJETOS (SEM HERO) -->
    <div class="absolute top-10 left-6 z-20 hidden sm:block">
      <img src="assets/adesivos/proibido_rampas.png" alt="Adesivo Proibido Rampas" class="w-28 h-auto -rotate-6 sticker-hover drop-shadow-[0_15px_25px_rgba(0,0,0,0.8)]">
    </div>
    <div class="absolute top-10 right-6 z-20 hidden sm:block">
      <img src="assets/adesivos/asterion_caragor.png" alt="Adesivo Astérion e Cáragor" class="w-32 h-auto rotate-12 sticker-hover drop-shadow-[0_15px_25px_rgba(0,0,0,0.8)]">
    </div>

    <div class="max-w-7xl mx-auto">
      <div class="flex flex-col lg:flex-row lg:items-end justify-between mb-12 gap-6 border-b border-surface-border pb-8">
        <div>
          <span class="text-xs font-mono font-bold tracking-[0.25em] text-primary uppercase block mb-2">02 // CATÁLOGO DE ENGENHARIA</span>
          <h2 class="font-display font-black text-3xl sm:text-5xl text-white uppercase tracking-tight">
            PROJETOS & PLATAFORMAS<br>
            <span class="text-transparent bg-clip-text bg-gradient-to-r from-primary to-electric">COMBATE, AUTONOMIA & ELETRÔNICA</span>
          </h2>
          <p class="text-sm text-titanium-400 font-sans mt-2 max-w-xl">
            Desde máquinas pesadas de destruição cinética até robôs autônomos de precisão e drivers eletrônicos projetados no laboratório do CEFET-MG.
          </p>
        </div>

        <!-- CATEGORY FILTER BUTTONS -->
        <div class="flex flex-wrap items-center gap-2 p-1.5 rounded-xl bg-surface border border-surface-border">
          <button id="filter-btn-all" onclick="filterProjects('all')" class="filter-pill active px-4 py-2 rounded-lg text-xs font-mono font-bold uppercase tracking-wider bg-primary text-white shadow-[0_0_15px_rgba(236,49,54,0.4)] transition-all">
            Todos (22)
          </button>
          <button id="filter-btn-combate" onclick="filterProjects('combate')" class="filter-pill px-4 py-2 rounded-lg text-xs font-mono font-bold uppercase tracking-wider text-titanium-400 hover:text-white transition-all">
            Combate (13)
          </button>
          <button id="filter-btn-autonomos" onclick="filterProjects('autonomos')" class="filter-pill px-4 py-2 rounded-lg text-xs font-mono font-bold uppercase tracking-wider text-titanium-400 hover:text-white transition-all">
            Autônomos (4)
          </button>
          <button id="filter-btn-sumo" onclick="filterProjects('sumo')" class="filter-pill px-4 py-2 rounded-lg text-xs font-mono font-bold uppercase tracking-wider text-titanium-400 hover:text-white transition-all">
            Sumô (3)
          </button>
          <button id="filter-btn-hardware" onclick="filterProjects('hardware')" class="filter-pill px-4 py-2 rounded-lg text-xs font-mono font-bold uppercase tracking-wider text-titanium-400 hover:text-white transition-all">
            Hockey & Hardware (2)
          </button>
        </div>
      </div>

      <!-- FEATURED HERO BLUEPRINT: CELERITAS (AUTÔNOMO) -->
      <div id="featured-celeritas-blueprint" class="mb-12 bg-gradient-to-br from-surface to-surface-raised border border-electric/40 rounded-2xl p-6 sm:p-10 backdrop-blur-xl relative overflow-hidden shadow-[0_0_40px_rgba(0,240,255,0.08)]">
        <div class="flex flex-col lg:flex-row lg:items-center justify-between gap-6 mb-8 pb-6 border-b border-surface-border">
          <div>
            <div class="inline-flex items-center gap-2 px-3 py-1 rounded bg-electric/15 border border-electric/40 text-electric text-xs font-mono font-bold uppercase mb-3">
              Destaque de Alta Autonomia • Algoritmos Preditivos & Downforce
            </div>
            <h3 class="font-display font-black text-4xl sm:text-5xl text-white uppercase tracking-tight">Celeritas (Seguidor Pro)</h3>
            <p class="text-sm font-mono text-titanium-400 mt-1">Turbina Aero Downforce • Processador STM32 ARM Cortex-M4 a 170 MHz</p>
          </div>
          <div class="flex flex-wrap items-center gap-3 font-mono text-xs">
            <div class="px-4 py-2.5 rounded bg-surface border border-surface-border text-left sm:text-right">
              <span class="text-[10px] text-titanium-400 uppercase block">Frequência de Cálculo</span>
              <span class="text-electric font-bold">170 MHz • FPU Integrada</span>
            </div>
            <div class="px-4 py-2.5 rounded bg-surface border border-surface-border text-left sm:text-right">
              <span class="text-[10px] text-titanium-400 uppercase block">Sensores de Pista</span>
              <span class="text-white font-bold">16 Sensores Calibrados</span>
            </div>
            <button onclick="openRobotModal('celeritas')" class="px-5 py-2.5 rounded bg-electric text-black font-mono font-bold uppercase tracking-wider hover:bg-white transition-all shadow-[0_0_20px_rgba(0,240,255,0.3)]">
              Ver Telemetria Completa →
            </button>
          </div>
        </div>

        <div class="grid grid-cols-1 lg:grid-cols-12 gap-8 items-center">
          <div class="lg:col-span-5 relative h-72 sm:h-80 rounded-xl overflow-hidden border border-surface-border bg-surface-raised agency-img-frame">
            <img src="assets/robos/celeritas.jpg" alt="Celeritas Seguidor de Linha" class="w-full h-full object-cover">
          </div>
          <div class="lg:col-span-7 grid grid-cols-1 sm:grid-cols-2 gap-4 text-xs font-mono">
            <div class="p-4 rounded-xl bg-surface/80 border border-surface-border">
              <div class="flex items-center gap-2 text-electric font-bold mb-2">
                <span class="w-2 h-2 rounded-full bg-electric"></span>
                <span>MODO MAPEAMENTO (FLASH)</span>
              </div>
              <p class="text-titanium-300 text-xs font-sans leading-relaxed">O robô realiza uma volta de reconhecimento registrando as seções de curva, retas e cruzamentos na memória não-volátil do STM32.</p>
            </div>
            <div class="p-4 rounded-xl bg-surface/80 border border-surface-border">
              <div class="flex items-center gap-2 text-primary font-bold mb-2">
                <span class="w-2 h-2 rounded-full bg-primary"></span>
                <span>CORRIDA CEGA PREVENTIVA</span>
              </div>
              <p class="text-titanium-300 text-xs font-sans leading-relaxed">Com o mapa memorizado, aplica aceleração máxima nas retas e antecipa a frenagem nas curvas antes mesmo de atingi-las.</p>
            </div>
            <div class="p-4 rounded-xl bg-surface/80 border border-surface-border">
              <div class="flex items-center gap-2 text-amber-400 font-bold mb-2">
                <span class="w-2 h-2 rounded-full bg-amber-400"></span>
                <span>SUCÇÃO POR VÁCUO (35.000 RPM)</span>
              </div>
              <p class="text-titanium-300 text-xs font-sans leading-relaxed">Turbina aerodinâmica que cola o chassi de fibra de carbono ao chão, impedindo o derrapamento lateral nas curvas.</p>
            </div>
            <div class="p-4 rounded-xl bg-surface/80 border border-surface-border">
              <div class="flex items-center gap-2 text-emerald-400 font-bold mb-2">
                <span class="w-2 h-2 rounded-full bg-emerald-400"></span>
                <span>CONTROLE PID FEEDFORWARD</span>
              </div>
              <p class="text-titanium-300 text-xs font-sans leading-relaxed">Loop de controle a mais de 1.000 Hz garantindo correção contínua e trajetória suave sem oscilações.</p>
            </div>
          </div>
        </div>
      </div>

      <!-- THE 22 PROJECTS CARDS GRID -->
      <div id="projects-grid" class="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-6">
{projects_grid_str}
      </div>

    </div>
  </section>'''

with open('index.html', 'r', encoding='utf-8') as f:
    html = f.read()

# Replace projects section
proj_pattern = re.compile(r'<!-- 03\. PROJETOS.*?</section>', re.DOTALL)
if proj_pattern.search(html):
    html = proj_pattern.sub(new_projects_section, html, count=1)
    print('Replaced projects section successfully')
else:
    print('Error: projects pattern not matched')

# Prepare robotData JSON for JS
robot_data_js = {}
for r in robots:
    robot_data_js[r['id']] = {
        'name': r['name'],
        'category': f"{r['category']} ({r['weight']})",
        'weapon': r['weapon'],
        'armor': r['armor'],
        'chassis': r['chassis'],
        'speed': r['topSpeed'],
        'victories': r.get('victories', 'Competições Nacionais'),
        'status': r.get('status', 'Ativo'),
        'desc': r['description'],
        'features': r['blueprintFeatures'],
        'image': r['image']
    }

robot_data_js_str = 'const robotData = ' + json.dumps(robot_data_js, indent=6, ensure_ascii=False) + ';'

js_replacement = f'''    // ROBOT MODAL & FILTERING DATA
    {robot_data_js_str}

    function filterProjects(group) {{
      const cards = document.querySelectorAll('.project-card');
      const pills = document.querySelectorAll('.filter-pill');
      
      pills.forEach(p => {{
        p.classList.remove('bg-primary', 'text-white', 'shadow-[0_0_15px_rgba(236,49,54,0.4)]');
        p.classList.add('text-titanium-400');
      }});

      const activeBtn = document.getElementById(`filter-btn-${{group}}`);
      if (activeBtn) {{
        activeBtn.classList.remove('text-titanium-400');
        activeBtn.classList.add('bg-primary', 'text-white', 'shadow-[0_0_15px_rgba(236,49,54,0.4)]');
      }}

      const featured = document.getElementById('featured-celeritas-blueprint');
      if (featured) {{
        if (group === 'combate') {{
          featured.style.display = 'none';
        }} else {{
          featured.style.display = 'block';
        }}
      }}

      cards.forEach(card => {{
        const cardGroup = card.getAttribute('data-group');
        if (group === 'all' || cardGroup === group) {{
          card.style.display = 'flex';
          card.style.opacity = '1';
        }} else {{
          card.style.display = 'none';
          card.style.opacity = '0';
        }}
      }});
    }}

    function openRobotModal(id) {{
      const r = robotData[id];
      if (!r) return;
      const content = document.getElementById('robot-modal-content');
      content.innerHTML = `
        <div class="flex flex-col sm:flex-row sm:items-center justify-between gap-3 mb-4">
          <span class="inline-flex px-3 py-1 rounded bg-primary/20 text-primary border border-primary/40 font-mono text-xs font-bold uppercase">
            ${{r.category}} • ${{r.status}}
          </span>
          <span class="text-xs font-mono text-emerald-400"> ${{r.victories}}</span>
        </div>
        
        <div class="relative h-64 sm:h-80 w-full rounded-xl overflow-hidden bg-surface-raised mb-6 border border-surface-border">
          <img src="${{r.image}}" alt="${{r.name}}" class="w-full h-full object-cover">
          <div class="absolute inset-0 bg-gradient-to-t from-surface via-transparent to-transparent"></div>
        </div>

        <h3 class="font-display font-black text-3xl sm:text-4xl text-white uppercase tracking-tight mb-2">${{r.name}}</h3>
        <p class="text-sm text-titanium-300 font-sans leading-relaxed mb-6">${{r.desc}}</p>
        
        <div class="grid grid-cols-1 sm:grid-cols-2 gap-3 pt-4 border-t border-surface-border mb-6 font-mono text-xs">
          <div class="p-3.5 rounded-lg bg-surface-raised border border-surface-border"><span class="text-[10px] text-titanium-500 uppercase block mb-1">Arma / Algoritmo</span><span class="text-white font-bold">${{r.weapon}}</span></div>
          <div class="p-3.5 rounded-lg bg-surface-raised border border-surface-border"><span class="text-[10px] text-titanium-500 uppercase block mb-1">Blindagem / Material</span><span class="text-electric font-bold">${{r.armor}}</span></div>
          <div class="p-3.5 rounded-lg bg-surface-raised border border-surface-border"><span class="text-[10px] text-titanium-500 uppercase block mb-1">Chassi / Estrutura</span><span class="text-titanium-200 font-bold">${{r.chassis}}</span></div>
          <div class="p-3.5 rounded-lg bg-surface-raised border border-surface-border"><span class="text-[10px] text-titanium-500 uppercase block mb-1">Velocidade Máxima</span><span class="text-amber-400 font-bold">${{r.speed}}</span></div>
        </div>
        
        <div>
          <h4 class="text-xs font-mono uppercase tracking-widest text-primary mb-3">Destaques Técnicos & Blueprint</h4>
          <div class="grid grid-cols-1 sm:grid-cols-2 gap-2 text-xs font-mono text-titanium-300">
            ${{r.features.map(f => `<div class="p-2.5 rounded bg-surface/50 border border-surface-border flex items-center gap-2"><span class="w-1.5 h-1.5 rounded-full bg-primary shrink-0"></span><span>${{f}}</span></div>`).join('')}}
          </div>
        </div>
      `;
      const modal = document.getElementById('robot-modal');
      modal.classList.remove('hidden');
      modal.classList.add('flex');
    }}'''

script_pattern = re.compile(r'// TAB SWITCHER.*?function openRobotModal\(id\) \{.*?modal\.classList\.add\(\'flex\'\);\s*\}', re.DOTALL)
if script_pattern.search(html):
    html = script_pattern.sub(js_replacement, html, count=1)
    print('Replaced script section successfully')
else:
    print('Error: script pattern not matched')

with open('index.html', 'w', encoding='utf-8') as f:
    f.write(html)

print('Updated index.html with all 22 projects!')
