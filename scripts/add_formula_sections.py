import re

with open('scripts/build_refined_site.py', 'r', encoding='utf-8') as f:
    c = f.read()

# 1. Definir os novos blocos para o Hero / Página Inicial
hero_formula_sections = '''
    <!-- ========================================================= -->
    <!-- 1. NOSSOS PRINCÍPIOS (MISSÃO, VISÃO E VALORES)            -->
    <!-- ========================================================= -->
    <div class="max-w-7xl mx-auto w-full border-t border-surface-border mt-20 pt-16">
      <div class="text-center mb-14">
        <span class="text-xs font-mono font-bold tracking-[0.25em] text-primary uppercase block mb-2" data-i18n="hero_principles_eyebrow">
          DIRETRIZES FUNDAMENTAIS · DESDE 2004
        </span>
        <h2 class="font-display font-black text-3xl sm:text-5xl text-white uppercase tracking-tight mb-4" data-i18n="hero_principles_title">
          NOSSOS PRINCÍPIOS
        </h2>
        <div class="w-24 h-1 bg-primary mx-auto rounded-full"></div>
      </div>

      <div class="max-w-5xl mx-auto">
        <div class="rounded-2xl bg-surface border border-surface-border overflow-hidden shadow-2xl flex flex-col lg:flex-row">
          
          <!-- TABS LATERAL / SUPERIOR -->
          <div class="flex lg:flex-col bg-surface-raised border-b lg:border-b-0 lg:border-r border-surface-border p-2 sm:p-3 gap-1.5 shrink-0">
            <button 
              type="button" 
              onclick="switchPrincipioTab('missao')" 
              id="tab-btn-missao" 
              class="principio-tab-btn px-6 py-4 rounded-xl font-display font-bold text-xs sm:text-sm uppercase tracking-wider text-left transition-all active-principio-tab"
            >
              <div class="flex items-center gap-3">
                <span class="tab-indicator w-2 h-2 rounded-full bg-primary"></span>
                <span data-i18n="principle_tab_mission">Missão</span>
              </div>
            </button>
            <button 
              type="button" 
              onclick="switchPrincipioTab('visao')" 
              id="tab-btn-visao" 
              class="principio-tab-btn px-6 py-4 rounded-xl font-display font-bold text-xs sm:text-sm uppercase tracking-wider text-left transition-all text-titanium-400 hover:text-white"
            >
              <div class="flex items-center gap-3">
                <span class="tab-indicator w-2 h-2 rounded-full bg-transparent"></span>
                <span data-i18n="principle_tab_vision">Visão</span>
              </div>
            </button>
            <button 
              type="button" 
              onclick="switchPrincipioTab('valores')" 
              id="tab-btn-valores" 
              class="principio-tab-btn px-6 py-4 rounded-xl font-display font-bold text-xs sm:text-sm uppercase tracking-wider text-left transition-all text-titanium-400 hover:text-white"
            >
              <div class="flex items-center gap-3">
                <span class="tab-indicator w-2 h-2 rounded-full bg-transparent"></span>
                <span data-i18n="principle_tab_values">Valores</span>
              </div>
            </button>
          </div>

          <!-- CONTEÚDO DOS PRINCÍPIOS -->
          <div class="flex-1 p-8 sm:p-12 relative min-h-[280px] flex items-center">
            
            <!-- PAINEL MISSÃO -->
            <div id="panel-principio-missao" class="principio-panel w-full space-y-4">
              <div class="flex items-center gap-4 mb-3">
                <div class="w-12 h-12 rounded-xl bg-primary/10 border border-primary/20 flex items-center justify-center text-primary shrink-0">
                  <svg width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><circle cx="12" cy="12" r="10"/><circle cx="12" cy="12" r="6"/><circle cx="12" cy="12" r="2"/></svg>
                </div>
                <div>
                  <span class="text-[10px] font-mono uppercase tracking-widest text-primary font-bold block" data-i18n="mission_subtitle">Propósito Central</span>
                  <h3 class="font-display font-bold text-2xl text-white" data-i18n="mission_title">Nossa Missão</h3>
                </div>
              </div>
              <p class="text-sm sm:text-base text-titanium-300 font-sans leading-relaxed" data-i18n="mission_desc">
                Aprimorar constantemente o conhecimento técnico e prático de nossos membros, desenvolvendo soluções inovadoras em robótica de combate e modalidades autônomas. Promover a integração multidisciplinar entre estudantes, corpo docente e indústria, contribuindo diretamente para a formação de engenheiros de excelência na UFCI-MG (antigo CEFET-MG).
              </p>
            </div>

            <!-- PAINEL VISÃO -->
            <div id="panel-principio-visao" class="principio-panel w-full space-y-4 hidden">
              <div class="flex items-center gap-4 mb-3">
                <div class="w-12 h-12 rounded-xl bg-primary/10 border border-primary/20 flex items-center justify-center text-primary shrink-0">
                  <svg width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M2 12s3-7 10-7 10 7 10 7-3 7-10 7-10-7-10-7Z"/><circle cx="12" cy="12" r="3"/></svg>
                </div>
                <div>
                  <span class="text-[10px] font-mono uppercase tracking-widest text-primary font-bold block" data-i18n="vision_subtitle">Direção e Futuro</span>
                  <h3 class="font-display font-bold text-2xl text-white" data-i18n="vision_title">Nossa Visão</h3>
                </div>
              </div>
              <p class="text-sm sm:text-base text-titanium-300 font-sans leading-relaxed" data-i18n="vision_desc">
                Consolidar-se como a principal referência nacional e internacional em engenharia robótica aplicada e competições tecnológicas, destacando-se pelo pioneirismo de projeto, confiabilidade mecânica e potência eletrônica, mantendo o legado de hegemonia em grandes arenas mundiais.
              </p>
            </div>

            <!-- PAINEL VALORES -->
            <div id="panel-principio-valores" class="principio-panel w-full space-y-4 hidden">
              <div class="flex items-center gap-4 mb-4">
                <div class="w-12 h-12 rounded-xl bg-primary/10 border border-primary/20 flex items-center justify-center text-primary shrink-0">
                  <svg width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M12 2l3.09 6.26L22 9.27l-5 4.87 1.18 6.88L12 17.77l-6.18 3.25L7 14.14 2 9.27l6.91-1.01L12 2z"/></svg>
                </div>
                <div>
                  <span class="text-[10px] font-mono uppercase tracking-widest text-primary font-bold block" data-i18n="values_subtitle">Cultura Operacional</span>
                  <h3 class="font-display font-bold text-2xl text-white" data-i18n="values_title">Nossos Valores</h3>
                </div>
              </div>
              <div class="grid grid-cols-1 sm:grid-cols-2 gap-3 text-xs sm:text-sm font-sans text-titanium-200">
                <div class="p-3 rounded-lg bg-surface-raised border border-surface-border flex items-center gap-3">
                  <span class="w-2 h-2 rounded-full bg-primary shrink-0"></span>
                  <span data-i18n="value_1">Estar constantemente aprendendo e inovando</span>
                </div>
                <div class="p-3 rounded-lg bg-surface-raised border border-surface-border flex items-center gap-3">
                  <span class="w-2 h-2 rounded-full bg-primary shrink-0"></span>
                  <span data-i18n="value_2">Qualificar e capacitar intensivamente os membros</span>
                </div>
                <div class="p-3 rounded-lg bg-surface-raised border border-surface-border flex items-center gap-3">
                  <span class="w-2 h-2 rounded-full bg-primary shrink-0"></span>
                  <span data-i18n="value_3">Incentivar o trabalho em equipe e sinergia de bancada</span>
                </div>
                <div class="p-3 rounded-lg bg-surface-raised border border-surface-border flex items-center gap-3">
                  <span class="w-2 h-2 rounded-full bg-primary shrink-0"></span>
                  <span data-i18n="value_4">Diálogo transparente, ético e respeito mútuo</span>
                </div>
                <div class="p-3 rounded-lg bg-surface-raised border border-surface-border flex items-center gap-3 sm:col-span-2">
                  <span class="w-2 h-2 rounded-full bg-primary shrink-0"></span>
                  <span data-i18n="value_5">Paixão pelo esporte, disciplina técnica e segurança inegociável</span>
                </div>
              </div>
            </div>

          </div>

        </div>
      </div>
    </div>

    <!-- ========================================================= -->
    <!-- 2. NOSSAS DIVISÕES                                        -->
    <!-- ========================================================= -->
    <div class="max-w-7xl mx-auto w-full border-t border-surface-border mt-20 pt-16">
      <div class="text-center mb-14">
        <span class="text-xs font-mono font-bold tracking-[0.25em] text-primary uppercase block mb-2" data-i18n="hero_divisions_eyebrow">
          ESTRUTURA OPERACIONAL · ESPECIALIZAÇÃO TÉCNICA
        </span>
        <h2 class="font-display font-black text-3xl sm:text-5xl text-white uppercase tracking-tight mb-4" data-i18n="hero_divisions_title">
          NOSSAS DIVISÕES
        </h2>
        <div class="w-24 h-1 bg-primary mx-auto rounded-full mb-6"></div>
        <p class="text-sm sm:text-base text-titanium-300 font-sans max-w-3xl mx-auto" data-i18n="hero_divisions_desc">
          Nossa equipe é organizada em áreas especializadas e sinérgicas, cada uma focada em etapas críticas para o projeto, manufatura e vitória dos protótipos em arena:
        </p>
      </div>

      <div class="grid grid-cols-1 md:grid-cols-3 gap-6">
        
        <!-- DIVISÃO 1: MECÂNICA -->
        <div class="group p-8 rounded-2xl bg-surface border border-surface-border hover:border-primary/50 transition-all duration-300 hover:-translate-y-1.5 flex flex-col justify-between">
          <div>
            <div class="w-14 h-14 rounded-2xl bg-blue-500/15 border border-blue-500/30 flex items-center justify-center text-blue-400 mb-6 group-hover:scale-105 transition-transform">
              <svg width="28" height="28" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M14.7 6.3a1 1 0 0 0 0 1.4l1.6 1.6a1 1 0 0 0 1.4 0l3.106-3.105c.32-.322.863-.22.983.218a6 6 0 0 1-8.259 7.057l-7.91 7.91a1 1 0 0 1-2.999-3l7.91-7.91a6 6 0 0 1 7.057-8.259c.438.12.54.662.219.984z"/></svg>
            </div>
            <h3 class="font-display font-bold text-2xl text-white mb-2" data-i18n="div_mec_title">Mecânica</h3>
            <p class="text-xs font-mono text-primary font-medium uppercase mb-4" data-i18n="div_mec_sub">CAD, FEA &amp; Manufatura Balística</p>
            <p class="text-xs sm:text-sm text-titanium-300 font-sans leading-relaxed mb-6" data-i18n="div_mec_desc">
              Modelagem 3D, simulação de impacto em elementos finitos, usinagem CNC, conformação de aços de alta dureza (Hardox 500) e ligas aeroespaciais de titânio e alumínio.
            </p>
          </div>
          <div class="flex flex-wrap gap-2 pt-4 border-t border-surface-border/70">
            <span class="px-2.5 py-1 rounded-full bg-surface-raised border border-surface-border text-[11px] font-mono text-titanium-300">SolidWorks</span>
            <span class="px-2.5 py-1 rounded-full bg-surface-raised border border-surface-border text-[11px] font-mono text-titanium-300">FEA Ansys</span>
            <span class="px-2.5 py-1 rounded-full bg-surface-raised border border-surface-border text-[11px] font-mono text-titanium-300">Usinagem CNC</span>
            <span class="px-2.5 py-1 rounded-full bg-surface-raised border border-surface-border text-[11px] font-mono text-titanium-300">Hardox 500</span>
          </div>
        </div>

        <!-- DIVISÃO 2: ELETRÔNICA -->
        <div class="group p-8 rounded-2xl bg-surface border border-surface-border hover:border-primary/50 transition-all duration-300 hover:-translate-y-1.5 flex flex-col justify-between">
          <div>
            <div class="w-14 h-14 rounded-2xl bg-emerald-500/15 border border-emerald-500/30 flex items-center justify-center text-emerald-400 mb-6 group-hover:scale-105 transition-transform">
              <svg width="28" height="28" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M4 14a1 1 0 0 1-.78-1.63l9.9-10.2a.5.5 0 0 1 .86.46l-1.92 6.02A1 1 0 0 0 13 10h7a1 1 0 0 1 .78 1.63l-9.9 10.2a.5.5 0 0 1-.86-.46l1.92-6.02A1 1 0 0 0 11 14z"/></svg>
            </div>
            <h3 class="font-display font-bold text-2xl text-white mb-2" data-i18n="div_elec_title">Eletrônica</h3>
            <p class="text-xs font-mono text-primary font-medium uppercase mb-4" data-i18n="div_elec_sub">PCBs, Firmware &amp; Potência</p>
            <p class="text-xs sm:text-sm text-titanium-300 font-sans leading-relaxed mb-6" data-i18n="div_elec_desc">
              Desenvolvimento de placas de circuito impresso (PCBs), dimensionamento de pontes H e controladores brushless de alta amperagem, firmware em C/C++ e gerenciamento seguro de baterias LiPo.
            </p>
          </div>
          <div class="flex flex-wrap gap-2 pt-4 border-t border-surface-border/70">
            <span class="px-2.5 py-1 rounded-full bg-surface-raised border border-surface-border text-[11px] font-mono text-titanium-300">Altium Designer</span>
            <span class="px-2.5 py-1 rounded-full bg-surface-raised border border-surface-border text-[11px] font-mono text-titanium-300">STM32 / C++</span>
            <span class="px-2.5 py-1 rounded-full bg-surface-raised border border-surface-border text-[11px] font-mono text-titanium-300">ESCs &amp; Pontes H</span>
            <span class="px-2.5 py-1 rounded-full bg-surface-raised border border-surface-border text-[11px] font-mono text-titanium-300">LiPo Safety</span>
          </div>
        </div>

        <!-- DIVISÃO 3: GESTÃO & MÍDIA -->
        <div class="group p-8 rounded-2xl bg-surface border border-surface-border hover:border-primary/50 transition-all duration-300 hover:-translate-y-1.5 flex flex-col justify-between">
          <div>
            <div class="w-14 h-14 rounded-2xl bg-red-500/15 border border-red-500/30 flex items-center justify-center text-primary mb-6 group-hover:scale-105 transition-transform">
              <svg width="28" height="28" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M10 14.66v1.626a2 2 0 0 1-.976 1.696A5 5 0 0 0 7 21.978"/><path d="M14 14.66v1.626a2 2 0 0 0 .976 1.696A5 5 0 0 1 17 21.978"/><path d="M18 9h1.5a1 1 0 0 0 0-5H18"/><path d="M4 22h16"/><path d="M6 9a6 6 0 0 0 12 0V3a1 1 0 0 0-1-1H7a1 1 0 0 0-1 1z"/><path d="M6 9H4.5a1 1 0 0 1 0-5H6"/></svg>
            </div>
            <h3 class="font-display font-bold text-2xl text-white mb-2" data-i18n="div_gest_title">Gestão &amp; Mídia</h3>
            <p class="text-xs font-mono text-primary font-medium uppercase mb-4" data-i18n="div_gest_sub">Parcerias, Marketing &amp; Operações</p>
            <p class="text-xs sm:text-sm text-titanium-300 font-sans leading-relaxed mb-6" data-i18n="div_gest_desc">
              Captação e relacionamento com empresas patrocinadoras, gestão de orçamento, logística de expedições nacionais e internacionais, cobertura audiovisual e identidade de marca.
            </p>
          </div>
          <div class="flex flex-wrap gap-2 pt-4 border-t border-surface-border/70">
            <span class="px-2.5 py-1 rounded-full bg-surface-raised border border-surface-border text-[11px] font-mono text-titanium-300">Patrocínios</span>
            <span class="px-2.5 py-1 rounded-full bg-surface-raised border border-surface-border text-[11px] font-mono text-titanium-300">Design &amp; Vídeo</span>
            <span class="px-2.5 py-1 rounded-full bg-surface-raised border border-surface-border text-[11px] font-mono text-titanium-300">Logística de Torneio</span>
            <span class="px-2.5 py-1 rounded-full bg-surface-raised border border-surface-border text-[11px] font-mono text-titanium-300">Financeiro</span>
          </div>
        </div>

      </div>
    </div>

    <!-- ========================================================= -->
    <!-- 3. PROJETOS (DESTAQUE COM 3 EXEMPLOS DE ROBÔS CAMPEÕES)    -->
    <!-- ========================================================= -->
    <div class="max-w-7xl mx-auto w-full border-t border-surface-border mt-20 pt-16">
      <div class="text-center mb-14">
        <span class="text-xs font-mono font-bold tracking-[0.25em] text-primary uppercase block mb-2" data-i18n="hero_projects_eyebrow">
          PROTÓTIPOS EM COMBATE · ENGENHARIA DE PONTA
        </span>
        <h2 class="font-display font-black text-3xl sm:text-5xl text-white uppercase tracking-tight mb-4" data-i18n="hero_projects_title">
          PROJETOS EM DESTAQUE
        </h2>
        <div class="w-24 h-1 bg-primary mx-auto rounded-full mb-6"></div>
        <p class="text-sm sm:text-base text-titanium-300 font-sans max-w-3xl mx-auto" data-i18n="hero_projects_desc">
          Conheça três das nossas máquinas consagradas em arena, construídas para resistir a impactos de alta energia e alcançar o topo do pódio:
        </p>
      </div>

      <div class="grid grid-cols-1 md:grid-cols-3 gap-8">
        
        <!-- PROJETO 1: CÁRAGOR -->
        <div class="group rounded-2xl bg-surface border border-surface-border overflow-hidden hover:border-primary/50 transition-all duration-300 flex flex-col justify-between shadow-xl">
          <div class="relative aspect-video w-full overflow-hidden bg-surface-raised">
            <img 
              src="assets/robos/caragor.jpg" 
              alt="Robô Cáragor" 
              class="w-full h-full object-cover group-hover:scale-105 transition-transform duration-500"
            >
            <div class="absolute inset-0 bg-gradient-to-t from-background/90 via-transparent to-transparent"></div>
            <span class="absolute top-3 right-3 px-3 py-1 rounded-full bg-primary/90 backdrop-blur-md text-white font-mono text-[10px] uppercase tracking-wider font-bold">
              Lightweight · 27,2 kg
            </span>
          </div>
          <div class="p-6 flex-1 flex flex-col justify-between">
            <div>
              <div class="text-[10px] font-mono uppercase tracking-wider text-amber-400 font-bold mb-1">
                Campeão Nacional · CPBR17
              </div>
              <h3 class="font-display font-bold text-2xl text-white mb-2">Cáragor</h3>
              <p class="text-xs sm:text-sm text-titanium-300 font-sans leading-relaxed mb-4">
                Nosso temido robô de tambor vertical (Vertical Spinner). Chassi monobloco usinado em alumínio 7075-T6 e arma em Hardox 500, atingindo 9.000 RPM com energia cinética devastadora.
              </p>
            </div>
            <div class="pt-4 border-t border-surface-border flex items-center justify-between">
              <span class="text-xs font-mono text-titanium-400">Tambor Vertical</span>
              <a href="#projetos" onclick="switchView('projetos');" class="text-xs font-mono font-bold text-primary hover:text-white inline-flex items-center gap-1 transition-colors">
                Ver detalhes ↗
              </a>
            </div>
          </div>
        </div>

        <!-- PROJETO 2: ASTÉRION -->
        <div class="group rounded-2xl bg-surface border border-surface-border overflow-hidden hover:border-primary/50 transition-all duration-300 flex flex-col justify-between shadow-xl">
          <div class="relative aspect-video w-full overflow-hidden bg-surface-raised">
            <img 
              src="assets/robos/asterion.jpg" 
              alt="Robô Astérion" 
              class="w-full h-full object-cover group-hover:scale-105 transition-transform duration-500"
            >
            <div class="absolute inset-0 bg-gradient-to-t from-background/90 via-transparent to-transparent"></div>
            <span class="absolute top-3 right-3 px-3 py-1 rounded-full bg-primary/90 backdrop-blur-md text-white font-mono text-[10px] uppercase tracking-wider font-bold">
              Lightweight · 27,2 kg
            </span>
          </div>
          <div class="p-6 flex-1 flex flex-col justify-between">
            <div>
              <div class="text-[10px] font-mono uppercase tracking-wider text-slate-300 font-bold mb-1">
                Vice-Campeão · CPBR17
              </div>
              <h3 class="font-display font-bold text-2xl text-white mb-2">Astérion</h3>
              <p class="text-xs sm:text-sm text-titanium-300 font-sans leading-relaxed mb-4">
                Pioneiro no combate de disco vertical, construído para troca rápida de componentes em menos de 15 minutos e blindagem lateral em UHMW de alta absorção contra impactos diretos.
              </p>
            </div>
            <div class="pt-4 border-t border-surface-border flex items-center justify-between">
              <span class="text-xs font-mono text-titanium-400">Disco Vertical</span>
              <a href="#projetos" onclick="switchView('projetos');" class="text-xs font-mono font-bold text-primary hover:text-white inline-flex items-center gap-1 transition-colors">
                Ver detalhes ↗
              </a>
            </div>
          </div>
        </div>

        <!-- PROJETO 3: ORTHUS -->
        <div class="group rounded-2xl bg-surface border border-surface-border overflow-hidden hover:border-primary/50 transition-all duration-300 flex flex-col justify-between shadow-xl">
          <div class="relative aspect-video w-full overflow-hidden bg-surface-raised">
            <img 
              src="assets/robos/orthus.jpg" 
              alt="Robô Orthus" 
              class="w-full h-full object-cover group-hover:scale-105 transition-transform duration-500"
            >
            <div class="absolute inset-0 bg-gradient-to-t from-background/90 via-transparent to-transparent"></div>
            <span class="absolute top-3 right-3 px-3 py-1 rounded-full bg-primary/90 backdrop-blur-md text-white font-mono text-[10px] uppercase tracking-wider font-bold">
              Featherweight · 13,6 kg
            </span>
          </div>
          <div class="p-6 flex-1 flex flex-col justify-between">
            <div>
              <div class="text-[10px] font-mono uppercase tracking-wider text-amber-400 font-bold mb-1">
                Multi-Pódio Nacional
              </div>
              <h3 class="font-display font-bold text-2xl text-white mb-2">Orthus</h3>
              <p class="text-xs sm:text-sm text-titanium-300 font-sans leading-relaxed mb-4">
                Horizontal Spinner altamente ágil e agressivo. Lâmina balanceada cortando a 220 km/h, trem de engrenagens reforçado e controle de tração milimétrico para combate corpo-a-corpo.
              </p>
            </div>
            <div class="pt-4 border-t border-surface-border flex items-center justify-between">
              <span class="text-xs font-mono text-titanium-400">Barra Horizontal</span>
              <a href="#projetos" onclick="switchView('projetos');" class="text-xs font-mono font-bold text-primary hover:text-white inline-flex items-center gap-1 transition-colors">
                Ver detalhes ↗
              </a>
            </div>
          </div>
        </div>

      </div>

      <div class="text-center mt-10">
        <a href="#projetos" onclick="switchView('projetos');" class="touch-target agency-btn inline-flex items-center gap-2 px-8 py-3.5 rounded-xl bg-surface-raised hover:bg-surface border border-surface-border text-white font-mono text-xs uppercase tracking-wider font-semibold transition-all">
          <span>Explorar Todos os Robôs da Equipe</span>
          <span>{SVG_ARROW_RIGHT}</span>
        </a>
      </div>
    </div>

    <!-- ========================================================= -->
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
    </div>
'''

