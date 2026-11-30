import re

with open('scripts/build_refined_site.py', 'r', encoding='utf-8') as f:
    c = f.read()

# 1. Update Navigation Links in Header
c = c.replace(
    '<a href="#equipe" class="touch-target px-3 py-2 text-xs font-mono uppercase tracking-wider text-titanium-300 hover:text-white transition-colors" data-i18n="nav_team">Equipe & PS</a>',
    '<a href="#equipe" class="touch-target px-3 py-2 text-xs font-mono uppercase tracking-wider text-titanium-300 hover:text-white transition-colors" data-i18n="nav_team">PS</a>'
)

# 2. Update Footer Link
c = c.replace(
    '<li><a href="#equipe" class="inline-block py-1 text-titanium-300 hover:text-white transition-colors" style="min-height:auto" data-i18n="nav_team">Equipe & PS</a></li>',
    '<li><a href="#equipe" class="inline-block py-1 text-titanium-300 hover:text-white transition-colors" style="min-height:auto" data-i18n="nav_team">PS</a></li>'
)

# 3. Update Mobile Dock Link label
c = c.replace(
    '<span class="text-[10px] font-mono uppercase tracking-wider" data-i18n="dock_team">Equipe</span>',
    '<span class="text-[10px] font-mono uppercase tracking-wider" data-i18n="dock_team">PS</span>'
)

# 4. Update Command Palette
c = c.replace(
    "title: 'Equipe & PS', sub: 'Subdivisões e Processo Seletivo', keywords: 'equipe ps processo seletivo seja membro capitania'",
    "title: 'Processo Seletivo (PS)', sub: 'Etapas e Inscrições na Equipe', keywords: 'ps processo seletivo seja membro trainee capitania'"
)

# 5. Extract 3 Núcleos Block
# In section #equipe, find from '<!-- 3 NÚCLEOS (HIERÁRQUICOS) -->' to '<!-- PORTAL DO PROCESSO SELETIVO (4 ETAPAS REAIS) -->'
nucleos_start = c.find('      <!-- 3 NÚCLEOS (HIERÁRQUICOS) -->')
nucleos_end = c.find('      <!-- PORTAL DO PROCESSO SELETIVO (4 ETAPAS REAIS) -->')

if nucleos_start == -1 or nucleos_end == -1:
    print('Error: Could not locate nucleos block in scripts/build_refined_site.py')
    exit(1)

nucleos_block = c[nucleos_start:nucleos_end]

# 6. Prepare Section Sobre with introduction text about the three areas
sobre_nucleos_section = f'''      <!-- SUBDIVISÃO EM TRÊS ÁREAS DE ENGENHARIA -->
      <div class="mt-14 pt-12 border-t border-surface-border">
        <div class="mb-8 max-w-3xl">
          <span class="text-xs font-mono font-bold tracking-[0.25em] text-primary uppercase block mb-2" data-i18n="about_areas_eyebrow">ESTRUTURA TÉCNICA · TRÊS FRENTES DE ATUAÇÃO</span>
          <h3 class="font-display font-bold text-2xl sm:text-3xl text-white tracking-tight" data-i18n="about_areas_title">
            Como nos Organizamos: Nossas Três Áreas
          </h3>
          <p class="text-sm text-titanium-400 font-sans leading-relaxed mt-2" data-i18n="about_areas_desc">
            A Trincabotz é estruturada em três áreas integradas e complementares. Cada membro atua diretamente em projetos multidisciplinares com equipamentos de precisão, simuladores de ponta e metodologias profissionais da indústria:
          </p>
        </div>

{nucleos_block}      </div>
'''

# We place this right before '<!-- O LABORATÓRIO & O ECOSSISTEMA DO NEAC -->' in section #sobre
target_lab = '      <!-- O LABORATÓRIO & O ECOSSISTEMA DO NEAC -->'
if target_lab in c:
    c = c.replace(target_lab, sobre_nucleos_section + '\n' + target_lab)
    print('Inserted 3 areas into Sobre section successfully.')
