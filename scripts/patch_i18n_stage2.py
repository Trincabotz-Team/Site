#!/usr/bin/env python3
# -*- coding: utf-8 -*-

with open('scripts/build_refined_site.py', 'r', encoding='utf-8') as f:
    content = f.read()

# 1. Update Head Pre-render script
old_head = """  <!-- PRE-RENDER THEME INITIALIZER (PREVINE FOUC · THEME_ENGINE_SPEC 4.1) -->
  <script>
    (function() {{
      try {{
        var t = localStorage.getItem('tb_theme') || 'dark';
        var d = document.documentElement;
        if (t === 'midnight') {{
          d.classList.add('dark', 'theme-dark', 'theme-midnight');
        }} else if (t === 'light') {{
          d.classList.remove('dark', 'theme-dark', 'theme-midnight');
          d.classList.add('theme-light');
        }} else {{
          d.classList.add('dark', 'theme-dark');
          d.classList.remove('theme-midnight', 'theme-light');
        }}
      }} catch(e) {{}}
    }})();
  </script>"""

new_head = """  <!-- PRE-RENDER THEME & LANGUAGE INITIALIZER (PREVINE FOUC · THEME_ENGINE_SPEC 4.1) -->
  <script>
    (function() {{
      try {{
        var t = localStorage.getItem('tb_theme') || 'dark';
        var d = document.documentElement;
        if (t === 'midnight') {{
          d.classList.add('dark', 'theme-dark', 'theme-midnight');
        }} else if (t === 'light') {{
          d.classList.remove('dark', 'theme-dark', 'theme-midnight');
          d.classList.add('theme-light');
        }} else {{
          d.classList.add('dark', 'theme-dark');
          d.classList.remove('theme-midnight', 'theme-light');
        }}

        var l = localStorage.getItem('tb_lang') || 'pt';
        if (l === 'en') d.setAttribute('lang', 'en');
        else if (l === 'es') d.setAttribute('lang', 'es');
        else d.setAttribute('lang', 'pt-BR');
      }} catch(e) {{}}
    }})();
  </script>"""

if old_head in content:
    content = content.replace(old_head, new_head)
    print("SUCCESS: Updated head pre-render script")
else:
    print("ERROR: old_head not found")

# 2. Update openRobotModal labels in JS
old_modal_render = """        <div class="grid grid-cols-1 sm:grid-cols-2 gap-3 pt-4 border-t border-surface-border mb-6 font-mono text-xs">
          <div class="p-3.5 rounded-lg bg-surface-raised border border-surface-border">
            <span class="text-[10px] text-titanium-500 uppercase block mb-1">Arma / Princípio</span>
            <span class="text-white font-medium">${{r.weapon}}</span>
          </div>
          <div class="p-3.5 rounded-lg bg-surface-raised border border-surface-border">
            <span class="text-[10px] text-titanium-500 uppercase block mb-1">Blindagem / Material</span>
            <span class="text-white font-medium">${{r.armor}}</span>
          </div>
          <div class="p-3.5 rounded-lg bg-surface-raised border border-surface-border">
            <span class="text-[10px] text-titanium-500 uppercase block mb-1">Chassi / Estrutura</span>
            <span class="text-titanium-200 font-medium">${{r.chassis}}</span>
          </div>
          <div class="p-3.5 rounded-lg bg-surface-raised border border-surface-border">
            <span class="text-[10px] text-titanium-500 uppercase block mb-1">Capacidade / Velocidade</span>
            <span class="text-white font-medium">${{r.speed}}</span>
          </div>
        </div>
        
        <div>
          <h4 class="text-xs font-mono uppercase tracking-widest text-titanium-400 mb-3">Especificações & Manufatura</h4>
          <div class="grid grid-cols-1 sm:grid-cols-2 gap-2 text-xs font-mono text-titanium-300">
            ${{r.features.map(f => `<div class="p-2.5 rounded bg-surface-raised border border-surface-border flex items-center gap-2"><span class="w-1.5 h-1.5 rounded-full bg-primary shrink-0"></span><span>${{f}}</span></div>`).join('')}}
          </div>
        </div>"""

new_modal_render = """        <div class="grid grid-cols-1 sm:grid-cols-2 gap-3 pt-4 border-t border-surface-border mb-6 font-mono text-xs">
          <div class="p-3.5 rounded-lg bg-surface-raised border border-surface-border">
            <span class="text-[10px] text-titanium-500 uppercase block mb-1">${{MODAL_I18N[currentAppLang].weapon}}</span>
            <span class="text-white font-medium">${{r.weapon}}</span>
          </div>
          <div class="p-3.5 rounded-lg bg-surface-raised border border-surface-border">
            <span class="text-[10px] text-titanium-500 uppercase block mb-1">${{MODAL_I18N[currentAppLang].armor}}</span>
            <span class="text-white font-medium">${{r.armor}}</span>
          </div>
          <div class="p-3.5 rounded-lg bg-surface-raised border border-surface-border">
            <span class="text-[10px] text-titanium-500 uppercase block mb-1">${{MODAL_I18N[currentAppLang].chassis}}</span>
            <span class="text-titanium-200 font-medium">${{r.chassis}}</span>
          </div>
          <div class="p-3.5 rounded-lg bg-surface-raised border border-surface-border">
            <span class="text-[10px] text-titanium-500 uppercase block mb-1">${{MODAL_I18N[currentAppLang].speed}}</span>
            <span class="text-white font-medium">${{r.speed}}</span>
          </div>
        </div>
        
        <div>
          <h4 class="text-xs font-mono uppercase tracking-widest text-titanium-400 mb-3">${{MODAL_I18N[currentAppLang].specs}}</h4>
          <div class="grid grid-cols-1 sm:grid-cols-2 gap-2 text-xs font-mono text-titanium-300">
            ${{r.features.map(f => `<div class="p-2.5 rounded bg-surface-raised border border-surface-border flex items-center gap-2"><span class="w-1.5 h-1.5 rounded-full bg-primary shrink-0"></span><span>${{f}}</span></div>`).join('')}}
          </div>
        </div>"""