# 2. Localizar onde inserir dentro de section #hero
# Inserir antes de </section> que encerra #hero
target_hero_end = '    </div>\n  </section>\n\n  <!-- 02. SOBRE NÓS'
target_hero_end_alt = '  </section>\n\n  <!-- 02. SOBRE NÓS'

if target_hero_end in c:
    c = c.replace(target_hero_end, hero_formula_sections + '\n    </div>\n  </section>\n\n  <!-- 02. SOBRE NÓS')
    print('Inserted hero formula sections before hero end.')
elif target_hero_end_alt in c:
    c = c.replace(target_hero_end_alt, hero_formula_sections + '\n  </section>\n\n  <!-- 02. SOBRE NÓS')
    print('Inserted hero formula sections before hero end (alt).')
else:
    print('Error: Could not locate hero section end!')
    exit(1)

# 3. Adicionar CSS específico para as tabs dos Princípios
principles_css = '''
    /* TABS DE PRINCÍPIOS (ESTILO FÓRMULA CEFAST / TRINCABOTZ) */
    .principio-tab-btn {
      color: #94A3B8;
      border: 1px solid transparent;
    }
    .principio-tab-btn:hover {
      color: #FFFFFF;
      background-color: rgba(255, 255, 255, 0.04);
    }
    .principio-tab-btn.active-principio-tab {
      background-color: var(--color-primary) !important;
      color: #FFFFFF !important;
      border-color: var(--color-primary) !important;
      box-shadow: 0 4px 16px rgba(236, 49, 54, 0.35);
    }
    .principio-tab-btn.active-principio-tab .tab-indicator {
      background-color: #FFFFFF !important;
    }
    body.theme-light .principio-tab-btn {
      color: #64748B;
    }
    body.theme-light .principio-tab-btn:hover {
      color: #0F172A;
      background-color: rgba(15, 23, 42, 0.04);
    }
    body.theme-light .principio-tab-btn.active-principio-tab {
      background-color: var(--color-primary) !important;
      color: #FFFFFF !important;
    }
'''