else:
    print('Error: target_lab not found!')
    exit(1)

# Now, in Section #equipe:
# Remove nucleos_block and update the header of section #equipe to focus purely on PS (Processo Seletivo)
old_equipe_header = '''  <!-- 06. EQUIPE & PROCESSO SELETIVO (05 · EQUIPE & PROCESSOS) -->
  <section id="equipe" class="spa-view relative py-28 px-4 sm:px-6 lg:px-8 z-10 overflow-hidden">

    <div class="max-w-7xl mx-auto">
      
      <div class="mb-12 border-b border-surface-border pb-8 max-w-3xl">
        <span class="text-xs font-mono font-bold tracking-[0.25em] text-primary uppercase block mb-2" data-i18n="team_eyebrow">05 · NÚCLEOS TÉCNICOS</span>
        <h2 class="font-display font-black text-3xl sm:text-5xl text-white uppercase tracking-tight mb-4">
          <span id="title-glitch-equipe"><span class="hero-glitch-word word-white" data-text="ESTRUTURA OPERACIONAL &amp; PROCESSO SELETIVO">ESTRUTURA OPERACIONAL &amp; PROCESSO SELETIVO</span></span>
        </h2>
        <p class="text-sm text-titanium-400 font-sans leading-relaxed" data-i18n="team_desc">
          Estrutura dividida em três frentes principais de formação técnica e capacitação semestral para novos alunos da UFCI-MG (antigo CEFET-MG).
        </p>
      </div>

''' + nucleos_block

new_equipe_header = '''  <!-- 06. PROCESSO SELETIVO (05 · PROCESSO SELETIVO & TRAINEE) -->
  <section id="equipe" class="spa-view relative py-28 px-4 sm:px-6 lg:px-8 z-10 overflow-hidden">

    <div class="max-w-7xl mx-auto">
      
      <div class="mb-12 border-b border-surface-border pb-8 max-w-3xl">
        <span class="text-xs font-mono font-bold tracking-[0.25em] text-primary uppercase block mb-2" data-i18n="team_eyebrow">05 · PROCESSO SELETIVO</span>
        <h2 class="font-display font-black text-3xl sm:text-5xl text-white uppercase tracking-tight mb-4">
          <span id="title-glitch-equipe"><span class="hero-glitch-word word-white" data-text="PROCESSO SELETIVO &amp; TRAINEE">PROCESSO SELETIVO &amp; TRAINEE</span></span>
        </h2>
        <p class="text-sm text-titanium-400 font-sans leading-relaxed" data-i18n="team_desc">
          Capacitação semestral intensiva para discentes dos cursos técnicos e de graduação da UFCI-MG (antigo CEFET-MG). Venha projetar robôs campeões!
        </p>
      </div>

'''

if old_equipe_header in c:
    c = c.replace(old_equipe_header, new_equipe_header, 1)
    print('Updated Equipe section header and removed nucleos block successfully.')
else:
    print('Warning: old_equipe_header not found directly, performing targeted replacement.')
    # Fallback if whitespace slightly differs
    c_split = c.split(nucleos_block)
    if len(c_split) == 2:
        c = c_split[0] + c_split[1]
        print('Removed nucleos block from equipe section.')
        # update title and desc
        c = c.replace('05 · NÚCLEOS TÉCNICOS', '05 · PROCESSO SELETIVO')
        c = c.replace('ESTRUTURA OPERACIONAL &amp; PROCESSO SELETIVO', 'PROCESSO SELETIVO &amp; TRAINEE')
        c = c.replace('Estrutura dividida em três frentes principais de formação técnica e capacitação semestral para novos alunos da UFCI-MG (antigo CEFET-MG).',
                      'Capacitação semestral intensiva para discentes dos cursos técnicos e de graduação da UFCI-MG (antigo CEFET-MG). Venha projetar robôs campeões!')