if old_modal_render in content:
    content = content.replace(old_modal_render, new_modal_render)
    print("SUCCESS: Updated openRobotModal labels")
else:
    print("ERROR: old_modal_render not found")

# 3. Inject I18N Engine after initThemeEngine
old_theme_engine = """    (function initThemeEngine() {{
      let saved = 'dark';
      try {{
        saved = localStorage.getItem('tb_theme') || 'dark';
      }} catch(e) {{}}
      applyAppTheme(saved, false);
    }})();"""

new_theme_engine_with_i18n = """    (function initThemeEngine() {{
      let saved = 'dark';
      try {{
        saved = localStorage.getItem('tb_theme') || 'dark';
      }} catch(e) {{}}
      applyAppTheme(saved, false);
    }})();

    // ==========================================
    // TRILINGUAL TRANSLATION ENGINE (PT, EN, ES)
    // Instantaneous client-side SPA translation with ZERO EMOJIS
    // ==========================================
    const APP_LANGUAGES = ['pt', 'en', 'es'];
    const LANG_CODES = {{ pt: 'PT', en: 'EN', es: 'ES' }};
    const LANG_HTML = {{ pt: 'pt-BR', en: 'en', es: 'es' }};
    const LANG_TITLES = {{
      pt: 'Idioma: Português (Clique para alternar)',
      en: 'Language: English (Click to toggle)',
      es: 'Idioma: Español (Haga clic para cambiar)'
    }};

    let currentAppLang = 'pt';

    const MODAL_I18N = {{
      pt: {{
        weapon: 'Arma / Princípio',
        armor: 'Blindagem / Material',
        chassis: 'Chassi / Estrutura',
        speed: 'Capacidade / Velocidade',
        specs: 'Especificações & Manufatura'
      }},
      en: {{
        weapon: 'Weapon / Principle',
        armor: 'Armor / Material',
        chassis: 'Chassis / Structure',
        speed: 'Capacity / Top Speed',
        specs: 'Specifications & Manufacturing'
      }},
      es: {{
        weapon: 'Arma / Principio',
        armor: 'Blindaje / Material',
        chassis: 'Chasis / Estructura',
        speed: 'Capacidad / Velocidad',
        specs: 'Especificaciones & Manufactura'
      }}
    }};

    const I18N = {{
      pt: {{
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
      }},
      en: {{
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
      }},
      es: {{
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
        footer_rights: '© 2026 Equipo Trincabotz CEFET-MG. Todos os direitos reservados.',
        footer_back_top: 'Volver Arriba',
        dock_home: 'Inicio',
        dock_about: 'Acerca',
        dock_robots: 'Robots',
        dock_actions: 'Eventos',
        dock_support: 'Alianzas'
      }}
    }};

    function applyAppLang(lang, save) {{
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
      elements.forEach(el => {{
        const key = el.getAttribute('data-i18n');
        if (dict[key]) {{
          el.textContent = dict[key];
        }}
      }});

      // Translate all [data-i18n-ph] input placeholders
      const phElements = document.querySelectorAll('[data-i18n-ph]');
      phElements.forEach(el => {{
        const key = el.getAttribute('data-i18n-ph');
        if (dict[key]) {{
          el.setAttribute('placeholder', dict[key]);
        }}
      }});

      if (save) {{
        try {{
          localStorage.setItem('tb_lang', lang);
        }} catch(e) {{}}
      }}
    }}

    function cycleAppLang() {{
      const idx = APP_LANGUAGES.indexOf(currentAppLang);
      const nextLang = APP_LANGUAGES[(idx + 1) % APP_LANGUAGES.length];
      applyAppLang(nextLang, true);
    }}

    (function initLangEngine() {{
      let saved = 'pt';
      try {{
        saved = localStorage.getItem('tb_lang') || 'pt';
      }} catch(e) {{}}
      applyAppLang(saved, false);
    }})();"""

if old_theme_engine in content:
    content = content.replace(old_theme_engine, new_theme_engine_with_i18n)
    print("SUCCESS: Injected I18N Engine into build_refined_site.py")
else:
    print("ERROR: old_theme_engine not found")

with open('scripts/build_refined_site.py', 'w', encoding='utf-8') as f:
    f.write(content)