# Inserir no CSS
target_css_insert = '    /* CONQUISTAS & IMPACTO CARDS (SECAO APOIADORES) */'
if target_css_insert in c:
    c = c.replace(target_css_insert, principles_css + '\n' + target_css_insert)
    print('Inserted principles CSS successfully.')
else:
    print('Warning: target_css_insert not found, appending before </style>')
    c = c.replace('  </style>\n</head>', principles_css + '\n  </style>\n</head>')

# 4. Adicionar função JS para alternar as abas dos Princípios
principles_js = '''
    // ==========================================
    // SWITCH PRINCÍPIOS TABS (MISSÃO, VISÃO, VALORES)
    // ==========================================
    window.switchPrincipioTab = function(tabName) {
      const tabs = ['missao', 'visao', 'valores'];
      tabs.forEach(t => {
        const btn = document.getElementById('tab-btn-' + t);
        const panel = document.getElementById('panel-principio-' + t);
        if (btn && panel) {
          if (t === tabName) {
            btn.classList.add('active-principio-tab');
            btn.classList.remove('text-titanium-400');
            panel.classList.remove('hidden');
          } else {
            btn.classList.remove('active-principio-tab');
            btn.classList.add('text-titanium-400');
            panel.classList.add('hidden');
          }
        }
      });
    };
'''