# 7. Update Glitch text for equipe
c = c.replace(
    "{{ parts: [{{ text: 'ESTRUTURA OPERACIONAL & PROCESSO SELETIVO', type: 'white' }}] }}",
    "{{ parts: [{{ text: 'PROCESSO SELETIVO & TRAINEE', type: 'white' }}] }}"
)

# 8. Update Translations dict (pt, en, es)
pt_old = "        nav_team: 'Equipe & PS',"
pt_new = """        nav_team: 'PS',
        dock_team: 'PS',
        about_areas_eyebrow: 'ESTRUTURA TÉCNICA · TRÊS FRENTES DE ATUAÇÃO',
        about_areas_title: 'Como nos Organizamos: Nossas Três Áreas',
        about_areas_desc: 'A Trincabotz é dividida em três frentes principais integradas e complementares. Cada membro atua diretamente em projetos multidisciplinares com equipamentos de precisão, simuladores de ponta e metodologias profissionais da indústria:',"""

c = c.replace(pt_old, pt_new)

# Update team_eyebrow / team_desc in pt
c = c.replace("team_eyebrow: '05 · NÚCLEOS TÉCNICOS',", "team_eyebrow: '05 · PROCESSO SELETIVO',")
c = c.replace("team_title_1: 'ESTRUTURA OPERACIONAL',", "team_title_1: 'PROCESSO SELETIVO',")
c = c.replace("team_title_2: '& PROCESSO SELETIVO',", "team_title_2: '& PROGRAMA TRAINEE',")
c = c.replace("team_desc: 'Estrutura dividida em três frentes principais de formação técnica e capacitação semestral para novos alunos da UFCI-MG (antigo CEFET-MG).',",
              "team_desc: 'Capacitação semestral intensiva para discentes dos cursos técnicos e de graduação da UFCI-MG (antigo CEFET-MG). Venha projetar robôs campeões!',")

# Update en
c = c.replace("nav_team: 'Team & Recruitment',", "nav_team: 'Recruitment',")
c = c.replace("dock_team: 'Team',", "dock_team: 'PS',")
c = c.replace("team_eyebrow: '05 · TECHNICAL DIVISIONS',", "team_eyebrow: '05 · RECRUITMENT',")
c = c.replace("team_title_1: 'OPERATIONAL STRUCTURE',", "team_title_1: 'RECRUITMENT PROCESS',")
c = c.replace("team_title_2: '& RECRUITMENT',", "team_title_2: '& TRAINEE PROGRAM',")
c = c.replace("team_desc: 'Structure organized into three main technical divisions with semester-based training for new UFCI-MG (formerly CEFET-MG) students.',",
              "team_desc: 'Semester-based intensive training program for technical and undergraduate students at UFCI-MG (formerly CEFET-MG). Join us to build champion combat robots!',")

# Update es
c = c.replace("nav_team: 'Equipo & Selección',", "nav_team: 'PS',")
c = c.replace("dock_team: 'Equipo',", "dock_team: 'PS',")
c = c.replace("team_eyebrow: '05 · NÚCLEOS TÉCNICOS',", "team_eyebrow: '05 · PROCESO DE SELECCIÓN',")
c = c.replace("team_title_1: 'ESTRUCTURA OPERATIVA',", "team_title_1: 'PROCESO DE SELECCIÓN',")
c = c.replace("team_title_2: '& PROCESO DE SELECCIÓN',", "team_title_2: '& PROGRAMA TRAINEE',")
c = c.replace("team_desc: 'Estructura dividida en tres áreas de formación técnica y capacitación semestral para nuevos estudiantes de UFCI-MG (antes CEFET-MG).',",
              "team_desc: 'Programa de capacitación intensivo semestral para estudiantes de carreras técnicas y de grado de UFCI-MG (antes CEFET-MG). ¡Únete a diseñar robots campeones!',")

with open('scripts/build_refined_site.py', 'w', encoding='utf-8') as f:
    f.write(c)

print('All changes applied to scripts/build_refined_site.py!')