target_js_insert = '    // ==========================================\n    // SPA VIEW ROUTER (ZERO-RELOAD MULTI-PAGE)'
if target_js_insert in c:
    c = c.replace(target_js_insert, principles_js + '\n' + target_js_insert)
    print('Inserted principles JS function successfully.')
else:
    print('Warning: target_js_insert not found!')

# 5. Adicionar chaves de tradução
pt_anchor = "        about_areas_desc:"
pt_trans = """        hero_principles_eyebrow: 'DIRETRIZES FUNDAMENTAIS · DESDE 2004',
        hero_principles_title: 'NOSSOS PRINCÍPIOS',
        principle_tab_mission: 'Missão',
        principle_tab_vision: 'Visão',
        principle_tab_values: 'Valores',
        mission_subtitle: 'Propósito Central',
        mission_title: 'Nossa Missão',
        mission_desc: 'Aprimorar constantemente o conhecimento técnico e prático de nossos membros, desenvolvendo soluções inovadoras em robótica de combate e modalidades autônomas. Promover a integração multidisciplinar entre estudantes, corpo docente e indústria, contribuindo diretamente para a formação de engenheiros de excelência na UFCI-MG (antigo CEFET-MG).',
        vision_subtitle: 'Direção e Futuro',
        vision_title: 'Nossa Visão',
        vision_desc: 'Consolidar-se como a principal referência nacional e internacional em engenharia robótica aplicada e competições tecnológicas, destacando-se pelo pioneirismo de projeto, confiabilidade mecânica e potência eletrônica, mantendo o legado de hegemonia em grandes arenas mundiais.',
        values_subtitle: 'Cultura Operacional',
        values_title: 'Nossos Valores',
        value_1: 'Estar constantemente aprendendo e inovando',
        value_2: 'Qualificar e capacitar intensivamente os membros',
        value_3: 'Incentivar o trabalho em equipe e sinergia de bancada',
        value_4: 'Diálogo transparente, ético e respeito mútuo',
        value_5: 'Paixão pelo esporte, disciplina técnica e segurança inegociável',
        hero_divisions_eyebrow: 'ESTRUTURA OPERACIONAL · ESPECIALIZAÇÃO TÉCNICA',
        hero_divisions_title: 'NOSSAS DIVISÕES',
        hero_divisions_desc: 'Nossa equipe é organizada em áreas especializadas e sinérgicas, cada uma focada em etapas críticas para o projeto, manufatura e vitória dos protótipos em arena:',
        div_mec_title: 'Mecânica',
        div_mec_sub: 'CAD, FEA & Manufatura Balística',
        div_mec_desc: 'Modelagem 3D, simulação de impacto em elementos finitos, usinagem CNC, conformação de aços de alta dureza (Hardox 500) e ligas aeroespaciais de titânio e alumínio.',
        div_elec_title: 'Eletrônica',
        div_elec_sub: 'PCBs, Firmware & Potência',
        div_elec_desc: 'Desenvolvimento de placas de circuito impresso (PCBs), dimensionamento de pontes H e controladores brushless de alta amperagem, firmware em C/C++ e gerenciamento seguro de baterias LiPo.',
        div_gest_title: 'Gestão & Mídia',
        div_gest_sub: 'Parcerias, Marketing & Operações',
        div_gest_desc: 'Captação e relacionamento com empresas patrocinadoras, gestão de orçamento, logística de expedições nacionais e internacionais, cobertura audiovisual e identidade de marca.',
        hero_projects_eyebrow: 'PROTÓTIPOS EM COMBATE · ENGENHARIA DE PONTA',
        hero_projects_title: 'PROJETOS EM DESTAQUE',
        hero_projects_desc: 'Conheça três das nossas máquinas consagradas em arena, construídas para resistir a impactos de alta energia e alcançar o topo do pódio:',
        hero_journey_eyebrow: 'CONEXÃO & PARCERIAS ESTRATÉGICAS',
        hero_journey_title: 'Faça Parte da Nossa Jornada',
        hero_journey_desc: 'Junte-se aos nossos apoiadores e impulsione a robótica competitiva e a inovação tecnológica da UFCI-MG (antigo CEFET-MG). Juntos, formamos novos talentos de engenharia e levamos a tecnologia brasileira ao topo do mundo.',
        hero_journey_btn_sponsors: 'Ver Apoiadores & Cotas',
        hero_journey_btn_contact: 'Fale Conosco',
        """

if pt_anchor in c:
    c = c.replace(pt_anchor, pt_trans + pt_anchor)
    print('Translations added successfully.')

with open('scripts/build_refined_site.py', 'w', encoding='utf-8') as f:
    f.write(c)

print('Build script updated successfully with Formula CEFAST sections!')
