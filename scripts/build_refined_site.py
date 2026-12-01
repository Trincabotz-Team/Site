import json
import re

with open('src/data/live_data.json', 'r', encoding='utf-8') as f:
    data = json.load(f)

with open('src/data/evolution_series.json', 'r', encoding='utf-8') as f:
    evolution_series = json.load(f)

evolution_series_js_str = 'const TRINCA_EVOLUTION_SERIES = ' + json.dumps(evolution_series, ensure_ascii=False) + ';'

# Active/Hardware projects first, Retired projects always after the last active robot (stable sort)
robots = sorted(data['robots'], key=lambda r: 1 if r.get('retired') else 0)

count_all = len(robots)
count_combate = sum(1 for r in robots if r.get('group') == 'combate')
count_autonomos = sum(1 for r in robots if r.get('group') == 'autonomos')
count_sumo = sum(1 for r in robots if r.get('group') == 'sumo')
count_hockeys = sum(1 for r in robots if r.get('group') == 'hockeys')
count_hardware = sum(1 for r in robots if r.get('group') == 'hardware')
mobile_remaining_count = max(0, count_all - 6)

# SVGs (width 16/20, stroke=currentColor, fill=none)
SVG_ARROW_RIGHT = '<svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M5 12h14"/><path d="m12 5 7 7-7 7"/></svg>'
SVG_ARROW_LEFT = '<svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="m15 18-6-6 6-6"/></svg>'
SVG_ARROW_UP_RIGHT = '<svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M7 7h10v10"/><path d="M7 17 17 7"/></svg>'
SVG_DOWNLOAD = '<svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M21 15v4a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2v-4"/><polyline points="7 10 12 15 17 10"/><line x1="12" x2="12" y1="15" y2="3"/></svg>'
SVG_CHECK = '<svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round"><path d="M20 6 9 17l-5-5"/></svg>'
SVG_CLOSE = '<svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M18 6 6 18"/><path d="m6 6 12 12"/></svg>'
SVG_SEARCH = '<svg width="15" height="15" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><circle cx="11" cy="11" r="8"/><path d="m21 21-4.3-4.3"/></svg>'
SVG_LOCATION = '<svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M20 10c0 6-8 12-8 12s-8-6-8-12a8 8 0 0 1 16 0Z"/><circle cx="12" cy="10" r="3"/></svg>'
SVG_MAIL = '<svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><rect width="20" height="16" x="2" y="4" rx="2"/><path d="m22 7-8.97 5.7a1.94 1.94 0 0 1-2.06 0L2 7"/></svg>'
SVG_PHONE = '<svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M22 16.92v3a2 2 0 0 1-2.18 2 19.79 19.79 0 0 1-8.63-3.07 19.5 19.5 0 0 1-6-6 19.79 19.79 0 0 1-3.07-8.67A2 2 0 0 1 4.11 2h3a2 2 0 0 1 2 1.72 12.84 12.84 0 0 0 .7 2.81 2 2 0 0 1-.45 2.11L8.09 9.91a16 16 0 0 0 6 6l1.27-1.27a2 2 0 0 1 2.11-.45 12.84 12.84 0 0 0 2.81.7A2 2 0 0 1 22 16.92z"/></svg>'
SVG_CPU = '<svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><rect width="16" height="16" x="4" y="4" rx="2"/><rect width="6" height="6" x="9" y="9"/><path d="M15 2v2"/><path d="M15 20v2"/><path d="M2 15h2"/><path d="M2 9h2"/><path d="M20 15h2"/><path d="M20 9h2"/><path d="M9 2v2"/><path d="M9 20v2"/></svg>'
SVG_SHIELD = '<svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M12 22s8-4 8-10V5l-8-3-8 3v7c0 6 8 10 8 10z"/></svg>'
SVG_VOLUME_2 = '<svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><polygon points="11 5 6 9 2 9 2 15 6 15 11 19 11 5"/><path d="M15.54 8.46a5 5 0 0 1 0 7.07"/><path d="M19.07 4.93a10 10 0 0 1 0 14.14"/></svg>'
SVG_VOLUME_X = '<svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><polygon points="11 5 6 9 2 9 2 15 6 15 11 19 11 5"/><line x1="22" x2="16" y1="9" y2="15"/><line x1="16" x2="22" y1="9" y2="15"/></svg>'
SVG_PLAY = '<svg width="16" height="16" viewBox="0 0 24 24" fill="currentColor" stroke="none"><polygon points="6 3 20 12 6 21 6 3"/></svg>'
SVG_PAUSE = '<svg width="16" height="16" viewBox="0 0 24 24" fill="currentColor" stroke="none"><rect x="6" y="4" width="4" height="16" rx="1"/><rect x="14" y="4" width="4" height="16" rx="1"/></svg>'
SVG_INSTAGRAM = '<svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><rect width="20" height="20" x="2" y="2" rx="5" ry="5"/><path d="M16 11.37A4 4 0 1 1 12.63 8 4 4 0 0 1 16 11.37z"/><line x1="17.5" x2="17.51" y1="6.5" y2="6.5"/></svg>'
SVG_SUN = '<svg width="15" height="15" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><circle cx="12" cy="12" r="4"/><path d="M12 2v2"/><path d="M12 20v2"/><path d="m4.93 4.93 1.41 1.41"/><path d="m17.66 17.66 1.41 1.41"/><path d="M2 12h2"/><path d="M20 12h2"/><path d="m6.34 17.66-1.41 1.41"/><path d="m19.07 4.93-1.41 1.41"/></svg>'
SVG_MOON = '<svg width="15" height="15" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M12 3a6 6 0 0 0 9 9 9 9 0 1 1-9-9Z"/></svg>'
SVG_ECLIPSE = '<svg width="15" height="15" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><circle cx="12" cy="12" r="10"/><path d="M12 2a10 10 0 0 0 0 20z" fill="currentColor"/></svg>'
SVG_GLOBE = '<svg width="15" height="15" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><circle cx="12" cy="12" r="10"/><path d="M12 2a14.5 14.5 0 0 0 0 20 14.5 14.5 0 0 0 0-20"/><path d="M2 12h20"/></svg>'
SVG_USERS = '<svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M16 21v-2a4 4 0 0 0-4-4H6a4 4 0 0 0-4 4v2"/><circle cx="9" cy="7" r="4"/><path d="M22 21v-2a4 4 0 0 0-3-3.87"/><path d="M16 3.13a4 4 0 0 1 0 7.75"/></svg>'
SVG_TRENDING_UP = '<svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><polyline points="22 7 13.5 15.5 8.5 10.5 2 17"/><polyline points="16 7 22 7 22 13"/></svg>'
SVG_TROPHY = '<svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M6 9H4.5a2.5 2.5 0 0 1 0-5H6"/><path d="M18 9h1.5a2.5 2.5 0 0 0 0-5H18"/><path d="M4 22h16"/><path d="M10 14.66V17c0 .55-.47.98-.97 1.21C7.85 18.75 7 20.24 7 22"/><path d="M14 14.66V17c0 .55.47.98.97 1.21C16.15 18.75 17 20.24 17 22"/><path d="M18 2H6v7a6 6 0 0 0 12 0V2Z"/></svg>'
SVG_GLOBE_20 = '<svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><circle cx="12" cy="12" r="10"/><path d="M12 2a14.5 14.5 0 0 0 0 20 14.5 14.5 0 0 0 0-20"/><path d="M2 12h20"/></svg>'
SVG_CUBE_3D = '<svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M21 16V8a2 2 0 0 0-1-1.73l-7-4a2 2 0 0 0-2 0l-7 4A2 2 0 0 0 3 8v8a2 2 0 0 0 1 1.73l7 4a2 2 0 0 0 2 0l7-4A2 2 0 0 0 21 16z"/><polyline points="3.27 6.96 12 12.01 20.73 6.96"/><line x1="12" y1="22.08" x2="12" y2="12"/></svg>'
SVG_ACCESSIBILITY = '<svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><circle cx="12" cy="5" r="1.5"/><path d="M5 9h14"/><path d="M12 9v5"/><path d="m9 20 3-6 3 6"/></svg>'


# Generate Robot Cards (100% verified official data, zero invented specs/weights)
cards_html = []
for r in robots:
    is_retired = bool(r.get('retired'))
    spec_text = ' '.join(f"{s['label']} {s['value']}" for s in r.get('officialSpecs', []))
    weight_val = r.get('weight')
    retired_kw = ' aposentado aposentados retired retirado' if is_retired else ''
    search_keywords = f"{r['name']} {r['category']} {weight_val or ''} {spec_text} {r.get('victories', '')} {r['description']}{retired_kw}".replace('"', '&quot;')
    if weight_val:
        col1_label_i18n = 'card_class_limit'
        col1_label = 'Limite da Categoria'
        col1_value = weight_val
    else:
        col1_label_i18n = 'card_modality'
        col1_label = 'Modalidade'
        col1_value = r['category']
    col2_value = r.get('cardHighlight') or r.get('status', 'Oficial')
    top_right_badges = []
    if is_retired:
        top_right_badges.append('<span class="retired-badge" data-i18n="badge_retired">Aposentado</span>')
    if r.get('model3d'):
        top_right_badges.append('<span class="card-badge-3d">3D</span>')
    top_right_html = ''
    if top_right_badges:
        top_right_html = '<div class="card-top-right-badges">' + ''.join(top_right_badges) + '</div>'

    r_img = r.get('image')
    r_pos = r.get('imagePosition') or '50% 50%'
    if r_img:
        r_media_html = f'<img src="{r_img}" alt="" aria-hidden="true" style="object-position: {r_pos};" class="w-full h-full object-cover transition-transform duration-500 ease-out group-hover:scale-[1.025]">'
    else:
        r_media_html = '''<div class="w-full h-full flex flex-col items-center justify-center gap-2.5 select-none" style="background: radial-gradient(circle at 50% 42%, rgba(227, 27, 35, 0.14), transparent 65%), repeating-linear-gradient(135deg, rgba(148, 163, 184, 0.06) 0 1px, transparent 1px 16px);">
                <img src="assets/logos/favicon.png" alt="" aria-hidden="true" class="w-10 h-10 object-contain opacity-65">
                <span class="text-[10px] font-mono uppercase tracking-[0.2em] text-titanium-400">Registro Oficial · Sem Foto</span>
              </div>'''

    card = f'''          <!-- CARD: {r['name']} -->
          <div data-group="{r['group']}" data-retired="{'true' if is_retired else 'false'}" data-search="{search_keywords}" role="button" tabindex="0" onclick="openRobotModal('{r['id']}')" onkeydown="if(event.key==='Enter'||event.key===' '){{event.preventDefault();openRobotModal('{r['id']}');}}" class="project-card agency-card group rounded-xl bg-surface/90 border border-surface-border hover:border-primary/50 transition-all duration-300 overflow-hidden cursor-pointer flex flex-col justify-between hover:-translate-y-0.5 active:scale-[0.98] relative focus:outline-none focus-visible:ring-2 focus-visible:ring-primary{' project-card-retired' if is_retired else ''}">
            <div class="relative h-52 w-full overflow-hidden bg-surface-raised agency-img-frame">
              {r_media_html}
              <div class="absolute inset-0 bg-gradient-to-t from-surface via-surface/20 to-transparent"></div>
              <span class="absolute top-3 left-3 text-[10px] font-mono uppercase tracking-wider px-2 py-0.5 rounded bg-surface-raised/90 text-titanium-300 border border-surface-border">{r['category']}</span>
              {top_right_html}
            </div>
            <div class="p-5 flex-1 flex flex-col justify-between">
              <div>
                <div class="flex items-center justify-between">
                  <h2 class="font-display font-bold text-xl text-white uppercase tracking-tight group-hover:text-primary transition-colors">
                    {r['name']}
                  </h2>
                  <span class="text-titanium-500 group-hover:text-primary transition-transform duration-300 group-hover:translate-x-0.5" aria-hidden="true">
                    {SVG_ARROW_RIGHT}
                  </span>
                </div>
                <p class="text-xs text-titanium-400 font-sans mt-2 line-clamp-2 leading-relaxed">{r['description']}</p>
              </div>
              <div class="mt-4 pt-3 border-t border-surface-border/60 grid grid-cols-2 gap-3 text-xs font-mono">
                <div>
                  <span class="text-[10px] text-titanium-500 uppercase block tracking-wider" data-i18n="{col1_label_i18n}">{col1_label}</span>
                  <span class="text-titanium-200 font-medium">{col1_value}</span>
                </div>
                <div>
                  <span class="text-[10px] text-titanium-500 uppercase block tracking-wider" data-i18n="card_history">Histórico Oficial</span>
                  <span class="text-titanium-200 font-medium">{col2_value}</span>
                </div>
              </div>
            </div>
          </div>'''
    cards_html.append(card)

projects_grid_str = '\n'.join(cards_html)

# Generate Robot Modal Data (only verified official fields)
robot_data_js = {}
for r in robots:
    weight_val = r.get('weight')
    cat_badge = f"{r['category']} · {weight_val}" if weight_val else r['category']
    robot_data_js[r['id']] = {
        'name': r['name'],
        'category': cat_badge,
        'weight': weight_val,
        'status': r.get('status', ''),
        'retired': bool(r.get('retired')),
        'victories': r.get('victories', ''),
        'desc': r['description'],
        'officialSpecs': r.get('officialSpecs', []),
        'officialStats': r.get('officialStats', {}),
        'sources': r.get('sources', []),
        'image': r.get('image'),
        'imagePosition': r.get('imagePosition') or '50% 50%',
        'gallery': r.get('gallery') if r.get('gallery') else ([r['image']] if r.get('image') else []),
        'model3d': r.get('model3d')
    }

robot_data_js_str = 'const robotData = ' + json.dumps(robot_data_js, indent=4, ensure_ascii=False) + ';'

# Load Events, Competitions & Social Actions (2022-2026): Decap CMS integrated
with open('src/data/events_data.json', 'r', encoding='utf-8') as f:
    events_raw = json.load(f)

events_list = sorted(events_raw.get('events', []), key=lambda e: e.get('date', ''), reverse=True)
ev_count_all = len(events_list)
ev_count_competicoes = sum(1 for e in events_list if e.get('group') == 'competicoes')
ev_count_acoes = sum(1 for e in events_list if e.get('group') == 'acoes-sociais')
ev_count_eventos = sum(1 for e in events_list if e.get('group') == 'eventos')
ev_mobile_remaining_count = max(0, ev_count_all - 6)

events_cards_html = []
event_data_js = {}
for ev in events_list:
    details_text = ' '.join(f"{d.get('label', '')} {d.get('value', '')}" for d in ev.get('details', []))
    ev_search = f"{ev['title']} {ev['category']} {ev.get('year', '')} {ev.get('dateLabel', '')} {ev.get('location', '')} {ev.get('cardHighlight', '')} {ev['description']} {details_text}".replace('"', '&quot;')
    ev_img = ev.get('image')
    ev_pos = ev.get('imagePosition') or '50% 50%'
    ev_gallery = ev.get('gallery') if ev.get('gallery') else ([ev_img] if ev_img else [])
    if ev_img:
        ev_media_html = f'<img src="{ev_img}" alt="" aria-hidden="true" loading="lazy" style="object-position: {ev_pos};" class="w-full h-full object-cover transition-transform duration-500 ease-out group-hover:scale-[1.025]">'
    else:
        ev_media_html = '''<div class="w-full h-full flex flex-col items-center justify-center gap-2.5 select-none" style="background: radial-gradient(circle at 50% 42%, rgba(227, 27, 35, 0.14), transparent 65%), repeating-linear-gradient(135deg, rgba(148, 163, 184, 0.06) 0 1px, transparent 1px 16px);">
                <img src="assets/logos/favicon.png" alt="" aria-hidden="true" class="w-10 h-10 object-contain opacity-65">
                <span class="text-[10px] font-mono uppercase tracking-[0.2em] text-titanium-400">Registro Oficial · Sem Foto</span>
              </div>'''
    gallery_count_badge = f'<span class="text-[10px] font-mono uppercase tracking-wider px-2 py-0.5 rounded bg-surface-raised/90 text-titanium-300 border border-surface-border">{ev.get("year", "")}</span>'
    ev_card = f'''          <!-- EVENT CARD: {ev['title']} -->
          <div data-event-group="{ev['group']}" data-event-year="{ev.get('year', '')}" data-event-search="{ev_search}" role="button" tabindex="0" onclick="openEventModal('{ev['id']}')" onkeydown="if(event.key==='Enter'||event.key===' '){{event.preventDefault();openEventModal('{ev['id']}');}}" class="event-card agency-card group rounded-xl bg-surface/90 border border-surface-border hover:border-primary/50 transition-all duration-300 overflow-hidden cursor-pointer flex flex-col justify-between hover:-translate-y-0.5 active:scale-[0.98] relative focus:outline-none focus-visible:ring-2 focus-visible:ring-primary">
            <div class="relative h-52 w-full overflow-hidden bg-surface-raised agency-img-frame">
              {ev_media_html}
              <div class="absolute inset-0 bg-gradient-to-t from-surface via-surface/20 to-transparent"></div>
              <span class="absolute top-3 left-3 text-[10px] font-mono uppercase tracking-wider px-2 py-0.5 rounded bg-surface-raised/90 text-titanium-300 border border-surface-border">{ev['category']}</span>
              <div class="card-top-right-badges">{gallery_count_badge}</div>
            </div>
            <div class="p-5 flex-1 flex flex-col justify-between">
              <div>
                <div class="flex items-start justify-between gap-2">
                  <h2 class="font-display font-bold text-lg text-white uppercase tracking-tight group-hover:text-primary transition-colors leading-snug">
                    {ev['title']}
                  </h2>
                  <span class="text-titanium-400 group-hover:text-primary group-hover:translate-x-0.5 transition-all shrink-0 mt-1" aria-hidden="true">
                    {SVG_ARROW_RIGHT}
                  </span>
                </div>
                <p class="text-xs text-titanium-400 font-sans mt-2 line-clamp-2 leading-relaxed">{ev['description']}</p>
              </div>
              <div class="mt-4 pt-3 border-t border-surface-border/60 grid grid-cols-2 gap-3 text-xs font-mono">
                <div>
                  <span class="text-[10px] text-titanium-500 uppercase block tracking-wider" data-i18n="ev_card_date">Data · Local</span>
                  <span class="text-titanium-200 font-medium">{ev.get('dateLabel', ev.get('year', ''))}</span>
                </div>
                <div>
                  <span class="text-[10px] text-titanium-500 uppercase block tracking-wider" data-i18n="ev_card_highlight">Destaque</span>
                  <span class="text-titanium-200 font-medium">{ev.get('cardHighlight', ev.get('location', ''))}</span>
                </div>
              </div>
            </div>
          </div>'''
    events_cards_html.append(ev_card)
    event_data_js[ev['id']] = {
        'id': ev['id'],
        'title': ev['title'],
        'category': ev['category'],
        'group': ev['group'],
        'year': ev.get('year', ''),
        'dateLabel': ev.get('dateLabel', ''),
        'location': ev.get('location', ''),
        'cardHighlight': ev.get('cardHighlight', ''),
        'desc': ev['description'],
        'details': ev.get('details', []),
        'sources': ev.get('sources', []),
        'image': ev_img,
        'imagePosition': ev_pos,
        'gallery': ev_gallery
    }

events_grid_str = '\n'.join(events_cards_html)
event_data_js_str = 'const eventData = ' + json.dumps(event_data_js, indent=4, ensure_ascii=False) + ';'

# Generate 3D Viewer Robot Select Options (enabled when model3d is present, disabled otherwise)
robots_with_3d = [r for r in robots if r.get('model3d')]
robots_without_3d = [r for r in robots if not r.get('model3d')]
viewer_3d_available_count = len(robots_with_3d)
viewer_3d_total_count = len(robots)

viewer_3d_options_enabled = '\n'.join(
    f'                  <option value="{r["id"]}">{r["name"]} · {r["category"]}</option>'
    for r in robots_with_3d
)
viewer_3d_options_disabled = '\n'.join(
    f'                  <option value="{r["id"]}" disabled>{r["name"]} · Em breve</option>'
    for r in robots_without_3d
)

MARQUEE_SPONSORS = [
    (1, 'TechMotion', 'https://www.techmotion.com.br/'),
    (2, 'Açoforja', 'https://www.acoforja.com.br/'),
    (3, 'Açocon', 'https://www.acocon.com.br/'),
    (4, 'Carbotech', 'https://www.carbotech.com.br/'),
    (6, 'Combustol', 'https://www.combustol.com.br/'),
    (7, 'NVIDIA', 'https://www.nvidia.com/'),
    (10, 'Plastmetal', 'https://www.plastmetal.com.br/'),
    (11, 'Amaral Torneamentos', 'https://www.amaraltorneamentos.com.br/'),
    (12, 'Triadimensio', 'https://www.triadimensio.com.br/'),
    (13, 'Union Polímeros', 'https://www.unionpolimeros.com.br/'),
    (14, 'Valtec Ferramentaria', 'https://www.valtecferramentaria.com.br/'),
    (15, 'Coracorthe', 'https://www.coracorthe.com.br/'),
    (16, 'GBR / GTOP', 'https://www.gbr.com.br/'),
    (17, 'LF Ferramentaria', 'https://www.lfferramentaria.com.br/'),
    (18, 'Loja Elétrica', 'https://www.lojaeletrica.com.br/'),
    (19, 'Neumotors', 'https://www.neumotors.com/'),
    (20, 'OSG', 'https://www.osg.com.br/'),
    (21, 'Proaços', 'https://www.proacos.com.br/'),
    (22, 'Qualysolda', 'https://www.qualysolda.com.br/'),
    (23, 'Rubberflex', 'https://www.rubberflex.com.br/'),
    (24, 'Tecnifox', 'https://www.tecnifox.com.br/'),
    (25, 'Expominas BH', 'https://www.expominas.com.br/'),
    (26, 'Pololu', 'https://www.pololu.com/'),
    (27, 'Parceiro Técnico', None),
    (28, 'Sandvik', 'https://www.sandvik.coromant.com/'),
    (29, 'Altium', 'https://www.altium.com/'),
    (30, 'SolidWorks', 'https://www.solidworks.com/'),
    (31, 'GitBook', 'https://www.gitbook.com/'),
    (32, 'Tekbond', 'https://www.tekbond.com.br/'),
    (33, 'Indumec', 'https://www.indumec.com.br/'),
    (34, 'Trampa', 'https://www.trampaboards.com/'),
    (35, 'MaxAmps', 'https://www.maxamps.com/'),
    (36, 'Parceiro Técnico', None),
    (37, 'ERM Portas Automáticas', 'https://www.ermportas.com.br/'),
]

def _render_marquee_item(idx, name, url, is_duplicate=False):
    src = 'assets/patrocinadores/carbotech.svg' if idx == 4 else f'assets/patrocinadores/supporter_{idx:02d}.png'
    alt_attr = 'alt="" aria-hidden="true"' if is_duplicate else f'alt="{name}"'
    img = f'<img src="{src}" {alt_attr} style="height: 46px; width: auto; max-width: 170px; object-fit: contain;" class="supporter-logo shrink-0 opacity-90 hover:opacity-100 transition-opacity">'
    if url:
        if is_duplicate:
            return f'<a href="{url}" target="_blank" rel="noopener noreferrer" tabindex="-1" aria-hidden="true" class="shrink-0 inline-flex items-center hover:scale-105 transition-transform" style="min-height:44px">{img}</a>'
        return f'<a href="{url}" target="_blank" rel="noopener noreferrer" aria-label="{name}: Site oficial" class="shrink-0 inline-flex items-center hover:scale-105 transition-transform" style="min-height:44px">{img}</a>'
    return img

MARQUEE_HTML = ''.join(_render_marquee_item(i, n, u, False) for i, n, u in MARQUEE_SPONSORS)
MARQUEE_HTML_DUP = ''.join(_render_marquee_item(i, n, u, True) for i, n, u in MARQUEE_SPONSORS)

html_content = f'''<!--
/* Hallmark · macrostructure: editorial-dossier · theme: industrial-dark · genre: editorial
 * pre-emit critique: P5 H5 E5 S5 R5 V5
 * slop test: pass (Gates 36, 56, 57, 58, 59, 61, 62, 63, 64, 65, 66 checked)
 */
-->
<!DOCTYPE html>
<html lang="pt-BR" class="dark scroll-smooth">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>Trincabotz UFCI-MG · Robótica de Competição</title>
  <link rel="icon" type="image/png" href="assets/logos/favicon.png">
  <meta name="theme-color" content="#0E1221" id="meta-theme-color">
  <link rel="manifest" href="manifest.json">
  <link rel="stylesheet" href="css/base/tokens-layout.css">
  <script defer src="assets/vendor/three/trinca-three-bundle.js"></script>
  <script defer src="assets/vendor/three/DRACOLoader.js"></script>
  <script defer src="js/core/pwa-init.js"></script>
  <!-- Vercel Web Analytics & Speed Insights -->
  <script defer src="/_vercel/insights/script.js"></script>
  <script defer src="/_vercel/speed-insights/script.js"></script>

  <!-- PRE-RENDER THEME, LANGUAGE & ACCESSIBILITY INITIALIZER (PREVINE FOUC · THEME_ENGINE_SPEC 4.1) -->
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

        var rawA11y = localStorage.getItem('tb_a11y_prefs');
        var a11y = rawA11y ? JSON.parse(rawA11y) : {{}};
        var osReduced = window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches;
        if (a11y.reducedMotion === true || (a11y.reducedMotion === undefined && osReduced)) {{
          d.classList.add('a11y-reduced-motion');
        }}
        if (a11y.highContrast === true) {{
          d.classList.add('a11y-high-contrast');
        }}
        if (a11y.largeText === true) {{
          d.classList.add('a11y-large-text');
          d.style.fontSize = '112.5%';
        }}
      }} catch(e) {{}}
    }})();
  </script>

  <!-- GOOGLE FONTS -->
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link href="https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700;800&family=JetBrains+Mono:wght@400;500;600;700&family=Orbitron:wght@700;800;900&display=swap" rel="stylesheet">

  <!-- LOCAL COMPILED CSS -->
  <link rel="stylesheet" href="assets/css/styles.css">

  <style id="inlined-tailwind-css">
    /* Placeholder - to be injected with compiled CSS */
  </style>

  <style>
    /* SEMANTIC TOKEN ARCHITECTURE (THEME_ENGINE_SPEC 2.1) */
    /* Modo Claro (Light) */
    :root, html.theme-light, body.theme-light {{
      --color-bg: #F6F8FA;
      --color-surface: #FFFFFF;
      --color-surface-raised: #EEF2F6;
      --color-navbg: rgba(246, 248, 250, 0.96);
      --color-border: rgba(15, 23, 42, 0.09);
      --color-border-hover: rgba(236, 49, 54, 0.45);
      --color-primary: #C81E23;
      --color-primary-hover: #B0181D;
      --color-text-main: #0F172A;
      --color-text-muted: #1E293B;
      --color-text-subtle: #334155;
      --font-sans: 'Inter', -apple-system, BlinkMacSystemFont, sans-serif;
      --font-display: 'Orbitron', 'Inter', sans-serif;
      --font-mono: 'JetBrains Mono', monospace;
      --spot-x: 50%;
      --spot-y: 25%;
      color-scheme: light;
    }}

    /* Modo Escuro (Padrão · Fundo #0E1221) */
    :root, html.theme-dark, body.theme-dark {{
      --color-bg: #0E1221;
      --color-surface: #161B33;
      --color-surface-raised: #1D2442;
      --color-navbg: rgba(14, 18, 33, 0.84);
      --color-border: rgba(255, 255, 255, 0.08);
      --color-border-hover: rgba(236, 49, 54, 0.45);
      --color-primary: #D62429;
      --color-primary-hover: #B91C21;
      --color-text-main: #F0F2F5;
      --color-text-muted: #A8B0BF;
      --color-text-subtle: #8C95A6;
      --font-sans: 'Inter', -apple-system, BlinkMacSystemFont, sans-serif;
      --font-display: 'Orbitron', 'Inter', sans-serif;
      --font-mono: 'JetBrains Mono', monospace;
      --spot-x: 50%;
      --spot-y: 25%;
      color-scheme: dark;
    }}

    /* Modo Meia-Noite / OLED (Preto Absoluto #000000) */
    html.theme-midnight, body.theme-midnight, body.theme-dark.theme-midnight {{
      --color-bg: #000000;
      --color-surface: #08080A;
      --color-surface-raised: #111114;
      --color-navbg: rgba(0, 0, 0, 0.88);
      --color-border: rgba(255, 255, 255, 0.12);
      --color-border-hover: rgba(236, 49, 54, 0.6);
      --color-primary: #D62429;
      --color-primary-hover: #B91C21;
      --color-text-main: #FFFFFF;
      --color-text-muted: #B0B7C3;
      --color-text-subtle: #949BA8;
      color-scheme: dark;
    }}

    /* Light Mode Overrides for Hardcoded Utility Classes */
    body.theme-light {{
      background-color: var(--color-bg) !important;
      color: var(--color-text-main) !important;
    }}
    body.theme-light .text-white {{
      color: var(--color-text-main) !important;
    }}
    body.theme-light .hero-reel-card .text-white,
    body.theme-light .hero-reel-card button,
    body.theme-light #hero-reel-mute-btn,
    body.theme-light #hero-reel-mute-btn *,
    body.theme-light #hero-reel-play-btn,
    body.theme-light #hero-reel-play-btn * {{
      color: #ffffff !important;
    }}

    /* Mobile Bottom Dock (full-width liquid glass fixed bottom bar on <768px) */
    #mobile-dock {{
      position: fixed !important;
      left: 0 !important;
      right: 0 !important;
      bottom: 0 !important;
      width: 100% !important;
      z-index: 50 !important;
      display: flex !important;
      align-items: center;
      justify-content: space-around;
      padding: 0.45rem 0.5rem calc(0.45rem + env(safe-area-inset-bottom, 0px)) 0.5rem !important;
      border-radius: 0 !important;
      background-color: var(--color-navbg) !important;
      backdrop-filter: blur(18px) saturate(180%) !important;
      -webkit-backdrop-filter: blur(18px) saturate(180%) !important;
      border-top: 1px solid var(--color-border) !important;
      border-left: none !important;
      border-right: none !important;
      border-bottom: none !important;
      box-shadow: 0 -8px 28px rgba(0, 0, 0, 0.35) !important;
    }}
    @media (min-width: 768px) {{
      #mobile-dock, #mobile-more-sheet, #mobile-projects-expand-wrap, #trinca-evo-mobile-chips {{
        display: none !important;
      }}
      #lang-dropdown-wrapper, #theme-dropdown-wrapper {{
        display: block !important;
      }}
    }}
    @media (max-width: 767px) {{
      #lang-dropdown-wrapper, #theme-dropdown-wrapper {{
        display: none !important;
      }}
    }}
    #proj-view-tablist {{
      display: inline-flex;
      width: auto;
    }}
    .proj-tab-short {{ display: none; }}
    .proj-tab-full {{ display: inline; }}
    @media (max-width: 639px) {{
      #proj-view-tablist {{
        display: grid;
        grid-template-columns: 1fr 1fr;
        width: 100%;
      }}
      .proj-tab-short {{ display: inline; }}
      .proj-tab-full {{ display: none; }}
    }}
    .trinca-evo-metrics-row {{
      display: flex;
      flex-wrap: wrap;
      align-items: center;
      gap: 0.5rem;
    }}
    @media (max-width: 1023px) {{
      .trinca-evo-metrics-row {{
        flex-wrap: nowrap;
        overflow-x: auto;
        width: 100%;
        padding-bottom: 0.25rem;
      }}
    }}
    #mobile-dock .mobile-dock-item {{
      display: flex;
      flex-direction: column;
      align-items: center;
      justify-content: center;
      gap: 3px;
      min-width: 44px;
      min-height: 44px;
      padding: 4px 6px;
      border-radius: 0;
      background: transparent !important;
      border: none !important;
    }}
    #mobile-dock .mobile-dock-item.mobile-dock-active,
    #mobile-dock .mobile-dock-item.mobile-dock-active *,
    #mobile-dock .mobile-dock-item.mobile-dock-active span {{
      color: var(--color-primary) !important;
      background: transparent !important;
      border: none !important;
    }}
    @media (max-width: 767px) {{
      footer {{
        padding-bottom: 6.5rem !important;
      }}
    }}

    /* Global Interactive Button Hover & Animation */
    button:not(:disabled),
    a.btn,
    a[class*="bg-primary"],
    a[class*="bg-white"],
    a[class*="bg-surface"],
    .filter-tab,
    .lang-option {{
      transition: transform 0.22s cubic-bezier(0.22, 1, 0.36, 1), background-color 0.22s ease, border-color 0.22s ease, color 0.22s ease, box-shadow 0.22s ease;
    }}
    button:not(:disabled):hover,
    a.btn:hover,
    a[class*="bg-primary"]:hover,
    a[class*="bg-white"]:hover,
    a[class*="bg-surface"]:hover,
    .filter-tab:hover,
    .lang-option:hover {{
      transform: translateY(-2px);
    }}

    /* Theme-aware button hover states (Noite -> #FFFFFF / #0E1221, Meia-noite -> #FFFFFF / #000000, Claro -> #0E1221 / #FFFFFF) */
    body.theme-dark:not(.theme-midnight) button.bg-white,
    body.theme-dark:not(.theme-midnight) a.bg-white,
    body.theme-dark:not(.theme-midnight) button.bg-white *,
    body.theme-dark:not(.theme-midnight) a.bg-white * {{
      color: #0E1221 !important;
    }}
    body.theme-midnight button.bg-white,
    body.theme-midnight a.bg-white,
    body.theme-midnight button.bg-white *,
    body.theme-midnight a.bg-white * {{
      color: #000000 !important;
    }}
    body.theme-dark:not(.theme-midnight) :is(#nav-member-btn, #theme-toggle-btn, #lang-toggle-btn, a[class*="bg-surface"]:not(.agency-card):not(.faq-topic-btn), button[class*="bg-surface"]:not([role="radio"]):not(.agency-card):not(.faq-topic-btn), .filter-tab:not(.active), #acoes a.agency-btn):hover {{
      background-color: #FFFFFF !important;
      border-color: #FFFFFF !important;
      color: #0E1221 !important;
    }}
    body.theme-dark:not(.theme-midnight) :is(#nav-member-btn, #theme-toggle-btn, #lang-toggle-btn, a[class*="bg-surface"]:not(.agency-card):not(.faq-topic-btn), button[class*="bg-surface"]:not([role="radio"]):not(.agency-card):not(.faq-topic-btn), .filter-tab:not(.active), #acoes a.agency-btn):hover * {{
      color: #0E1221 !important;
    }}
    body.theme-midnight :is(#nav-member-btn, #theme-toggle-btn, #lang-toggle-btn, a[class*="bg-surface"]:not(.agency-card):not(.faq-topic-btn), button[class*="bg-surface"]:not([role="radio"]):not(.agency-card):not(.faq-topic-btn), .filter-tab:not(.active), #acoes a.agency-btn):hover {{
      background-color: #FFFFFF !important;
      border-color: #FFFFFF !important;
      color: #000000 !important;
    }}
    body.theme-midnight :is(#nav-member-btn, #theme-toggle-btn, #lang-toggle-btn, a[class*="bg-surface"]:not(.agency-card):not(.faq-topic-btn), button[class*="bg-surface"]:not([role="radio"]):not(.agency-card):not(.faq-topic-btn), .filter-tab:not(.active), #acoes a.agency-btn):hover * {{
      color: #000000 !important;
    }}
    body.theme-light :is(#nav-member-btn, #theme-toggle-btn, #lang-toggle-btn) {{
      background-color: #FFFFFF !important;
      color: #0E1221 !important;
      border-color: rgba(15, 23, 42, 0.16) !important;
    }}
    body.theme-light :is(#nav-member-btn, #theme-toggle-btn, #lang-toggle-btn, a.bg-white, button.bg-white, a[class*="bg-surface"]:not(.agency-card):not(.faq-topic-btn), button[class*="bg-surface"]:not([role="radio"]):not(.agency-card):not(.faq-topic-btn), .filter-tab:not(.active), #acoes a.agency-btn):hover {{
      background-color: #0E1221 !important;
      border-color: #0E1221 !important;
      color: #FFFFFF !important;
    }}
    body.theme-light :is(#nav-member-btn, #theme-toggle-btn, #lang-toggle-btn, a.bg-white, button.bg-white, a[class*="bg-surface"]:not(.agency-card):not(.faq-topic-btn), button[class*="bg-surface"]:not([role="radio"]):not(.agency-card):not(.faq-topic-btn), .filter-tab:not(.active), #acoes a.agency-btn):hover * {{
      color: #FFFFFF !important;
    }}

    /* Contato: layout, espaçamento amplo e hover refinado para cards/Kanban/FAQ */
    #contato-triage-grid {{
      display: grid;
      grid-template-columns: repeat(1, minmax(0, 1fr));
      gap: 1.25rem;
    }}
    @media (min-width: 640px) {{
      #contato-triage-grid {{ grid-template-columns: repeat(2, minmax(0, 1fr)); }}
    }}
    @media (min-width: 1024px) {{
      #contato-triage-grid {{ grid-template-columns: repeat(4, minmax(0, 1fr)); }}
    }}
    #contato .agency-card:hover {{
      border-color: rgba(227, 27, 35, 0.55) !important;
      box-shadow: 0 12px 30px -12px rgba(227, 27, 35, 0.18);
    }}
    #contato .faq-topic-btn:not(.active):hover {{
      background-color: rgba(255, 255, 255, 0.05) !important;
      border-color: rgba(227, 27, 35, 0.45) !important;
      color: #FFFFFF !important;
    }}
    body.theme-light #contato .faq-topic-btn:not(.active):hover {{
      background-color: rgba(15, 23, 42, 0.05) !important;
      color: #0E1221 !important;
    }}
    #contato .faq-topic-btn.active {{
      background-color: rgba(227, 27, 35, 0.14) !important;
      border-color: rgba(227, 27, 35, 0.65) !important;
    }}
    /* Floating Search Trigger Tooltip */
    .floating-search-tooltip kbd {{
      background-color: rgba(255, 255, 255, 0.15) !important;
      border: 1px solid rgba(255, 255, 255, 0.25) !important;
      color: #FFFFFF !important;
      padding: 0.1rem 0.35rem;
      border-radius: 0.25rem;
    }}
    body.theme-light .floating-search-tooltip kbd {{
      background-color: rgba(15, 23, 42, 0.08) !important;
      border-color: rgba(15, 23, 42, 0.18) !important;
      color: #0F172A !important;
    }}

    /* Hyperlink hover colors per theme: Claro -> vermelho, Escuro -> branco, Meia-noite -> vermelho */
    body.theme-light a:not([class*="bg-"]):not(#nav-member-btn):not(.agency-btn):not(.diamond-sponsors-grid a):hover,
    body.theme-light a:not([class*="bg-"]):not(#nav-member-btn):not(.agency-btn):not(.diamond-sponsors-grid a):hover * {{
      color: #EC3136 !important;
    }}
    body.theme-dark:not(.theme-midnight) a:not([class*="bg-"]):not(#nav-member-btn):not(.agency-btn):not(.diamond-sponsors-grid a):hover,
    body.theme-dark:not(.theme-midnight) a:not([class*="bg-"]):not(#nav-member-btn):not(.agency-btn):not(.diamond-sponsors-grid a):hover * {{
      color: #FFFFFF !important;
    }}
    body.theme-midnight a:not([class*="bg-"]):not(#nav-member-btn):not(.agency-btn):not(.diamond-sponsors-grid a):hover,
    body.theme-midnight a:not([class*="bg-"]):not(#nav-member-btn):not(.agency-btn):not(.diamond-sponsors-grid a):hover * {{
      color: #EC3136 !important;
    }}
    button:not(:disabled):active,
    a.btn:active,
    a[class*="bg-primary"]:active,
    a[class*="bg-white"]:active,
    a[class*="bg-surface"]:active,
    .filter-tab:active,
    .lang-option:active {{
      transform: translateY(0) scale(0.98);
    }}
    button[class*="bg-primary"]:not(:disabled):hover,
    a[class*="bg-primary"]:hover {{
      background-color: var(--color-primary-hover, #ff474c) !important;
      border-color: var(--color-primary-hover, #ff474c) !important;
      color: #ffffff !important;
      box-shadow: 0 8px 24px rgba(230, 57, 70, 0.35);
    }}
    button[class*="bg-white"]:not(:disabled):hover,
    a[class*="bg-white"]:hover {{
      background-color: #e2e8f0 !important;
      color: #0f172a !important;
      box-shadow: 0 8px 20px rgba(15, 23, 42, 0.14);
    }}
    button:where(:not([class*="bg-primary"]):not([class*="bg-white"]):not(:disabled):not(#hero-reel-play-btn):not(#hero-reel-mute-btn):not(#project-search-clear):not(.modal-thumb-btn):not(#cmd-palette-trigger):not(#lang-toggle-btn):not(#theme-toggle-btn):not(.principio-tab-btn):not([role="tab"]):not(.footer-inline-btn):not(.a11y-pref-switch):not(.cmd-item):not(#cmd-palette-close)),
    a.btn:where(:not([class*="bg-primary"]):not([class*="bg-white"])),
    a.agency-btn:where(:not([class*="bg-primary"]):not([class*="bg-white"])),
    .filter-pill:not(.active),
    .filter-tab:not(.active) {{
      background-color: var(--color-bg) !important;
      border-color: var(--color-border) !important;
    }}
    button:where(:not([class*="bg-primary"]):not([class*="bg-white"]):not(:disabled):not(#hero-reel-play-btn):not(#hero-reel-mute-btn):not(#project-search-clear):not(.modal-thumb-btn):not(#cmd-palette-trigger):not(#lang-toggle-btn):not(#theme-toggle-btn):not(.principio-tab-btn):not([role="tab"]):not(.footer-inline-btn):not(.a11y-pref-switch):not(.cmd-item):not(#cmd-palette-close)):hover,
    button:where(:not([class*="bg-primary"]):not([class*="bg-white"]):not(:disabled):not(#hero-reel-play-btn):not(#hero-reel-mute-btn):not(#project-search-clear):not(.modal-thumb-btn):not(#cmd-palette-trigger):not(#lang-toggle-btn):not(#theme-toggle-btn):not(.principio-tab-btn):not([role="tab"]):not(.footer-inline-btn):not(.a11y-pref-switch):not(.cmd-item):not(#cmd-palette-close)):hover *,
    a[class*="bg-surface"]:hover,
    a.agency-btn:where(:not([class*="bg-primary"]):not([class*="bg-white"])):hover,
    .filter-pill:not(.active):hover,
    .filter-tab:not(.active):hover {{
      border-color: rgba(230, 57, 70, 0.55) !important;
      background-color: var(--color-surface-raised) !important;
      color: var(--color-text-main) !important;
    }}
    body.theme-light .text-emerald-400,
    html.theme-light .text-emerald-400 {{
      color: #047857 !important;
    }}
    body.theme-light .text-amber-300,
    body.theme-light .text-amber-400,
    body.theme-light .text-amber-500,
    body.theme-light .text-\[\#CD7F32\],
    html.theme-light .text-amber-300,
    html.theme-light .text-amber-400,
    html.theme-light .text-amber-500,
    html.theme-light .text-\[\#CD7F32\] {{
      color: #92400E !important;
    }}
    body.theme-light .text-sky-400,
    html.theme-light .text-sky-400 {{
      color: #0369A1 !important;
    }}
    body.theme-light .text-slate-300,
    html.theme-light .text-slate-300 {{
      color: #334155 !important;
    }}
    body.theme-light #trinca-model-stage .text-white,
    html.theme-light #trinca-model-stage .text-white {{
      color: #FFFFFF !important;
    }}
    body.theme-light #trinca-model-stage .text-titanium-400,
    html.theme-light #trinca-model-stage .text-titanium-400 {{
      color: #CBD5E1 !important;
    }}
    body.theme-light .text-titanium-200,
    body.theme-light .text-titanium-300 {{
      color: var(--color-text-muted) !important;
    }}
    body.theme-light .text-titanium-400,
    body.theme-light .text-titanium-500,
    body.theme-light .text-titanium-600 {{
      color: var(--color-text-subtle) !important;
    }}
    body.theme-light .bg-surface,
    body.theme-light .bg-surface\/90,
    body.theme-light .bg-surface\/70,
    body.theme-light .bg-surface\/50,
    body.theme-light .bg-\[\#08090C\],
    body.theme-light .bg-\[\#0D0E12\],
    body.theme-light .bg-\[\#0F1117\] {{
      background-color: var(--color-surface) !important;
    }}
    body.theme-light .bg-surface-raised {{
      background-color: var(--color-surface-raised) !important;
    }}
    body.theme-light .bg-surface-raised\/90,
    body.theme-light .bg-surface-raised\/80,
    body.theme-light .bg-surface-raised\/60 {{
      background-color: var(--color-surface-raised) !important;
    }}
    body.theme-light .border-surface-border,
    body.theme-light .border-white\/10,
    body.theme-light .border-white\/15,
    body.theme-light .border-white\/20 {{
      border-color: var(--color-border) !important;
    }}
    body.theme-light #main-header,
    body.theme-light .bg-background\/95,
    body.theme-light .bg-background\/90 {{
      background-color: var(--color-navbg) !important;
      border-bottom-color: var(--color-border) !important;
    }}
    body.theme-light #mobile-dock {{
      background-color: var(--color-navbg) !important;
      border-top-color: var(--color-border) !important;
      box-shadow: 0 -6px 24px rgba(0, 0, 0, 0.08) !important;
    }}
    body.theme-light #mobile-dock a {{
      color: var(--color-text-subtle);
    }}
    body.theme-light #mobile-dock a.mobile-dock-active,
    body.theme-light #mobile-dock a.mobile-dock-active * {{
      color: var(--color-primary) !important;
      background: transparent !important;
      border: none !important;
    }}
    body.theme-light #robot-modal > div {{
      border-color: var(--color-border) !important;
      color: var(--color-text-main) !important;
    }}
    body.theme-light input,
    body.theme-light textarea,
    body.theme-light select {{
      background-color: #FFFFFF !important;
      color: var(--color-text-main) !important;
      border-color: var(--color-border) !important;
    }}
    body.theme-light #canvas-radial-overlay {{
      background: radial-gradient(ellipse at center, transparent 40%, rgba(246,248,250,0.85) 100%) !important;
    }}

    /* Midnight / OLED Overrides */
    body.theme-midnight, body.theme-dark.theme-midnight {{
      background-color: #000000 !important;
    }}
    body.theme-midnight .bg-\[\#0E1221\],
    body.theme-midnight .bg-\[\#08090C\],
    body.theme-midnight .bg-\[\#0D0E12\],
    body.theme-midnight .bg-surface {{
      background-color: #050505 !important;
    }}
    body.theme-midnight .bg-surface-raised {{
      background-color: #0A0A0A !important;
    }}
    body.theme-midnight #main-header,
    body.theme-midnight #mobile-dock {{
      background-color: rgba(0, 0, 0, 0.95) !important;
    }}
    body.theme-midnight #canvas-radial-overlay {{
      background: radial-gradient(ellipse at center, transparent 40%, rgba(0,0,0,0.94) 100%) !important;
    }}

    /* Gate 62: Root has overflow-x: clip on both html and body: never hidden */
    html, body {{
      background-color: var(--color-bg);
      color: var(--color-text-main);
      font-family: var(--font-sans);
      overflow-x: clip;
      margin: 0;
      padding: 0;
      -webkit-font-smoothing: antialiased;
    }}

    /* Gate 63: Display headers wrap inside long words via overflow-wrap: anywhere; min-width: 0 */
    h1, h2, h3, h4, .font-display {{
      overflow-wrap: anywhere;
      min-width: 0;
      word-break: break-word;
    }}

    /* Gate 59: No two-line clickable text on mobile: buttons, primary nav links, footer links */
    .touch-target, .agency-btn, nav a, footer a, .filter-pill {{
      white-space: nowrap;
      min-height: 44px;
      display: inline-flex;
      align-items: center;
      justify-content: center;
    }}

    ::selection {{
      background-color: var(--color-primary);
      color: #FFFFFF;
    }}

    ::-webkit-scrollbar {{
      width: 6px;
    }}
    ::-webkit-scrollbar-track {{
      background: var(--color-bg);
    }}
    ::-webkit-scrollbar-thumb {{
      background: var(--color-border);
      border-radius: 3px;
    }}
    ::-webkit-scrollbar-thumb:hover {{
      background: var(--color-primary);
    }}

    /* Hover & Active micro-interactions - Clean, no glowing slop */
    .agency-card {{
      transition: transform 0.25s cubic-bezier(0.16, 1, 0.3, 1), border-color 0.2s ease, box-shadow 0.25s ease;
    }}
    .agency-card:hover {{
      transform: translateY(-2px);
      border-color: var(--color-border-hover);
      box-shadow: 0 8px 20px -6px rgba(0, 0, 0, 0.6);
    }}
    .agency-btn {{
      transition: transform 0.15s cubic-bezier(0.16, 1, 0.3, 1), background-color 0.2s ease, border-color 0.2s ease;
    }}
    .agency-btn:active {{
      transform: scale(0.98);
    }}
    .agency-img-frame img {{
      transition: transform 0.4s cubic-bezier(0.16, 1, 0.3, 1);
    }}
    .agency-img-frame:hover img {{
      transform: scale(1.025);
    }}

    /* Tactile button compression (Micro-interaction 6.4) */
    button:active, .interactive:active, a.touch-target:active, .project-card:active {{
      transform: scale(0.98);
      transition: transform 80ms cubic-bezier(0.2, 0.8, 0.2, 1);
    }}

    /* Ergonomia Mobile: Prevenir auto-zoom em inputs no iOS Safari (Regra 7.1) */
    @media (max-width: 640px) {{
      input, select, textarea {{
        font-size: 16px !important;
      }}
    }}

    /* Bottom-sheet slide animation (Regra 7.2) */
    @keyframes bottomSheetSlide {{
      from {{
        transform: translateY(100%);
        opacity: 0;
      }}
      to {{
        transform: translateY(0);
        opacity: 1;
      }}
    }}
    .animate-bottom-sheet {{
      animation: bottomSheetSlide 350ms cubic-bezier(0.16, 1, 0.3, 1) forwards;
    }}

    /* Mobile Dock Active State (Regra 2.3) */
    @media (min-width: 768px) {{
      .md\:hidden, #mobile-dock {{
        display: none !important;
      }}
    }}
    .mobile-dock-active {{
      color: var(--color-primary) !important;
      background: transparent !important;
      border: none !important;
    }}
    .mobile-dock-active svg {{
      stroke: var(--color-primary) !important;
    }}

    /* Acordeons e gavetas expansíveis com CSS Grid fracionário (Regra 6.3) */
    .collapsible-wrapper {{
      display: grid;
      grid-template-rows: 0fr;
      transition: grid-template-rows 280ms cubic-bezier(0.16, 1, 0.3, 1);
    }}
    .collapsible-wrapper.open {{
      grid-template-rows: 1fr;
    }}
    .collapsible-content {{
      overflow: hidden;
    }}

    /* Accessibility: crisp focus rings for keyboard navigation */
    a:focus-visible, button:focus-visible, input:focus-visible, textarea:focus-visible, select:focus-visible {{
      outline: none;
      box-shadow: 0 0 0 2px var(--color-bg), 0 0 0 4px var(--color-primary);
    }}

    /* Sticker micro-interactions (Content sections only) */
    .sticker-hover {{
      transition: transform 0.3s cubic-bezier(0.34, 1.56, 0.64, 1), filter 0.3s ease;
    }}
    .sticker-hover:hover {{
      transform: scale(1.08) rotate(0deg) !important;
      filter: drop-shadow(0 15px 25px rgba(0, 0, 0, 0.6));
    }}

    /* ========================================================= */
    /* HERO GLITCH TEXT ENGINE (BEWARE OF THE DOG / ROTATING)    */
    /* ========================================================= */
    .hero-glitch-word {{
      position: relative;
      display: inline-block;
      text-transform: uppercase;
      font-weight: 900;
      letter-spacing: -0.02em;
      transition: color 150ms ease, filter 150ms ease;
    }}

    /* Red theme words (DOG, HEAVY, ROAR, TRINCA) */
    h1.font-display:not(#hero-title) {{
      line-height: 1.22 !important;
    }}
    section h2.font-display,
    section h3.font-display {{
      line-height: 1.26 !important;
    }}
    .hero-glitch-word.word-red {{
      color: #EC3136;
      text-shadow: 0 0 24px rgba(236, 49, 54, 0.5), 0 0 45px rgba(236, 49, 54, 0.25);
    }}
    .hero-glitch-word.word-white {{
      color: #FFFFFF;
      text-shadow: 0 0 20px rgba(255, 255, 255, 0.35);
    }}
    body.theme-light .hero-glitch-word.word-white {{
      color: #0F172A;
      text-shadow: none;
    }}

    /* Brazilian flag theme word (BRs: Verde e Amarelo do Brasil) */
    .hero-glitch-word.word-brasil,
    .text-brasil {{
      text-transform: none !important;
      background: linear-gradient(100deg, #00A859 0%, #00C853 42%, #FFDF00 58%, #FFD700 100%);
      -webkit-background-clip: text;
      -webkit-text-fill-color: transparent;
      display: inline-block;
      filter: drop-shadow(0 0 16px rgba(0, 200, 83, 0.45)) drop-shadow(0 0 24px rgba(255, 215, 0, 0.45));
    }}

    body.theme-light .hero-glitch-word.word-brasil,
    body.theme-light .text-brasil {{
      background: linear-gradient(100deg, #008744 0%, #008744 45%, #D49B00 55%, #D49B00 100%);
      -webkit-background-clip: text;
      -webkit-text-fill-color: transparent;
      filter: drop-shadow(0 0 4px rgba(0, 0, 0, 0.15));
    }}

    /* Active Glitch State */
    .hero-glitch-word.is-glitching {{
      animation: heroGlitchBurst 340ms steps(2, end) forwards;
    }}

    .hero-glitch-word.is-glitching::before,
    .hero-glitch-word.is-glitching::after {{
      content: attr(data-text);
      position: absolute;
      top: 0;
      left: 0;
      width: 100%;
      height: 100%;
      pointer-events: none;
    }}

    .hero-glitch-word.is-glitching::before {{
      left: 2px;
      text-shadow: -2px 0 #00ffff;
      clip-path: polygon(0 15%, 100% 15%, 100% 45%, 0 45%);
      animation: heroGlitchSlice1 340ms infinite linear alternate-reverse;
      opacity: 0.85;
    }}

    .hero-glitch-word.is-glitching::after {{
      left: -2px;
      text-shadow: -2px 0 #EC3136;
      clip-path: polygon(0 60%, 100% 60%, 100% 85%, 0 85%);
      animation: heroGlitchSlice2 340ms infinite linear alternate-reverse;
      opacity: 0.85;
    }}

    @keyframes heroGlitchBurst {{
      0% {{ transform: translate(0); }}
      20% {{ transform: translate(-3px, 1.5px) skewX(-2deg); }}
      40% {{ transform: translate(3px, -1.5px) skewX(2deg); filter: brightness(1.3); }}
      60% {{ transform: translate(-2px, -1px); }}
      80% {{ transform: translate(1px, 2px); }}
      100% {{ transform: translate(0); }}
    }}

    @keyframes heroGlitchSlice1 {{
      0% {{ clip-path: polygon(0 10%, 100% 10%, 100% 35%, 0 35%); transform: translate(-3px); }}
      50% {{ clip-path: polygon(0 40%, 100% 40%, 100% 65%, 0 65%); transform: translate(3px); }}
      100% {{ clip-path: polygon(0 70%, 100% 70%, 100% 90%, 0 90%); transform: translate(-2px); }}
    }}

    @keyframes heroGlitchSlice2 {{
      0% {{ clip-path: polygon(0 25%, 100% 25%, 100% 50%, 0 50%); transform: translate(3px); }}
      50% {{ clip-path: polygon(0 60%, 100% 60%, 100% 80%, 0 80%); transform: translate(-3px); }}
      100% {{ clip-path: polygon(0 5%, 100% 5%, 100% 20%, 0 20%); transform: translate(2px); }}
    }}

    /* ========================================================= */
    /* HERO COMPACT LAYOUT & REEL CONTAINER (ZERO SCROLL FIT)    */
    /* ========================================================= */
    #hero {{
      padding-top: 4.75rem !important;
      padding-bottom: 1.5rem !important;
      min-height: auto !important;
    }}

    .hero-reel-container {{
      position: relative;
      height: min(calc(100dvh - 6.5rem), 680px) !important;
      width: calc(min(calc(100dvh - 6.5rem), 680px) * 9 / 16) !important;
      max-width: 100% !important;
      aspect-ratio: 9 / 16;
      border-radius: 1.15rem;
      overflow: hidden;
      background-color: #0D0E12;
      border: 1px solid var(--color-border);
      box-shadow: 0 20px 44px rgba(0, 0, 0, 0.6);
      transition: border-color 0.25s ease, box-shadow 0.25s ease;
      flex-shrink: 0;
    }}
    .hero-reel-container:hover {{
      border-color: rgba(236, 49, 54, 0.45);
      box-shadow: 0 20px 44px rgba(236, 49, 54, 0.18);
    }}
    .hero-reel-top-overlay {{
      position: absolute;
      top: 0;
      left: 0;
      right: 0;
      padding: 0.85rem 0.9rem 0.5rem 0.9rem;
      background: linear-gradient(to bottom, rgba(0, 0, 0, 0.85) 0%, rgba(0, 0, 0, 0.45) 60%, transparent 100%);
      display: flex;
      align-items: center;
      justify-content: space-between;
      gap: 0.65rem;
      z-index: 20;
      pointer-events: auto;
    }}
    .hero-reel-bottom-overlay {{
      position: absolute;
      bottom: 0;
      left: 0;
      right: 0;
      padding: 0.5rem 0.9rem 0.9rem 0.9rem;
      background: linear-gradient(to top, rgba(0, 0, 0, 0.9) 0%, rgba(0, 0, 0, 0.6) 65%, transparent 100%);
      display: flex;
      flex-direction: column;
      gap: 0.65rem;
      z-index: 20;
      pointer-events: auto;
    }}
    .hero-reel-progress-track {{
      width: 100%;
      height: 3px;
      background: rgba(255, 255, 255, 0.25);
      border-radius: 9999px;
      overflow: hidden;
      cursor: pointer;
    }}
    .hero-reel-progress-fill {{
      height: 100%;
      background-color: #EC3136;
      border-radius: 9999px;
      transition: width 100ms linear;
    }}
    @media (max-width: 640px) {{
      .hero-reel-container {{
        width: 215px !important;
        max-width: 215px !important;
        height: 382px !important;
        max-height: 382px !important;
      }}
    }}
    @media (min-width: 1024px) and (max-height: 780px) {{
      #hero {{
        padding-top: 4.25rem !important;
        padding-bottom: 1rem !important;
      }}
      .hero-reel-container {{
        width: 225px !important;
        max-width: 225px !important;
        height: 400px !important;
        max-height: 400px !important;
      }}
    }}

    /* ========================================================= */
    /* INTRO SPLASH / PRELOADER (ESTILO THUNDERATZ)              */
    /* ========================================================= */
    #intro-preloader {{
      position: fixed;
      inset: 0;
      z-index: 9999;
      background-color: var(--color-bg, #08090C);
      display: flex;
      flex-direction: column;
      align-items: center;
      justify-content: center;
      gap: 1.5rem;
      transition: opacity 0.55s cubic-bezier(0.16, 1, 0.3, 1), transform 0.55s cubic-bezier(0.16, 1, 0.3, 1);
    }}
    #intro-preloader.is-done {{
      opacity: 0;
      transform: scale(1.03);
      pointer-events: none;
    }}
    .intro-logo-wrap {{
      position: relative;
      display: flex;
      align-items: center;
      justify-content: center;
      animation: introLogoIn 0.7s cubic-bezier(0.16, 1, 0.3, 1) forwards;
    }}
    .intro-logo-glow {{
      position: absolute;
      width: 260px;
      height: 120px;
      background: radial-gradient(circle, rgba(236, 49, 54, 0.28) 0%, transparent 70%);
      filter: blur(18px);
      pointer-events: none;
      animation: introGlowPulse 1.6s ease-in-out infinite alternate;
    }}
    .intro-logo-img {{
      position: relative;
      height: 54px;
      width: auto;
      object-fit: contain;
      filter: drop-shadow(0 0 18px rgba(236, 49, 54, 0.25));
    }}
    .intro-progress-track {{
      width: 180px;
      height: 2px;
      background: rgba(255, 255, 255, 0.08);
      border-radius: 9999px;
      overflow: hidden;
    }}
    body.theme-light .intro-progress-track {{
      background: rgba(15, 23, 42, 0.1);
    }}
    .intro-progress-bar {{
      height: 100%;
      width: 0%;
      background: linear-gradient(90deg, #EC3136, #FF474C);
      box-shadow: 0 0 10px rgba(236, 49, 54, 0.6);
      animation: introBarFill 0.9s cubic-bezier(0.16, 1, 0.3, 1) forwards;
    }}
    @keyframes introLogoIn {{
      0% {{ opacity: 0; transform: scale(0.9) translateY(8px); }}
      100% {{ opacity: 1; transform: scale(1) translateY(0); }}
    }}
    @keyframes introGlowPulse {{
      0% {{ opacity: 0.55; transform: scale(0.95); }}
      100% {{ opacity: 1; transform: scale(1.08); }}
    }}
    @keyframes introBarFill {{
      0% {{ width: 0%; }}
      100% {{ width: 100%; }}
    }}
    @media (prefers-reduced-motion: reduce) {{
      #intro-preloader {{ transition: opacity 0.2s ease; }}
      .intro-logo-wrap, .intro-logo-glow, .intro-progress-bar {{ animation: none; width: 100%; }}
    }}

    /* HIGH-CONTRAST SECONDARY TEXT OVERRIDES (DARK & MIDNIGHT >= 4.5:1) */
    html.theme-dark .text-titanium-400,
    html.theme-midnight .text-titanium-400 {{
      color: #A6B0C0 !important;
    }}
    html.theme-dark .text-titanium-500,
    html.theme-dark .text-titanium-600,
    html.theme-midnight .text-titanium-500,
    html.theme-midnight .text-titanium-600 {{
      color: #94A0B4 !important;
    }}

    /* GARANTIA GLOBAL: BOTÕES COLORIDOS E ABAS ATIVAS SEMPRE COM TEXTO BRANCO EM TODOS OS TEMAS */
    .bg-primary,
    .bg-primary *,
    .filter-pill.active,
    .filter-pill.active *,
    .principio-tab-btn.active-principio-tab,
    .principio-tab-btn.active-principio-tab *,
    [role="tab"][aria-selected="true"],
    [role="tab"][aria-selected="true"] *,
    a.bg-primary,
    button.bg-primary,
    body.theme-light .bg-primary,
    body.theme-light .bg-primary *,
    body.theme-light .filter-pill.active,
    body.theme-light .filter-pill.active *,
    body.theme-light .principio-tab-btn.active-principio-tab,
    body.theme-light .principio-tab-btn.active-principio-tab *,
    body.theme-light [role="tab"][aria-selected="true"],
    body.theme-light [role="tab"][aria-selected="true"] *,
    body.theme-light a.bg-primary,
    body.theme-light button.bg-primary,
    html.theme-light .bg-primary,
    html.theme-light .bg-primary * {{
      color: #FFFFFF !important;
    }}

    /* HERO METRICS CARDS (BIOPULSE HOVER + COUNT-UP, ZERO ROUNDED BOXES) */
    .hero-metric-card {{
      position: relative;
      padding: 1rem 0.75rem;
      border-radius: 0;
      overflow: hidden;
      transition: transform 0.35s cubic-bezier(0.16, 1, 0.3, 1), background-color 0.35s ease;
    }}
    .hero-metric-card::before {{
      content: '';
      position: absolute;
      top: 0;
      left: 0;
      right: 0;
      height: 2px;
      background: linear-gradient(90deg, #EC3136, rgba(236, 49, 54, 0.15));
      transform: scaleX(0);
      transform-origin: left;
      transition: transform 0.35s cubic-bezier(0.16, 1, 0.3, 1);
    }}
    .hero-metric-card:hover {{
      transform: translateY(-3px);
      background-color: rgba(255, 255, 255, 0.025);
    }}
    body.theme-light .hero-metric-card:hover {{
      background-color: rgba(15, 23, 42, 0.025);
    }}
    .hero-metric-card:hover::before {{
      transform: scaleX(1);
    }}
    .hero-metric-card:hover .hero-metric-val {{
      color: #EC3136 !important;
    }}
    .hero-metric-val {{
      transition: color 0.25s ease;
    }}

    /* ========================================================= */
    /* ANTI-SLOP EDITORIAL SURFACES (ZERO GENERIC ROUNDED BOXES) */
    /* ========================================================= */
    section:not(#hero) .rounded-xl,
    section:not(#hero) .rounded-2xl {{
      border-radius: 0 !important;
      box-shadow: none !important;
    }}

    .border-surface-border,
    .border-surface-border\/70,
    .border-surface-border\/60 {{
      border-color: var(--color-border) !important;
    }}

    section:not(#hero) .border.border-surface-border {{
      border-color: transparent !important;
    }}

    section:not(#hero) .project-card:hover {{
      background-color: rgba(255, 255, 255, 0.025) !important;
      border-top-color: #EC3136 !important;
    }}
    body.theme-light section:not(#hero) .project-card:hover {{
      background-color: rgba(15, 23, 42, 0.025) !important;
    }}

    /* ROBÔS APOSENTADOS: FOTO EM PRETO E BRANCO NO CARD + SELO DE APOSENTADO */
    .project-card[data-retired="true"] .agency-img-frame img {{
      filter: grayscale(100%) contrast(1.04) !important;
      transition: filter 0.35s ease, transform 0.5s ease-out;
    }}
    .card-top-right-badges {{
      position: absolute;
      top: 0.75rem;
      right: 0.75rem;
      left: auto;
      display: inline-flex;
      flex-direction: row;
      align-items: center;
      gap: 0.375rem;
      z-index: 2;
      pointer-events: none;
    }}
    .card-top-right-badges > span,
    .retired-badge {{
      display: inline-flex;
      align-items: center;
      font-family: 'JetBrains Mono', ui-monospace, SFMono-Regular, Menlo, monospace;
      font-size: 10px;
      line-height: 1.25;
      font-weight: 700;
      text-transform: uppercase;
      letter-spacing: 0.05em;
      padding: 0.1875rem 0.5rem;
      border-radius: 0.25rem;
      white-space: nowrap;
      flex-shrink: 0;
    }}
    .card-badge-3d {{
      background-color: #EC3136 !important;
      color: #FFFFFF !important;
      box-shadow: 0 2px 6px rgba(0, 0, 0, 0.35);
    }}
    .retired-badge {{
      background-color: rgba(15, 23, 42, 0.9) !important;
      color: #E2E8F0 !important;
      border: 1px solid rgba(148, 163, 184, 0.48) !important;
      backdrop-filter: blur(6px);
      -webkit-backdrop-filter: blur(6px);
    }}
    html.theme-light .retired-badge,
    body.theme-light .retired-badge {{
      background-color: rgba(241, 245, 249, 0.95) !important;
      color: #334155 !important;
      border-color: rgba(100, 116, 139, 0.45) !important;
    }}

    /* Ocultar foto de fundo do Hero no modo claro */
    body.theme-light #hero-bg-photo {{
      display: none !important;
    }}

    /* ========================================================= */
    /* SPA VIEW-SWITCHING ARCHITECTURE (INSTANT ZERO-RELOAD)     */
    /* ========================================================= */
    .spa-view {{
      display: none !important;
      opacity: 0;
      transition: opacity 0.28s cubic-bezier(0.16, 1, 0.3, 1);
    }}
    .spa-view.is-active {{
      display: block !important;
      opacity: 1;
    }}
    #hero.spa-view.is-active {{
      display: flex !important;
      flex-direction: column !important;
    }}
    .nav-link-active {{
      color: #FFFFFF !important;
      border-bottom: 2px solid #EC3136;
    }}
    body.theme-light .nav-link-active {{
      color: #0F172A !important;
    }}

    /* LOGO NO TEMA CLARO: TEXTO PRETO MANTENDO O SÍMBOLO VERMELHO */
    html.theme-light img[src*="logo_inline.png"],
    body.theme-light img[src*="logo_inline.png"] {{
      filter: invert(1) hue-rotate(180deg) contrast(1.08);
    }}

    /* LIQUID GLASS HEADER COM BLUR E CONTRASTE */
    #main-header {{
      background-color: rgba(14, 18, 33, 0.62) !important;
      backdrop-filter: blur(18px) saturate(180%) !important;
      -webkit-backdrop-filter: blur(18px) saturate(180%) !important;
      box-shadow: 0 8px 32px rgba(0, 0, 0, 0.35), inset 0 -1px 0 rgba(255, 255, 255, 0.08) !important;
    }}
    html.theme-midnight #main-header,
    body.theme-midnight #main-header {{
      background-color: rgba(0, 0, 0, 0.78) !important;
      box-shadow: 0 8px 32px rgba(0, 0, 0, 0.55), inset 0 -1px 0 rgba(255, 255, 255, 0.1) !important;
    }}
    html.theme-light #main-header,
    body.theme-light #main-header {{
      background-color: rgba(246, 248, 250, 0.82) !important;
      box-shadow: 0 4px 24px rgba(15, 23, 42, 0.06), inset 0 -1px 0 rgba(15, 23, 42, 0.08) !important;
    }}

    /* LIQUID GLASS NOS CARDS (MENOS OPACO NO ESCURO, PRETO OLED NO MEIA-NOITE) */
    .project-card,
    .agency-card,
    section .bg-surface\/90,
    section .bg-surface {{
      background-color: rgba(22, 27, 51, 0.56) !important;
      backdrop-filter: blur(18px) saturate(180%) !important;
      -webkit-backdrop-filter: blur(18px) saturate(180%) !important;
    }}
    html.theme-midnight .project-card,
    body.theme-midnight .project-card,
    html.theme-midnight .agency-card,
    body.theme-midnight .agency-card,
    html.theme-midnight section .bg-surface\/90,
    body.theme-midnight section .bg-surface\/90,
    html.theme-midnight section .bg-surface,
    body.theme-midnight section .bg-surface,
    html.theme-midnight .tier-card,
    body.theme-midnight .tier-card,
    html.theme-midnight .area-card,
    body.theme-midnight .area-card,
    html.theme-midnight .hero-metrics-glass,
    body.theme-midnight .hero-metrics-glass {{
      background-color: rgba(8, 8, 10, 0.72) !important;
    }}
    html.theme-light .project-card,
    body.theme-light .project-card,
    html.theme-light .agency-card,
    body.theme-light .agency-card,
    html.theme-light section .bg-surface\/90,
    body.theme-light section .bg-surface\/90,
    html.theme-light section .bg-surface\/70,
    body.theme-light section .bg-surface\/70,
    html.theme-light section .bg-surface,
    body.theme-light section .bg-surface {{
      background-color: rgba(255, 255, 255, 0.84) !important;
      backdrop-filter: blur(18px) saturate(180%) !important;
      -webkit-backdrop-filter: blur(18px) saturate(180%) !important;
    }}
    html.theme-light #contato .bg-surface-raised\/80,
    body.theme-light #contato .bg-surface-raised\/80,
    html.theme-light #contato .bg-surface-raised\/60,
    body.theme-light #contato .bg-surface-raised\/60 {{
      background-color: rgba(255, 255, 255, 0.92) !important;
      backdrop-filter: blur(16px) saturate(180%) !important;
      -webkit-backdrop-filter: blur(16px) saturate(180%) !important;
      box-shadow: 0 4px 18px rgba(15, 23, 42, 0.05) !important;
    }}

    /* CARDS DE PARCERIA: LIQUID GLASS SEM BORDA SÓLIDA + BORDA ANIMADA POR NÍVEL NO HOVER */
    .tier-card {{
      background-color: rgba(22, 27, 51, 0.56) !important;
      backdrop-filter: blur(18px) saturate(180%) !important;
      -webkit-backdrop-filter: blur(18px) saturate(180%) !important;
      border: 1px solid transparent !important;
      transition: transform 0.25s cubic-bezier(0.22, 1, 0.36, 1), border-color 0.25s ease, box-shadow 0.25s ease !important;
    }}
    html.theme-light .tier-card,
    body.theme-light .tier-card {{
      background-color: rgba(246, 248, 250, 0.84) !important;
    }}
    .tier-card.tier-apoio:hover {{
      border-color: rgba(255, 255, 255, 0.85) !important;
      box-shadow: 0 0 24px rgba(255, 255, 255, 0.12) !important;
    }}
    body.theme-light .tier-card.tier-apoio:hover {{
      border-color: rgba(15, 23, 42, 0.75) !important;
      box-shadow: 0 0 24px rgba(15, 23, 42, 0.1) !important;
    }}
    .diamond-sponsors-grid {{
      display: grid;
      grid-template-columns: repeat(1, minmax(0, 1fr));
      gap: 1.25rem;
    }}
    @media (min-width: 640px) {{
      .diamond-sponsors-grid {{
        grid-template-columns: repeat(3, minmax(0, 1fr));
      }}
    }}
    .diamond-sponsor-card {{
      display: flex;
      flex-direction: column;
      align-items: center;
      justify-content: center;
      text-align: center;
      padding: 1.75rem 1.5rem 1.35rem 1.5rem;
      min-height: 148px;
      border-radius: 0.75rem;
      border: 1px solid var(--color-border);
      text-decoration: none;
      transition: all 0.25s cubic-bezier(0.22, 1, 0.36, 1);
    }}
    .diamond-sponsor-logo-box {{
      height: 58px;
      width: 100%;
      display: flex;
      align-items: center;
      justify-content: center;
      margin-bottom: 1.15rem;
    }}
    .diamond-sponsor-logo-box img {{
      max-height: 52px;
      width: auto;
      max-width: 210px;
      object-fit: contain;
    }}
    .diamond-sponsor-card .sponsor-name {{
      font-size: 0.75rem;
      line-height: 1rem;
      font-family: var(--font-mono);
      letter-spacing: 0.04em;
      transition: color 0.2s ease;
    }}
    /* UFCI-MG dynamic logo swap per background / theme */
    .logo-ufcimg-light {{
      display: none !important;
    }}
    .logo-ufcimg-dark {{
      display: block !important;
    }}
    /* Dark & Midnight themes: card hovers to white background */
    body.theme-dark:not(.theme-midnight) .diamond-sponsor-card:hover,
    body.theme-midnight .diamond-sponsor-card:hover {{
      background-color: #FFFFFF !important;
      border-color: #FFFFFF !important;
      box-shadow: 0 16px 36px rgba(0, 0, 0, 0.38) !important;
      transform: translateY(-2px);
    }}
    body.theme-dark:not(.theme-midnight) .diamond-sponsor-card:hover .sponsor-name,
    body.theme-midnight .diamond-sponsor-card:hover .sponsor-name {{
      color: #0E1221 !important;
    }}
    body.theme-dark:not(.theme-midnight) .diamond-sponsor-card:hover .logo-ufcimg-dark,
    body.theme-midnight .diamond-sponsor-card:hover .logo-ufcimg-dark {{
      display: none !important;
    }}
    body.theme-dark:not(.theme-midnight) .diamond-sponsor-card:hover .logo-ufcimg-light,
    body.theme-midnight .diamond-sponsor-card:hover .logo-ufcimg-light {{
      display: block !important;
    }}

    /* Light theme: default card is light, hover turns dark (#0E1221) */
    body.theme-light .diamond-sponsor-card {{
      background-color: #FFFFFF !important;
      border-color: rgba(15, 23, 42, 0.08) !important;
    }}
    body.theme-light .diamond-sponsor-card .logo-ufcimg-light {{
      display: block !important;
    }}
    body.theme-light .diamond-sponsor-card .logo-ufcimg-dark {{
      display: none !important;
    }}
    body.theme-light .diamond-sponsor-card .sponsor-name {{
      color: #475569 !important;
    }}
    body.theme-light .diamond-sponsor-card:hover {{
      background-color: #0E1221 !important;
      border-color: #0E1221 !important;
      box-shadow: 0 16px 36px rgba(15, 23, 42, 0.22) !important;
      transform: translateY(-2px);
    }}
    body.theme-light .diamond-sponsor-card:hover .sponsor-name {{
      color: #FFFFFF !important;
    }}
    body.theme-light .diamond-sponsor-card:hover .logo-ufcimg-light {{
      display: none !important;
    }}
    body.theme-light .diamond-sponsor-card:hover .logo-ufcimg-dark {{
      display: block !important;
    }}
    .tier-card.tier-bronze:hover {{
      border-color: #CD7F32 !important;
      box-shadow: 0 0 24px rgba(205, 127, 50, 0.22) !important;
    }}
    .tier-card.tier-prata:hover {{
      border-color: #CBD5E1 !important;
      box-shadow: 0 0 24px rgba(203, 213, 225, 0.2) !important;
    }}
    body.theme-light .tier-card.tier-prata:hover {{
      border-color: #64748B !important;
    }}
    .tier-card.tier-ouro:hover {{
      border-color: #FACC15 !important;
      box-shadow: 0 0 26px rgba(250, 204, 21, 0.28) !important;
    }}
    .tier-card.tier-diamante:hover {{
      border-color: #38BDF8 !important;
      box-shadow: 0 0 28px rgba(56, 189, 248, 0.28) !important;
    }}
    .tier-card.tier-apoio:hover a[data-i18n="cota_select_btn"] {{
      background-color: #FFFFFF !important;
      color: #0F172A !important;
      border-color: #FFFFFF !important;
    }}
    body.theme-light .tier-card.tier-apoio:hover a[data-i18n="cota_select_btn"] {{
      background-color: #0F172A !important;
      color: #FFFFFF !important;
      border-color: #0F172A !important;
    }}
    .tier-card.tier-bronze:hover a[data-i18n="cota_select_btn"] {{
      background-color: #9A5B1D !important;
      color: #FFFFFF !important;
      border-color: #CD7F32 !important;
    }}
    .tier-card.tier-prata:hover a[data-i18n="cota_select_btn"] {{
      background-color: #475569 !important;
      color: #FFFFFF !important;
      border-color: #CBD5E1 !important;
    }}
    .tier-card.tier-ouro:hover a[data-i18n="cota_select_btn"] {{
      background-color: #EAB308 !important;
      color: #0F172A !important;
      border-color: #FACC15 !important;
    }}
    .tier-card.tier-diamante:hover a[data-i18n="cota_select_btn"] {{
      background-color: #0369A1 !important;
      color: #FFFFFF !important;
      border-color: #38BDF8 !important;
    }}

    /* Clockwise Perimeter Border Trace Animation (Left-to-Right Occasional Wave) */
    .tier-card {{
      position: relative !important;
    }}
    .tier-card.tier-apoio {{ --tier-trace-color: rgba(255, 255, 255, 0.9); }}
    body.theme-light .tier-card.tier-apoio {{ --tier-trace-color: rgba(15, 23, 42, 0.8); }}
    .tier-card.tier-bronze {{ --tier-trace-color: #CD7F32; }}
    .tier-card.tier-prata {{ --tier-trace-color: #CBD5E1; }}
    body.theme-light .tier-card.tier-prata {{ --tier-trace-color: #64748B; }}
    .tier-card.tier-ouro {{ --tier-trace-color: #FACC15; }}
    .tier-card.tier-diamante {{ --tier-trace-color: #38BDF8; }}

    .tier-border-trace {{
      position: absolute;
      inset: 0;
      width: 100%;
      height: 100%;
      pointer-events: none;
      z-index: 2;
      overflow: visible;
      border-radius: 0.75rem;
    }}
    .tier-border-trace rect {{
      fill: none;
      stroke: var(--tier-trace-color, #FFFFFF);
      stroke-width: 1.75;
      stroke-linecap: round;
      stroke-dasharray: 100 100;
      stroke-dashoffset: 100;
      opacity: 0;
    }}
    .tier-card:hover .tier-border-trace {{
      opacity: 0;
    }}
    .tier-card.is-tracing .tier-border-trace rect {{
      animation: tier-trace-cw 1.5s cubic-bezier(0.4, 0, 0.2, 1) forwards;
    }}
    @keyframes tier-trace-cw {{
      0% {{
        stroke-dashoffset: 100;
        opacity: 1;
      }}
      45% {{
        stroke-dashoffset: 0;
        opacity: 1;
      }}
      55% {{
        stroke-dashoffset: 0;
        opacity: 1;
      }}
      96% {{
        stroke-dashoffset: -100;
        opacity: 1;
      }}
      100% {{
        stroke-dashoffset: -100;
        opacity: 0;
      }}
    }}

    
    /* ========================================================= */
    /* DIVISION CARDS - HOVER & ANIMATED BORDER TRACE            */
    /* ========================================================= */
    .division-card {{
      transition: transform 0.35s cubic-bezier(0.22, 1, 0.36, 1), box-shadow 0.35s ease, border-color 0.35s ease !important;
      position: relative !important;
    }}
    .division-card:hover {{
      transform: translateY(-8px) scale(1.015) !important;
    }}
    .division-card.division-mecanica {{
      --division-trace-color: #EC3136;
    }}
    .division-card.division-mecanica:hover {{
      border-color: #EC3136 !important;
      box-shadow: 0 16px 36px -10px rgba(236, 49, 54, 0.35) !important;
    }}
    .division-card.division-eletronica {{
      --division-trace-color: #38BDF8;
    }}
    .division-card.division-eletronica:hover {{
      border-color: #38BDF8 !important;
      box-shadow: 0 16px 36px -10px rgba(56, 189, 248, 0.35) !important;
    }}
    .division-card.division-gestao {{
      --division-trace-color: #FFFFFF;
    }}
    .division-card.division-gestao:hover {{
      border-color: #FFFFFF !important;
      box-shadow: 0 16px 36px -10px rgba(255, 255, 255, 0.25) !important;
    }}

    .division-border-trace {{
      position: absolute;
      inset: 0;
      width: 100%;
      height: 100%;
      pointer-events: none;
      z-index: 2;
      overflow: visible;
      border-radius: 1rem;
    }}
    .division-border-trace rect {{
      fill: none;
      stroke: var(--division-trace-color, #FFFFFF);
      stroke-width: 2;
      stroke-linecap: round;
      stroke-dasharray: 100 100;
      stroke-dashoffset: 100;
      opacity: 0;
    }}
    .division-card:hover .division-border-trace {{
      opacity: 0;
    }}
    .division-card.is-tracing .division-border-trace rect {{
      animation: division-trace-cw 1.6s cubic-bezier(0.4, 0, 0.2, 1) forwards;
    }}
    @keyframes division-trace-cw {{
      0% {{
        stroke-dashoffset: 100;
        opacity: 1;
      }}
      45% {{
        stroke-dashoffset: 0;
        opacity: 1;
      }}
      55% {{
        stroke-dashoffset: 0;
        opacity: 1;
      }}
      96% {{
        stroke-dashoffset: -100;
        opacity: 1;
      }}
      100% {{
        stroke-dashoffset: -100;
        opacity: 0;
      }}
    }}

    /* ESTEIRA ANIMADA DE APOIADORES */
    @keyframes sponsor-marquee {{
      0% {{ transform: translateX(0); }}
      100% {{ transform: translateX(-50%); }}
    }}
    .sponsor-marquee-viewport {{
      overflow: hidden;
      mask-image: linear-gradient(to right, transparent, black 6%, black 94%, transparent);
      -webkit-mask-image: linear-gradient(to right, transparent, black 6%, black 94%, transparent);
    }}
    .sponsor-marquee-track {{
      display: flex;
      align-items: center;
      gap: 2.75rem;
      width: max-content;
      animation: sponsor-marquee 52s linear infinite;
    }}
    .sponsor-marquee-viewport:hover .sponsor-marquee-track {{
      animation-play-state: paused;
    }}
    body.theme-light .supporter-logo {{
      filter: invert(1) opacity(0.85);
    }}

    /* CARDS DE ÁREA (EQUIPE & PS): LIQUID GLASS + HOVER SCALE */
    .area-card {{
      background-color: rgba(22, 27, 51, 0.56) !important;
      backdrop-filter: blur(18px) saturate(180%) !important;
      -webkit-backdrop-filter: blur(18px) saturate(180%) !important;
      transition: transform 0.28s cubic-bezier(0.22, 1, 0.36, 1), border-color 0.25s ease, box-shadow 0.25s ease !important;
    }}
    html.theme-light .area-card,
    body.theme-light .area-card {{
      background-color: rgba(246, 248, 250, 0.84) !important;
    }}
    .area-card:hover {{
      transform: scale(1.025) translateY(-4px) !important;
      border-color: rgba(236, 49, 54, 0.45) !important;
      box-shadow: 0 18px 40px rgba(0, 0, 0, 0.32) !important;
    }}
    .area-card img {{
      width: 20px !important;
      height: 20px !important;
      min-width: 20px !important;
      max-width: 20px !important;
      max-height: 20px !important;
      object-fit: contain !important;
      flex-shrink: 0 !important;
      display: block !important;
    }}
    .area-card .grid {{
      row-gap: 0.875rem !important;
      column-gap: 1.25rem !important;
      margin-top: 0.5rem !important;
    }}
    .area-card .grid > div {{
      gap: 0.625rem !important;
    }}
    /* Garantia global de espaçamento vertical (classes space-y ausentes no CSS pré-compilado) */
    .space-y-1 > * + * {{ margin-top: 0.375rem !important; }}
    .space-y-2\.5 > * + * {{ margin-top: 0.625rem !important; }}
    .space-y-5 > * + * {{ margin-top: 1.25rem !important; }}
    .space-y-6 > * + * {{ margin-top: 1.5rem !important; }}
    .space-y-8 > * + * {{ margin-top: 2rem !important; }}
    /* Mínimo absoluto de 12px para acessibilidade e legibilidade em rótulos */
    .text-\[10px\],
    .text-\[11px\] {{
      font-size: 0.75rem !important;
    }}
    body.theme-light .sw-invert {{
      filter: invert(1);
    }}
    /* WCAG 2.2 AA: texto vermelho em fundo escuro precisa >= 4.5:1, e bg-primary usa #D62429 (>= 4.79:1 com branco) */
    .bg-primary {{
      background-color: var(--color-primary) !important;
    }}
    .text-primary {{
      color: #FF6B6E !important;
    }}
    body.theme-light .text-primary {{
      color: #C81E23 !important;
    }}
    /* Touch target >= 44px para CTAs */
    a[href*="instagram.com/trincabotz"] {{
      min-height: 44px;
    }}
    #project-search-input::placeholder {{
      color: #CBD5E1 !important;
      opacity: 1 !important;
    }}
    body.theme-light #project-search-input::placeholder {{
      color: #475569 !important;
      opacity: 1 !important;
    }}
    .hero-metrics-glass {{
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
    }}
    html.theme-light .hero-metrics-glass,
    body.theme-light .hero-metrics-glass {{
      background-color: rgba(246, 248, 250, 0.84);
    }}

    /* ========================================================= */
    /* ROBOT MODAL & GALLERY (LIQUID GLASS LIKE PROJECT CARDS)   */
    /* ========================================================= */
    #robot-modal {{
      position: fixed;
      inset: 0;
      z-index: 60;
      align-items: center;
      justify-content: center;
      padding: 1rem;
      overscroll-behavior: contain !important;
      background: rgba(4, 6, 12, 0.72) !important;
      backdrop-filter: blur(16px) !important;
      -webkit-backdrop-filter: blur(16px) !important;
    }}
    #robot-modal > div:last-child {{
      max-height: 90vh !important;
      width: 100% !important;
      max-width: 72rem !important;
      overflow-y: auto !important;
      overscroll-behavior: contain !important;
      background-color: rgba(22, 27, 51, 0.58) !important;
      background-image: radial-gradient(circle at 15% 15%, rgba(236, 49, 54, 0.08), transparent 45%),
                        radial-gradient(circle at 85% 85%, rgba(56, 189, 248, 0.05), transparent 45%) !important;
      backdrop-filter: blur(28px) saturate(190%) !important;
      -webkit-backdrop-filter: blur(28px) saturate(190%) !important;
      border: 1px solid rgba(255, 255, 255, 0.12) !important;
      box-shadow: 0 32px 80px -12px rgba(0, 0, 0, 0.75),
                  0 0 0 1px rgba(255, 255, 255, 0.05) inset,
                  0 1px 0 rgba(255, 255, 255, 0.18) inset !important;
      border-radius: 1rem !important;
    }}
    html.theme-midnight #robot-modal > div:last-child,
    body.theme-midnight #robot-modal > div:last-child {{
      background-color: rgba(8, 8, 10, 0.76) !important;
      background-image: radial-gradient(circle at 15% 15%, rgba(236, 49, 54, 0.06), transparent 45%) !important;
      backdrop-filter: blur(32px) saturate(200%) !important;
      -webkit-backdrop-filter: blur(32px) saturate(200%) !important;
      border: 1px solid rgba(255, 255, 255, 0.14) !important;
      box-shadow: 0 32px 80px -12px rgba(0, 0, 0, 0.95),
                  0 1px 0 rgba(255, 255, 255, 0.14) inset !important;
    }}
    html.theme-light #robot-modal > div:last-child,
    body.theme-light #robot-modal > div:last-child {{
      background-color: rgba(246, 248, 250, 0.85) !important;
      background-image: radial-gradient(circle at 15% 15%, rgba(236, 49, 54, 0.04), transparent 45%) !important;
      backdrop-filter: blur(28px) saturate(190%) !important;
      -webkit-backdrop-filter: blur(28px) saturate(190%) !important;
      border: 1px solid rgba(15, 23, 42, 0.10) !important;
      box-shadow: 0 32px 80px -12px rgba(15, 23, 42, 0.20),
                  0 1px 0 rgba(255, 255, 255, 0.9) inset !important;
    }}
    #modal-showcase-img {{
      width: 100% !important;
      height: 320px !important;
      object-fit: cover !important;
      display: block !important;
    }}
    .modal-thumb-btn {{
      width: 76px !important;
      height: 54px !important;
      flex-shrink: 0 !important;
      overflow: hidden !important;
      padding: 0 !important;
    }}
    .modal-thumb-btn img {{
      width: 100% !important;
      height: 100% !important;
      object-fit: cover !important;
      display: block !important;
    }}

    /* ==========================================
       ANIMATION & INTERACTION SPEC + COMMAND PALETTE + LEGAL DESIGN
       ========================================== */
    :root {{
      --ease-natural: cubic-bezier(0.16, 1, 0.3, 1);
      --ease-switch: cubic-bezier(0.4, 0, 0.2, 1);
    }}

    @media (prefers-reduced-motion: reduce) {{
      *, *::before, *::after {{
        animation-duration: 0.01ms !important;
        animation-iteration-count: 1 !important;
        transition-duration: 0.01ms !important;
        scroll-behavior: auto !important;
      }}
    }}

    @keyframes modal-scale-in {{
      from {{
        opacity: 0;
        transform: scale(0.96) translateY(8px);
      }}
      to {{
        opacity: 1;
        transform: scale(1) translateY(0);
      }}
    }}

    .modal-animate-in {{
      animation: modal-scale-in 0.25s var(--ease-natural) forwards;
      will-change: transform, opacity;
    }}

    /* Pointer-only hover lifts (ANIMATION_AND_INTERACTION_SPEC §3 & §5) */
    @media (hover: hover) and (pointer: fine) {{
      .agency-btn:hover,
      a.bg-primary:hover,
      button.bg-primary:hover {{
        transform: translateY(-1.5px);
        box-shadow: 0 4px 12px rgba(211, 37, 45, 0.25);
      }}
      .project-card:hover,
      .agency-card:hover {{
        transform: translateY(-2px);
        box-shadow: 0 8px 24px -4px rgba(0, 0, 0, 0.28);
      }}
    }}

    .agency-btn:active,
    a.bg-primary:active,
    button.bg-primary:active {{
      transform: translateY(0.5px) scale(0.98) !important;
    }}

    /* Command Palette (MENU_AND_SEARCH_SYSTEM_SPEC §3 · Wide Kanban Grid) */
    #cmd-palette-modal {{
      backdrop-filter: blur(12px);
      -webkit-backdrop-filter: blur(12px);
      padding: 2rem 1rem;
      align-items: center;
      justify-content: center;
      overscroll-behavior: contain;
    }}
    #cmd-palette-dialog {{
      width: min(920px, 94vw);
      max-height: calc(100dvh - 4rem);
      display: flex;
      flex-direction: column;
      overflow: hidden;
      background: #101423;
      border: 1px solid rgba(255, 255, 255, 0.14);
      box-shadow: 0 24px 64px rgba(0, 0, 0, 0.72);
    }}
    html.theme-midnight #cmd-palette-dialog,
    body.theme-midnight #cmd-palette-dialog {{
      background: #050507;
      border-color: rgba(255, 255, 255, 0.18);
    }}
    html.theme-light #cmd-palette-dialog,
    body.theme-light #cmd-palette-dialog {{
      background: #FFFFFF;
      border-color: rgba(15, 23, 42, 0.14);
      color: #0F172A;
      box-shadow: 0 24px 64px rgba(15, 23, 42, 0.18);
    }}
    #cmd-palette-input {{
      outline: none !important;
      box-shadow: none !important;
      border: none !important;
      background: transparent !important;
    }}
    #cmd-palette-results {{
      flex: 1 1 auto;
      min-height: 0;
      overflow-y: auto;
      overscroll-behavior: contain;
      padding: 1.25rem;
    }}
    .cmd-kanban-grid {{
      display: grid;
      grid-template-columns: repeat(1, minmax(0, 1fr));
      gap: 0.75rem;
    }}
    @media (min-width: 640px) {{
      .cmd-kanban-grid {{
        grid-template-columns: repeat(2, minmax(0, 1fr));
      }}
    }}
    @media (min-width: 768px) {{
      .cmd-kanban-grid {{
        grid-template-columns: repeat(3, minmax(0, 1fr));
      }}
    }}
    @media (min-width: 1024px) {{
      .cmd-kanban-grid {{
        grid-template-columns: repeat(4, minmax(0, 1fr));
      }}
    }}
    .cmd-item {{
      display: flex;
      flex-direction: column;
      align-items: flex-start;
      justify-content: space-between;
      gap: 0.65rem;
      width: 100%;
      min-height: 112px;
      padding: 0.875rem;
      border-radius: 0.75rem;
      border: 1px solid rgba(255, 255, 255, 0.08);
      background: rgba(255, 255, 255, 0.03);
      text-align: left;
      transition: background-color 140ms var(--ease-natural), border-color 140ms var(--ease-natural), transform 140ms var(--ease-natural);
      cursor: pointer;
    }}
    .cmd-item:hover,
    .cmd-item.is-selected {{
      background: rgba(214, 36, 41, 0.14) !important;
      border-color: rgba(214, 36, 41, 0.55) !important;
      color: #FFFFFF;
    }}
    .cmd-icon-box {{
      display: inline-flex;
      align-items: center;
      justify-content: center;
      background: transparent;
      border: none;
      color: #FF4D58;
      flex-shrink: 0;
    }}
    html.theme-light .cmd-item,
    body.theme-light .cmd-item {{
      background: #F8FAFC !important;
      border-color: rgba(15, 23, 42, 0.1) !important;
      color: #0F172A !important;
    }}
    html.theme-light .cmd-item:hover,
    html.theme-light .cmd-item.is-selected,
    body.theme-light .cmd-item:hover,
    body.theme-light .cmd-item.is-selected {{
      background: rgba(200, 30, 35, 0.08) !important;
      border-color: rgba(200, 30, 35, 0.45) !important;
      color: #0F172A !important;
    }}
    html.theme-light .cmd-icon-box,
    body.theme-light .cmd-icon-box {{
      background: transparent;
      border: none;
      color: #C81E23;
    }}
    .cmd-kbd {{
      display: inline-flex;
      align-items: center;
      justify-content: center;
      padding: 2px 7px;
      border-radius: 6px;
      border: 1px solid rgba(255, 255, 255, 0.16);
      background: rgba(255, 255, 255, 0.06);
      font-size: 11px;
      line-height: 1.2;
      font-family: var(--font-mono);
    }}
    html.theme-light .cmd-kbd,
    body.theme-light .cmd-kbd {{
      border-color: rgba(15, 23, 42, 0.16);
      background: #F1F5F9;
      color: #334155;
    }}
    mark.search-hl {{
      background: rgba(211, 37, 45, 0.28);
      color: inherit;
      padding: 0 2px;
      border-radius: 3px;
      font-weight: 700;
    }}

    /* Legal Modal & Legal Design UX (LEGAL_TERMS_PRIVACY_FRAMEWORK §3) */
    #legal-modal-dialog {{
      background: #0E1221;
      border: 1px solid rgba(255, 255, 255, 0.14);
    }}
    html.theme-midnight #legal-modal-dialog,
    body.theme-midnight #legal-modal-dialog {{
      background: #050507;
    }}
    html.theme-light #legal-modal-dialog,
    body.theme-light #legal-modal-dialog {{
      background: #FFFFFF;
      border-color: rgba(15, 23, 42, 0.14);
      color: #0F172A;
    }}
    .legal-toc-link {{
      display: block;
      padding: 0.45rem 0.75rem;
      border-left: 2px solid transparent;
      border-radius: 0 0.375rem 0.375rem 0;
      font-size: 0.75rem;
      color: #94A3B8;
      transition: color 150ms ease, border-color 150ms ease, background-color 150ms ease;
    }}
    .legal-toc-link:hover {{
      color: #FFFFFF;
      background: rgba(255, 255, 255, 0.04);
    }}
    .legal-toc-link.is-active {{
      color: #FF4D58;
      border-left-color: #D3252D;
      background: rgba(211, 37, 45, 0.08);
      font-weight: 600;
    }}
    html.theme-light .legal-toc-link,
    body.theme-light .legal-toc-link {{
      color: #475569;
    }}
    html.theme-light .legal-toc-link:hover,
    body.theme-light .legal-toc-link:hover {{
      color: #0F172A;
      background: rgba(15, 23, 42, 0.04);
    }}
    html.theme-light .legal-toc-link.is-active,
    body.theme-light .legal-toc-link.is-active {{
      color: #B91C1C;
      border-left-color: #D3252D;
      background: rgba(211, 37, 45, 0.08);
    }}
    .legal-table {{
      width: 100%;
      border-collapse: collapse;
      font-size: 0.78rem;
    }}
    .legal-table th,
    .legal-table td {{
      border: 1px solid rgba(148, 163, 184, 0.22);
      padding: 0.6rem 0.75rem;
      text-align: left;
      vertical-align: top;
    }}
    .legal-table th {{
      background: rgba(255, 255, 255, 0.04);
      font-weight: 600;
    }}
    html.theme-light .legal-table th,
    body.theme-light .legal-table th {{
      background: #F1F5F9;
    }}

    /* Print / PDF Optimization for Legal Document (LEGAL_TERMS_PRIVACY_FRAMEWORK §3.3) */
    @media print {{
      body.printing-legal > *:not(#legal-modal) {{
        display: none !important;
      }}
      body.printing-legal #legal-modal {{
        position: static !important;
        display: block !important;
        background: #FFFFFF !important;
        padding: 0 !important;
      }}
      body.printing-legal #legal-modal-dialog {{
        position: static !important;
        max-width: 100% !important;
        max-height: none !important;
        border: none !important;
        box-shadow: none !important;
        background: #FFFFFF !important;
        color: #000000 !important;
      }}
      body.printing-legal #legal-modal-dialog * {{
        color: #111827 !important;
      }}
      body.printing-legal .legal-no-print {{
        display: none !important;
      }}
      body.printing-legal #legal-scroll-body {{
        overflow: visible !important;
        max-height: none !important;
      }}
    }}




    /* FLOATING SEARCH BUTTON (CANTO INFERIOR DIREITO) */
    .floating-search-btn {{
      position: fixed !important;
      right: 1.5rem !important;
      bottom: 1.75rem !important;
      width: 3.5rem !important;
      height: 3.5rem !important;
      border-radius: 9999px !important;
      background-color: var(--color-primary) !important;
      color: #FFFFFF !important;
      border: 1px solid rgba(255, 255, 255, 0.25) !important;
      z-index: 45 !important;
      cursor: pointer !important;
      box-shadow: 0 10px 28px -4px rgba(236, 49, 54, 0.5), 0 4px 12px rgba(0, 0, 0, 0.3) !important;
    }}
    .floating-search-btn:hover {{
      background-color: var(--color-primary-hover, #D92328) !important;
      transform: translateY(-2px) scale(1.05) !important;
      box-shadow: 0 14px 34px -4px rgba(236, 49, 54, 0.65), 0 6px 16px rgba(0, 0, 0, 0.4) !important;
    }}
    /* On mobile (<768px), hide floating FAB so it never overlaps hero KPIs; search lives in Mais ☰ & Catalog */
    @media (max-width: 767px) {{
      .floating-search-btn {{
        display: none !important;
      }}
    }}
    .floating-search-tooltip {{
      position: absolute;
      right: calc(100% + 0.75rem);
      top: 50%;
      transform: translateY(-50%) translateX(6px);
      background-color: #0E1221 !important;
      border: 1px solid rgba(255, 255, 255, 0.16) !important;
      backdrop-filter: blur(12px);
      -webkit-backdrop-filter: blur(12px);
      color: #FFFFFF !important;
      padding: 0.35rem 0.75rem;
      border-radius: 0.5rem;
      white-space: nowrap;
      opacity: 0;
      transition: all 0.2s cubic-bezier(0.16, 1, 0.3, 1);
      box-shadow: 0 8px 24px rgba(0, 0, 0, 0.4);
      pointer-events: none !important;
    }}
    .floating-search-tooltip * {{
      color: #FFFFFF !important;
    }}
    .floating-search-btn:hover .floating-search-tooltip {{
      opacity: 1 !important;
      transform: translateY(-50%) translateX(0) !important;
    }}
    body.theme-light .floating-search-tooltip {{
      background-color: #FFFFFF !important;
      border-color: rgba(15, 23, 42, 0.16) !important;
      color: #0F172A !important;
      box-shadow: 0 8px 24px rgba(15, 23, 42, 0.12);
    }}
    body.theme-light .floating-search-tooltip * {{
      color: #0F172A !important;
    }}
    body.theme-light .floating-search-btn {{
      box-shadow: 0 10px 28px -4px rgba(236, 49, 54, 0.4), 0 4px 12px rgba(15, 23, 42, 0.08) !important;
    }}

    /* BANNER FAÇA PARTE DA NOSSA JORNADA (HERO BANNER) */
    .hero-journey-card {{
      background: linear-gradient(135deg, #C81E23 0%, #991B1B 52%, #7F1D1D 100%) !important;
      border-radius: 1.5rem;
      padding: 2.5rem 2rem;
      position: relative;
      overflow: hidden;
      box-shadow: 0 20px 45px -10px rgba(236, 49, 54, 0.35);
      border: 1px solid rgba(255, 255, 255, 0.15);
    }}
    .hero-journey-card [data-i18n="hero_journey_eyebrow"] {{
      color: #FFFFFF !important;
    }}
    .hero-journey-card [data-i18n="hero_journey_desc"] {{
      color: #FFF5F5 !important;
    }}
    /* MODO CLARO: CTA AZUL #161B33 COM TEXTOS EM BRANCO E CONTRASTE AAA */
    body.theme-light .hero-journey-card {{
      background: #161B33 !important;
      border-color: rgba(255, 255, 255, 0.12) !important;
      box-shadow: 0 20px 45px -10px rgba(22, 27, 51, 0.45) !important;
    }}
    body.theme-light .hero-journey-card [data-i18n="hero_journey_title"],
    body.theme-light .hero-journey-card h2 {{
      color: #FFFFFF !important;
    }}
    body.theme-light .hero-journey-card [data-i18n="hero_journey_eyebrow"],
    body.theme-light .hero-journey-card span[class*="text-red-200"] {{
      color: #FF8A8E !important;
    }}
    body.theme-light .hero-journey-card [data-i18n="hero_journey_desc"],
    body.theme-light .hero-journey-card p[class*="text-red-100"] {{
      color: #D3D7DF !important;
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

    /* Botão Seja um Apoiador (padrão branco, hover azul/preto dependendo do tema com texto branco) */
    .btn-journey-sponsor {{
      background-color: #FFFFFF !important;
      color: #0E1221 !important;
      border: 1px solid #FFFFFF !important;
      box-shadow: 0 10px 25px -5px rgba(0, 0, 0, 0.3) !important;
      transition: all 0.25s cubic-bezier(0.22, 1, 0.36, 1) !important;
    }}
    .btn-journey-sponsor span,
    .btn-journey-sponsor * {{
      color: #0E1221 !important;
      transition: color 0.25s ease !important;
    }}
    /* Hover no modo Escuro padrão (azul #0E1221 ou #161B33 com texto branco) */
    body.theme-dark:not(.theme-midnight) .btn-journey-sponsor:hover,
    html.theme-dark:not(.theme-midnight) .btn-journey-sponsor:hover {{
      background-color: #0E1221 !important;
      border-color: rgba(255, 255, 255, 0.3) !important;
      transform: translateY(-2px);
      box-shadow: 0 16px 32px rgba(14, 18, 33, 0.5) !important;
    }}
    body.theme-dark:not(.theme-midnight) .btn-journey-sponsor:hover span,
    body.theme-dark:not(.theme-midnight) .btn-journey-sponsor:hover * {{
      color: #FFFFFF !important;
    }}
    /* Hover no modo Meia-Noite / OLED (preto puro #000000 com texto branco) */
    body.theme-midnight .btn-journey-sponsor:hover,
    html.theme-midnight .btn-journey-sponsor:hover {{
      background-color: #000000 !important;
      border-color: rgba(255, 255, 255, 0.3) !important;
      transform: translateY(-2px);
      box-shadow: 0 16px 32px rgba(0, 0, 0, 0.7) !important;
    }}
    body.theme-midnight .btn-journey-sponsor:hover span,
    body.theme-midnight .btn-journey-sponsor:hover * {{
      color: #FFFFFF !important;
    }}
    /* Hover no modo Claro - O botão 'Seja um Apoiador' se comporta como o botão principal vermelho ('Ver Projetos') */
    body.theme-light .hero-journey-card .btn-journey-sponsor {{
      background-color: var(--color-primary, #EC3136) !important;
      border: 1px solid var(--color-primary, #EC3136) !important;
      color: #FFFFFF !important;
      box-shadow: 0 4px 14px rgba(236, 49, 54, 0.35) !important;
    }}
    body.theme-light .hero-journey-card .btn-journey-sponsor span,
    body.theme-light .hero-journey-card .btn-journey-sponsor * {{
      color: #FFFFFF !important;
    }}
    body.theme-light .hero-journey-card .btn-journey-sponsor:hover {{
      background-color: var(--color-primary-hover, #D92328) !important;
      border-color: var(--color-primary-hover, #D92328) !important;
      transform: translateY(-2px);
      box-shadow: 0 8px 24px rgba(236, 49, 54, 0.45) !important;
    }}
    body.theme-light .hero-journey-card .btn-journey-sponsor:hover span,
    body.theme-light .hero-journey-card .btn-journey-sponsor:hover * {{
      color: #FFFFFF !important;
    }}

    /* Botão Fale Conosco (hover interativo com brilho, elevação e fundo refinado) */
    .btn-journey-contact {{
      background-color: rgba(0, 0, 0, 0.35) !important;
      border: 1px solid rgba(255, 255, 255, 0.25) !important;
      color: #FFFFFF !important;
      transition: all 0.25s cubic-bezier(0.22, 1, 0.36, 1) !important;
    }}
    .btn-journey-contact span,
    .btn-journey-contact * {{
      color: #FFFFFF !important;
      transition: color 0.25s ease !important;
    }}
    .btn-journey-contact:hover {{
      background-color: rgba(255, 255, 255, 0.15) !important;
      border-color: #FFFFFF !important;
      color: #FFFFFF !important;
      transform: translateY(-2px);
      box-shadow: 0 12px 28px rgba(0, 0, 0, 0.4) !important;
    }}

    /* Modo Claro - O botão 'Fale Conosco' se comporta exatamente como o botão 'Contato' no fundo azul do Hero */
    body.theme-light .hero-journey-card .btn-journey-contact {{
      background-color: #0E1221 !important;
      border: 1px solid rgba(255, 255, 255, 0.12) !important;
      color: #D3D7DF !important;
      box-shadow: none !important;
    }}
    body.theme-light .hero-journey-card .btn-journey-contact span,
    body.theme-light .hero-journey-card .btn-journey-contact * {{
      color: #D3D7DF !important;
    }}
    body.theme-light .hero-journey-card .btn-journey-contact:hover {{
      background-color: #1D2442 !important;
      border-color: rgba(255, 255, 255, 0.6) !important;
      color: #FFFFFF !important;
      transform: translateY(-2px);
      box-shadow: 0 6px 20px rgba(0, 0, 0, 0.3) !important;
    }}
    body.theme-light .hero-journey-card .btn-journey-contact:hover span,
    body.theme-light .hero-journey-card .btn-journey-contact:hover * {{
      color: #FFFFFF !important;
    }}

    /* TABS DE PRINCÍPIOS (ESTILO FÓRMULA CEFAST / TRINCABOTZ) */
    .principio-tab-btn {{
      color: #94A3B8;
      border: 1px solid transparent;
      display: inline-flex;
      align-items: center;
      justify-content: center;
    }}
    .principio-tab-btn:hover {{
      color: #FFFFFF;
      background-color: rgba(255, 255, 255, 0.04);
    }}
    .principio-tab-btn.active-principio-tab {{
      background-color: var(--color-primary) !important;
      color: #FFFFFF !important;
      border-color: var(--color-primary) !important;
      box-shadow: 0 4px 16px rgba(236, 49, 54, 0.35);
    }}
    body.theme-light .principio-tab-btn {{
      color: #475569;
    }}
    body.theme-light .principio-tab-btn:hover {{
      color: #0F172A;
      background-color: rgba(15, 23, 42, 0.04);
    }}
    body.theme-light .principio-tab-btn.active-principio-tab {{
      background-color: var(--color-primary) !important;
      color: #FFFFFF !important;
    }}

    /* Minimalist Values Cards */
    .principio-value-card {{
      background: rgba(255, 255, 255, 0.02);
      border: 1px solid rgba(255, 255, 255, 0.06);
      border-radius: 0.75rem;
      padding: 1rem 1.25rem;
      transition: all 0.25s cubic-bezier(0.22, 1, 0.36, 1);
    }}
    .principio-value-card:hover {{
      background: rgba(255, 255, 255, 0.04);
      border-color: rgba(255, 255, 255, 0.14);
      transform: translateY(-2px);
    }}
    body.theme-light .principio-value-card {{
      background: #FFFFFF;
      border-color: rgba(15, 23, 42, 0.08);
      box-shadow: 0 2px 8px rgba(0, 0, 0, 0.04);
    }}
    body.theme-light .principio-value-card:hover {{
      border-color: rgba(236, 49, 54, 0.3);
      box-shadow: 0 6px 16px rgba(0, 0, 0, 0.06);
    }}

    /* CONQUISTAS & IMPACTO CARDS (SECAO APOIADORES) */
    /* SOCIAL BUTTONS ESTILO BANNER EM DUAS ETAPAS (REFERÊNCIA DE DESIGN) */
    .social-banner-btn {{
      display: flex;
      align-items: stretch;
      width: 100%;
      height: 2.25rem !important;
      min-height: 2.25rem !important;
      border-radius: 0.5rem;
      overflow: hidden;
      color: #FFFFFF !important;
      text-decoration: none !important;
      font-family: var(--font-display, inherit);
      font-weight: 700;
      font-size: 0.6875rem;
      letter-spacing: 0.05em;
      text-transform: uppercase;
      box-shadow: 0 3px 10px rgba(0, 0, 0, 0.22);
      transition: all 0.25s cubic-bezier(0.22, 1, 0.36, 1);
    }}
    .social-banner-btn:hover {{
      transform: translateY(-2px);
      box-shadow: 0 6px 16px rgba(0, 0, 0, 0.32);
      filter: brightness(1.06);
    }}
    .social-banner-btn:active {{
      transform: scale(0.98);
    }}
    .social-banner-icon {{
      display: flex;
      align-items: center;
      justify-content: center;
      width: 2.15rem;
      height: 100%;
      align-self: stretch;
      flex-shrink: 0;
      background: rgba(0, 0, 0, 0.22);
      border-right: 1px solid rgba(255, 255, 255, 0.15);
      color: #FFFFFF !important;
    }}
    .social-banner-label {{
      padding: 0 0.625rem;
      flex: 1;
      display: flex;
      align-items: center;
      justify-content: space-between;
      color: #FFFFFF !important;
      white-space: nowrap;
    }}
    .social-banner-label span {{
      color: #FFFFFF !important;
    }}

    /* Cores das Redes */
    .social-banner-btn.btn-insta {{
      background: linear-gradient(90deg, #833AB4 0%, #FD1D1D 50%, #FCB045 100%);
    }}
    .social-banner-btn.btn-youtube {{
      background: linear-gradient(90deg, #CC0000 0%, #FF0000 100%);
    }}
    .social-banner-btn.btn-linkedin {{
      background: linear-gradient(90deg, #005582 0%, #0077B5 100%);
    }}
    .social-banner-btn.btn-robocore {{
      background: linear-gradient(90deg, #E5A800 0%, #F7C200 100%);
      color: #111827 !important;
    }}
    .social-banner-btn.btn-robocore .social-banner-icon {{
      background: rgba(0, 0, 0, 0.16);
      border-right: 1px solid rgba(17, 24, 39, 0.16);
      color: #111827 !important;
    }}
    .social-banner-btn.btn-robocore .social-banner-label,
    .social-banner-btn.btn-robocore .social-banner-label span {{
      color: #111827 !important;
    }}

    /* CONQUISTAS & IMPACTO CARDS (SECAO APOIADORES) */
    .impact-cards-grid {{
      display: grid;
      grid-template-columns: repeat(1, minmax(0, 1fr));
      gap: 1.5rem;
    }}
    @media (min-width: 640px) {{
      .impact-cards-grid {{
        grid-template-columns: repeat(2, minmax(0, 1fr));
      }}
    }}
    @media (min-width: 1024px) {{
      .impact-cards-grid {{
        grid-template-columns: repeat(4, minmax(0, 1fr));
      }}
    }}
    .impact-achievement-card {{
      background-color: rgba(22, 27, 51, 0.65);
      border: 1px solid rgba(255, 255, 255, 0.08);
      border-radius: 1.25rem;
      padding: 2.25rem 1.5rem;
      display: flex;
      flex-direction: column;
      align-items: center;
      text-align: center;
      transition: all 0.28s cubic-bezier(0.22, 1, 0.36, 1);
      box-shadow: 0 10px 30px -10px rgba(0, 0, 0, 0.4);
      position: relative;
    }}
    .impact-achievement-card .impact-card-title {{
      font-family: 'Inter', -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif !important;
      font-weight: 700;
      font-size: 1.125rem;
      line-height: 1.35;
      letter-spacing: -0.02em;
      text-transform: none !important;
    }}
    .impact-achievement-card:hover {{
      transform: translateY(-4px);
      border-color: rgba(236, 49, 54, 0.4);
      box-shadow: 0 18px 38px -10px rgba(236, 49, 54, 0.18);
    }}
    .impact-card-badge {{
      width: 3.5rem;
      height: 3.5rem;
      border-radius: 1rem;
      background-color: rgba(236, 49, 54, 0.12);
      border: 1px solid rgba(236, 49, 54, 0.25);
      color: var(--color-primary);
      display: flex;
      align-items: center;
      justify-content: center;
      margin-bottom: 1.5rem;
      transition: all 0.25s ease;
    }}
    .impact-achievement-card:hover .impact-card-badge {{
      background-color: rgba(236, 49, 54, 0.2);
      border-color: rgba(236, 49, 54, 0.45);
      transform: scale(1.05);
    }}
    .impact-card-title {{
      font-family: var(--font-display);
      font-weight: 700;
      font-size: 1.15rem;
      line-height: 1.35;
      color: #FFFFFF;
      margin-bottom: 0.85rem;
      letter-spacing: -0.01em;
    }}
    .impact-card-desc {{
      font-family: var(--font-sans);
      font-size: 0.825rem;
      line-height: 1.6;
      color: #94A3B8;
    }}

    /* Theme adjustments for impact cards */
    body.theme-midnight .impact-achievement-card {{
      background-color: rgba(10, 10, 14, 0.85);
      border-color: rgba(255, 255, 255, 0.06);
    }}
    body.theme-light .impact-achievement-card {{
      background-color: #FFFFFF !important;
      border: 1px solid rgba(15, 23, 42, 0.08) !important;
      box-shadow: 0 10px 25px -5px rgba(15, 23, 42, 0.06), 0 8px 10px -6px rgba(15, 23, 42, 0.04) !important;
    }}
    body.theme-light .impact-achievement-card:hover {{
      border-color: rgba(236, 49, 54, 0.45) !important;
      box-shadow: 0 20px 35px -10px rgba(236, 49, 54, 0.16) !important;
    }}
    body.theme-light .impact-card-badge {{
      background-color: rgba(236, 49, 54, 0.08) !important;
      border-color: rgba(236, 49, 54, 0.18) !important;
    }}
    body.theme-light .impact-achievement-card:hover .impact-card-badge {{
      background-color: rgba(236, 49, 54, 0.15) !important;
    }}
    body.theme-light .impact-card-title {{
      color: #0F172A !important;
    }}
    body.theme-light .impact-card-desc {{
      color: #475569 !important;
    }}

    /* ========================================================= */
    /* WCAG 2.2 AA & ASSISTIVE PREFERENCES ARCHITECTURE          */
    /* ========================================================= */
    .sr-only {{
      position: absolute !important;
      width: 1px !important;
      height: 1px !important;
      padding: 0 !important;
      margin: -1px !important;
      overflow: hidden !important;
      clip: rect(0, 0, 0, 0) !important;
      white-space: nowrap !important;
      border: 0 !important;
    }}

    .skip-link {{
      position: fixed;
      top: -120px;
      left: 1rem;
      z-index: 10050;
      padding: 0.75rem 1.25rem;
      border-radius: 0.5rem;
      background-color: var(--color-primary) !important;
      color: #FFFFFF !important;
      text-decoration: none;
      box-shadow: 0 12px 28px rgba(0, 0, 0, 0.45);
      transition: top 0.18s ease;
    }}
    .skip-link:focus,
    .skip-link:focus-visible {{
      top: 0.875rem;
      outline: 2px solid #FFFFFF;
      outline-offset: 2px;
      color: #FFFFFF !important;
    }}

    .footer-inline-btn {{
      background: transparent !important;
      border: none !important;
      box-shadow: none !important;
      padding: 0.25rem 0 !important;
      cursor: pointer;
    }}
    .footer-inline-btn:hover {{
      transform: none !important;
      background: transparent !important;
    }}

    /* Accessibility Modal Dialog (matches Legal Modal minimal design) */
    #a11y-modal-dialog {{
      background: #0E1221;
      border: 1px solid rgba(255, 255, 255, 0.14);
    }}
    html.theme-midnight #a11y-modal-dialog,
    body.theme-midnight #a11y-modal-dialog {{
      background: #050507;
    }}
    html.theme-light #a11y-modal-dialog,
    body.theme-light #a11y-modal-dialog {{
      background: #FFFFFF;
      border-color: rgba(15, 23, 42, 0.14);
      color: #0F172A;
    }}

    /* Minimalist Assistive Toggle Switch (role="switch") */
    .a11y-pref-switch {{
      position: relative;
      display: inline-flex;
      align-items: center;
      width: 46px !important;
      height: 26px !important;
      min-height: 26px !important;
      min-width: 46px !important;
      padding: 2px !important;
      border-radius: 9999px !important;
      background-color: rgba(148, 163, 184, 0.28) !important;
      border: 1px solid rgba(255, 255, 255, 0.22) !important;
      cursor: pointer;
      flex-shrink: 0;
      transition: background-color 0.18s ease, border-color 0.18s ease !important;
    }}
    body.theme-light .a11y-pref-switch {{
      background-color: #CBD5E1 !important;
      border-color: #64748B !important;
    }}
    .a11y-pref-switch:hover {{
      transform: none !important;
    }}
    .a11y-pref-switch[aria-checked="true"] {{
      background-color: var(--color-primary) !important;
      border-color: var(--color-primary) !important;
    }}
    .a11y-pref-switch-thumb {{
      width: 20px;
      height: 20px;
      border-radius: 9999px;
      background-color: #FFFFFF !important;
      box-shadow: 0 1px 3px rgba(0, 0, 0, 0.35);
      transform: translateX(0);
      transition: transform 0.18s ease;
      pointer-events: none;
    }}
    .a11y-pref-switch[aria-checked="true"] .a11y-pref-switch-thumb {{
      transform: translateX(20px);
    }}

    /* Assistive Mode 1: Large Text (112.5% = 18px base, WCAG 1.4.4) */
    html.a11y-large-text {{
      font-size: 112.5% !important;
    }}

    /* Assistive Mode 2: Enhanced High Contrast AAA (>= 7:1, WCAG 1.4.6) */
    html.a11y-high-contrast.theme-dark,
    html.a11y-high-contrast body.theme-dark {{
      --color-bg: #05070E !important;
      --color-surface: #0B0F1D !important;
      --color-surface-raised: #13192E !important;
      --color-border: rgba(255, 255, 255, 0.34) !important;
      --color-text-main: #FFFFFF !important;
      --color-text-muted: #F1F5F9 !important;
      --color-text-subtle: #E2E8F0 !important;
    }}
    html.a11y-high-contrast.theme-midnight,
    html.a11y-high-contrast body.theme-midnight {{
      --color-bg: #000000 !important;
      --color-surface: #000000 !important;
      --color-surface-raised: #0D0D12 !important;
      --color-border: rgba(255, 255, 255, 0.42) !important;
      --color-text-main: #FFFFFF !important;
      --color-text-muted: #F8FAFC !important;
      --color-text-subtle: #E2E8F0 !important;
    }}
    html.a11y-high-contrast.theme-light,
    html.a11y-high-contrast body.theme-light {{
      --color-bg: #FFFFFF !important;
      --color-surface: #FFFFFF !important;
      --color-surface-raised: #F1F5F9 !important;
      --color-border: rgba(15, 23, 42, 0.38) !important;
      --color-primary: #A61419 !important;
      --color-text-main: #000000 !important;
      --color-text-muted: #0F172A !important;
      --color-text-subtle: #1E293B !important;
    }}
    html.a11y-high-contrast:not(.theme-light) .text-titanium-200,
    html.a11y-high-contrast:not(.theme-light) .text-titanium-300,
    html.a11y-high-contrast:not(.theme-light) .text-titanium-400,
    html.a11y-high-contrast:not(.theme-light) .text-titanium-500 {{
      color: #E2E8F0 !important;
    }}
    html.a11y-high-contrast.theme-light .text-titanium-200,
    html.a11y-high-contrast.theme-light .text-titanium-300,
    html.a11y-high-contrast.theme-light .text-titanium-400,
    html.a11y-high-contrast.theme-light .text-titanium-500 {{
      color: #0F172A !important;
    }}

    /* Assistive Mode 3: User-Toggled Reduced Motion (WCAG 2.2.2 / 2.3.3) */
    html.a11y-reduced-motion,
    html.a11y-reduced-motion *,
    html.a11y-reduced-motion *::before,
    html.a11y-reduced-motion *::after {{
      animation-duration: 0s !important;
      animation-iteration-count: 1 !important;
      transition-duration: 0s !important;
      scroll-behavior: auto !important;
    }}
    html.a11y-reduced-motion .sponsor-marquee-track {{
      animation: none !important;
      transform: none !important;
      flex-wrap: wrap !important;
      width: 100% !important;
      justify-content: center !important;
    }}
    html.a11y-reduced-motion #intro-preloader {{
      display: none !important;
    }}

    @media print {{
      body.printing-a11y > *:not(#a11y-modal) {{
        display: none !important;
      }}
      body.printing-a11y #a11y-modal {{
        position: static !important;
        display: block !important;
        background: #FFFFFF !important;
        padding: 0 !important;
      }}
      body.printing-a11y #a11y-modal-dialog {{
        position: static !important;
        max-width: 100% !important;
        max-height: none !important;
        border: none !important;
        box-shadow: none !important;
        background: #FFFFFF !important;
        color: #000000 !important;
      }}
      body.printing-a11y #a11y-modal-dialog * {{
        color: #111827 !important;
      }}
      body.printing-a11y .a11y-no-print {{
        display: none !important;
      }}
      body.printing-a11y #a11y-scroll-body {{
        overflow: visible !important;
        max-height: none !important;
      }}
    }}
  </style>
</head>
<body class="relative min-h-screen bg-[#0E1221] text-[#F0F2F5]">

  <!-- WCAG 2.4.1 SKIP TO MAIN CONTENT LINK -->
  <a href="#main-content" class="skip-link font-mono text-xs uppercase tracking-wider font-bold" data-i18n="skip_to_main">
    Pular para o conteúdo principal
  </a>

  <!-- INTRO SPLASH / PRELOADER (ESTILO THUNDERATZ) -->
  <div id="intro-preloader" aria-hidden="true">
    <div class="intro-logo-wrap">
      <div class="intro-logo-glow"></div>
      <img src="assets/logos/logo_inline.png" alt="" class="intro-logo-img">
    </div>
    <div class="intro-progress-track">
      <div class="intro-progress-bar"></div>
    </div>
  </div>
  <script>
    (function() {{
      var dismissed = false;
      function dismissPreloader() {{
        if (dismissed) return;
        dismissed = true;
        var el = document.getElementById('intro-preloader');
        if (!el) return;
        el.classList.add('is-done');
        setTimeout(function() {{
          el.style.display = 'none';
        }}, 580);
      }}
      if (document.documentElement.classList.contains('a11y-reduced-motion') || (window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches)) {{
        var pEl = document.getElementById('intro-preloader');
        if (pEl) pEl.style.display = 'none';
        dismissed = true;
      }} else {{
        window.addEventListener('load', function() {{
          setTimeout(dismissPreloader, 750);
        }});
        setTimeout(dismissPreloader, 1800);
      }}
    }})();
  </script>

  <!-- REATIVE ISOMETRIC TRIANGULAR MESH BACKGROUND (BIOPULSE RED ENERGY ENGINE) -->
  <div class="fixed inset-0 pointer-events-none overflow-hidden" style="z-index: 1;" aria-hidden="true">
    <canvas id="tri-mesh-canvas" class="w-full h-full block" style="opacity: 0.52;"></canvas>
    <div id="canvas-radial-overlay" class="absolute inset-0 pointer-events-none"></div>
  </div>

  <!-- NAVIGATION BAR (ZERO EMOJIS, ZERO STATUS TICKER) -->
  <header id="main-header" class="fixed top-0 left-0 right-0 z-50 transition-all duration-300 bg-background/95 backdrop-blur-md border-b border-surface-border">
    <div class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
      <div class="flex items-center justify-between h-16">
        
        <!-- LOGO -->
        <a href="#hero" class="flex items-center gap-3 group focus:outline-none focus-visible:ring-2 focus-visible:ring-primary rounded">
          <img src="assets/logos/logo_inline.png" alt="Trincabotz UFCI-MG" style="height: 26px; width: auto;" class="object-contain transition-transform duration-300 group-hover:scale-105">
        </a>

        <!-- NAV LINKS -->
        <nav aria-label="Navegação principal" class="hidden md:flex items-center gap-1">
          <a href="#hero" class="touch-target px-3 py-2 text-xs font-mono uppercase tracking-wider text-titanium-300 hover:text-white transition-colors" data-i18n="nav_home">Início</a>
          <a href="#sobre" class="touch-target px-3 py-2 text-xs font-mono uppercase tracking-wider text-titanium-300 hover:text-white transition-colors" data-i18n="nav_about">Sobre</a>
          <a href="#projetos" class="touch-target px-3 py-2 text-xs font-mono uppercase tracking-wider text-titanium-300 hover:text-white transition-colors" data-i18n="nav_projects">Projetos</a>
          <a href="#acoes" class="touch-target px-3 py-2 text-xs font-mono uppercase tracking-wider text-titanium-300 hover:text-white transition-colors" data-i18n="nav_actions">Eventos</a>
          <a href="#contato" class="touch-target px-3 py-2 text-xs font-mono uppercase tracking-wider text-titanium-300 hover:text-white transition-colors" data-i18n="nav_contact">Contato</a>
          <a href="#parcerias" class="touch-target px-3 py-2 text-xs font-mono uppercase tracking-wider text-titanium-300 hover:text-white transition-colors" data-i18n="nav_partnerships">Parcerias</a>
          <a href="#equipe" class="touch-target px-3 py-2 text-xs font-mono uppercase tracking-wider text-titanium-300 hover:text-white transition-colors" data-i18n="nav_team">PS</a>
        </nav>

        <!-- RIGHT ACTIONS -->
        <div class="flex items-center gap-2 sm:gap-3">
          <!-- COMMAND PALETTE MOVED TO FLOATING BUTTON -->

          <!-- LANGUAGE DROPDOWN SELECTOR (TRILINGUAL: PT, EN, ES: hidden on mobile, available in Mais ☰) -->
          <div id="lang-dropdown-wrapper" class="hidden md:block relative">
            <button 
              id="lang-toggle-btn"
              onclick="toggleLangDropdown(event)"
              style="gap: 0.5rem;"
              class="touch-target px-3 py-1.5 rounded-sm border border-surface-border bg-surface-raised/80 hover:border-titanium-400 text-titanium-300 hover:text-white transition-all flex items-center text-xs font-mono active:scale-95"
              title="Selecionar Idioma"
              aria-label="Selecionar Idioma"
              aria-expanded="false"
            >
              <span id="lang-toggle-icon" class="shrink-0">{SVG_GLOBE}</span>
              <span id="lang-toggle-label" class="text-[11px] uppercase tracking-wider font-semibold">BR</span>
              <svg width="12" height="12" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" class="opacity-70 shrink-0"><path d="m6 9 6 6 6-6"/></svg>
            </button>

            <div id="lang-dropdown-menu" class="hidden absolute right-0 top-full mt-2 bg-surface border border-surface-border shadow-2xl z-50 py-1 rounded-xl" style="min-width: 12rem;">
              <button type="button" onclick="selectAppLang('pt')" class="w-full px-3.5 py-2 text-left text-xs font-mono text-titanium-300 hover:text-white hover:bg-white/[0.04] flex items-center justify-between gap-3 transition-colors">
                <span>Português BR</span>
                <span class="text-[10px] text-titanium-400">BR</span>
              </button>
              <button type="button" onclick="selectAppLang('en')" class="w-full px-3.5 py-2 text-left text-xs font-mono text-titanium-300 hover:text-white hover:bg-white/[0.04] flex items-center justify-between gap-3 transition-colors">
                <span>English</span>
                <span class="text-[10px] text-titanium-400">EN</span>
              </button>
              <button type="button" onclick="selectAppLang('es')" class="w-full px-3.5 py-2 text-left text-xs font-mono text-titanium-300 hover:text-white hover:bg-white/[0.04] flex items-center justify-between gap-3 transition-colors">
                <span>Español</span>
                <span class="text-[10px] text-titanium-400">ES</span>
              </button>
            </div>
          </div>

          <!-- THEME DROPDOWN SELECTOR (NOITE / OLED / CLARO: hidden on mobile, available in Mais ☰) -->
          <div id="theme-dropdown-wrapper" class="hidden md:block relative">
            <button 
              id="theme-toggle-btn"
              type="button"
              onclick="toggleThemeDropdown(event)"
              class="touch-target px-2.5 py-1.5 rounded-lg border border-surface-border bg-surface-raised/80 hover:border-titanium-400 text-titanium-300 hover:text-white transition-all flex items-center gap-1.5 text-xs font-mono active:scale-95"
              title="Selecionar Tema: Noite / OLED / Claro"
              aria-label="Selecionar Tema de Visualização"
              aria-expanded="false"
            >
              <span id="theme-toggle-icon">{SVG_MOON}</span>
              <span id="theme-toggle-label" class="hidden sm:inline text-[11px] uppercase tracking-wider font-semibold">Noite</span>
              <svg width="12" height="12" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" class="opacity-70 shrink-0"><path d="m6 9 6 6 6-6"/></svg>
            </button>

            <div id="theme-dropdown-menu" class="hidden absolute right-0 top-full mt-2 bg-surface border border-surface-border shadow-2xl z-50 py-1 rounded-xl" style="min-width: 12rem;">
              <button type="button" data-theme-opt="dark" onclick="selectAppTheme('dark')" class="w-full px-3.5 py-2 text-left text-xs font-mono text-titanium-300 hover:text-white hover:bg-white/[0.04] flex items-center justify-between gap-3 transition-colors">
                <span class="inline-flex items-center gap-2">{SVG_MOON} <span>Noite</span></span>
                <span class="text-[10px] text-titanium-400">Escuro</span>
              </button>
              <button type="button" data-theme-opt="midnight" onclick="selectAppTheme('midnight')" class="w-full px-3.5 py-2 text-left text-xs font-mono text-titanium-300 hover:text-white hover:bg-white/[0.04] flex items-center justify-between gap-3 transition-colors">
                <span class="inline-flex items-center gap-2">{SVG_ECLIPSE} <span>Meia-noite</span></span>
                <span class="text-[10px] text-titanium-400">OLED</span>
              </button>
              <button type="button" data-theme-opt="light" onclick="selectAppTheme('light')" class="w-full px-3.5 py-2 text-left text-xs font-mono text-titanium-300 hover:text-white hover:bg-white/[0.04] flex items-center justify-between gap-3 transition-colors">
                <span class="inline-flex items-center gap-2">{SVG_SUN} <span>Claro</span></span>
                <span class="text-[10px] text-titanium-400">Light</span>
              </button>
            </div>
          </div>

          <!-- CTAs -->
          <a id="nav-member-btn" href="#equipe" class="hidden sm:inline-flex touch-target px-3.5 py-2 rounded-sm border border-surface-border hover:border-primary/60 text-titanium-200 hover:text-white font-mono font-bold text-xs uppercase tracking-wider transition-all whitespace-nowrap">
            <span data-i18n="nav_member_cta">Seja Membro</span>
          </a>
          <a href="#parcerias" class="touch-target agency-btn px-3.5 sm:px-4 py-2 rounded-sm bg-primary hover:bg-primary-hover text-white font-mono font-bold text-xs uppercase tracking-wider whitespace-nowrap">
            <span data-i18n="nav_partner_cta">Nos Apoie</span>
          </a>
        </div>
      </div>
    </div>
    <div id="a11y-live-announcer" role="status" aria-live="polite" aria-atomic="true" class="sr-only"></div>
  </header>

  <main id="main-content" tabindex="-1" class="outline-none">
  <!-- 01. HERO (MINIMALISTA, REFINADO, SEM SLOP, CENTRALIZADO COM FOTO DE FUNDO) -->
  <section id="hero" class="spa-view is-active relative flex flex-col justify-start overflow-hidden">
    <!-- PRIMEIRA SEÇÃO COM FOTO DE FUNDO (100% LARGURA, ATRÁS DO EFEITO) -->
    <div class="relative w-full px-4 sm:px-6 lg:px-8 py-16 sm:py-24 mb-8 overflow-hidden">
      <div id="hero-bg-photo" class="absolute inset-0 pointer-events-none" style="z-index: 0; background-image: linear-gradient(180deg, rgba(8, 9, 12, 0.72) 0%, rgba(8, 9, 12, 0.88) 100%), url('assets/hero_bg.jpg'); background-size: cover; background-position: center; background-repeat: no-repeat;" aria-hidden="true"></div>
      <div class="max-w-4xl mx-auto w-full relative flex flex-col items-center text-center" style="z-index: 10;">
        
        <div class="space-y-3 mb-8 sm:mb-10 flex flex-col items-center">
          <p class="font-mono text-xs sm:text-sm text-titanium-300 tracking-[0.25em] text-center" data-i18n="hero_eyebrow">
            #GoTrinca
          </p>

          <h1 id="hero-title" class="font-display font-black uppercase text-center" style="font-size: clamp(3.15rem, 12.6vw, 6.6rem); line-height: 0.94; letter-spacing: -0.03em;">
            <span class="block text-white" style="white-space: nowrap;">BEWARE OF</span>
            <span class="block" style="font-size: 1.21em; line-height: 0.92; margin-top: 0.05em; white-space: nowrap;">
              <span class="text-white">THE </span><span id="hero-glitch-word" class="hero-glitch-word word-red" data-text="DOG">DOG</span>
            </span>
          </h1>
        </div>

        <p class="max-w-xl mx-auto text-sm sm:text-base text-titanium-200 font-sans font-normal leading-relaxed mb-10 sm:mb-12 text-center" data-i18n="hero_desc">
          Equipe de robótica aplicada à competição da UFCI-MG (antigo CEFET-MG). Projetamos e construímos robôs de diversas categorias unindo pesquisa, manufatura avançada, formação técnica e muito amor pelo esporte!
        </p>

        <div class="flex flex-wrap items-center justify-center gap-3 sm:gap-4 mb-10 sm:mb-12">
          <a href="#projetos" class="touch-target agency-btn rounded font-mono font-bold text-xs uppercase tracking-wider text-white bg-primary hover:bg-primary-hover" style="padding: 0.85rem 1.75rem;">
            <span data-i18n="hero_btn_projects">Ver Projetos</span>
            <span class="ml-2">{SVG_ARROW_RIGHT}</span>
          </a>

          <a href="#contato" class="touch-target agency-btn rounded font-mono font-bold text-xs uppercase tracking-wider text-titanium-200 bg-surface-raised border border-surface-border hover:border-titanium-400 hover:text-white" style="padding: 0.85rem 1.75rem;">
            <span data-i18n="hero_btn_contact">Contato</span>
          </a>

          <a href="https://www.youtube.com/user/trincabotz" target="_blank" rel="noopener noreferrer" class="touch-target px-3 py-2 text-xs font-mono text-titanium-300 hover:text-white transition-colors">
            <span data-i18n="hero_btn_youtube">Canal no YouTube</span>
            <span class="ml-1.5">{SVG_ARROW_UP_RIGHT}</span>
          </a>
        </div>

        <!-- HERO METRICS: CENTRALIZADOS LOGO ABAIXO DOS BOTÕES -->
        <div class="hero-metrics-glass grid grid-cols-2 sm:grid-cols-4 gap-3 sm:gap-4 max-w-2xl w-full mx-auto text-left">
          <div class="hero-metric-card space-y-0.5">
            <span class="hero-metric-label font-mono uppercase text-titanium-400 block" data-i18n="metric_1_label">Desde</span>
            <div class="hero-metric-val font-display font-black text-white tracking-tight leading-none" data-i18n="metric_1_val">2004</div>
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
        </div>

      </div>
    </div>

    <div class="max-w-7xl mx-auto w-full px-4 sm:px-6 lg:px-8 relative" style="z-index: 10;">
    <!-- ========================================================= -->
    <!-- 3. PROJETOS (DESTAQUE COM 3 EXEMPLOS DE ROBÔS CAMPEÕES)    -->
    <!-- ========================================================= -->
    <div class="max-w-7xl mx-auto w-full border-t border-surface-border" style="padding-top: 3.5rem; padding-bottom: 3.5rem;">
      <div class="text-center" style="margin-bottom: 4.5rem;">
        <span class="text-xs font-mono font-bold tracking-[0.25em] text-primary uppercase block mb-2" data-i18n="hero_projects_eyebrow">
          PROTÓTIPOS EM COMBATE · ENGENHARIA DE PONTA
        </span>
        <h2 class="font-display font-black text-3xl sm:text-5xl text-white uppercase tracking-tight mb-4" data-i18n="hero_projects_title">
          PROJETOS EM DESTAQUE
        </h2>
        <div class="w-24 h-1 bg-primary mx-auto rounded-full"></div>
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
            <span class="absolute top-3 right-3 px-3 py-1 rounded-full bg-primary text-white font-mono text-[10px] uppercase tracking-wider font-bold">
              Lightweight · 27,2 kg
            </span>
          </div>
          <div class="p-6 flex-1 flex flex-col justify-between">
            <div>
              <div class="text-[10px] font-mono uppercase tracking-wider text-amber-400 font-bold mb-1">
                Campeão Nacional · RCX CPBR17
              </div>
              <h3 class="font-display font-bold text-2xl text-white mb-2">Cáragor</h3>
              <p class="text-xs sm:text-sm text-titanium-300 font-sans leading-relaxed mb-4">
                Robô de combate inversível equipado com arma do tipo eggbeater. #3 no ranking histórico da RoboCore na Lightweight, com 18 vitórias (72% por nocaute), título na RCX CPBR17 e bronze na RoboGames 2018.
              </p>
            </div>
            <div class="pt-4 border-t border-surface-border flex items-center justify-between">
              <span class="text-xs font-mono text-titanium-400">Eggbeater · #3 RoboCore</span>
              <a href="#projetos" onclick="switchView('projetos'); setTimeout(() => openRobotModal('caragor'), 120);" class="text-xs font-mono font-bold text-primary hover:text-white inline-flex items-center gap-1 transition-colors">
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
            <span class="absolute top-3 right-3 px-3 py-1 rounded-full bg-primary text-white font-mono text-[10px] uppercase tracking-wider font-bold">
              Lightweight · 27,2 kg
            </span>
          </div>
          <div class="p-6 flex-1 flex flex-col justify-between">
            <div>
              <div class="text-[10px] font-mono uppercase tracking-wider text-slate-300 font-bold mb-1">
                #2 Ranking Nacional · 7 Pódios
              </div>
              <h3 class="font-display font-bold text-2xl text-white mb-2">Astérion</h3>
              <p class="text-xs sm:text-sm text-titanium-300 font-sans leading-relaxed mb-4">
                Robô de combate inversível equipado com disco vertical (vertical spinner). Em atividade desde 2016, soma 35 vitórias (25 por nocaute), 7 pódios oficiais (3 ouros, 1 prata e 3 bronzes) e participações na RoboGames.
              </p>
            </div>
            <div class="pt-4 border-t border-surface-border flex items-center justify-between">
              <span class="text-xs font-mono text-titanium-400">Disco Vertical · #2 RoboCore</span>
              <a href="#projetos" onclick="switchView('projetos'); setTimeout(() => openRobotModal('asterion'), 120);" class="text-xs font-mono font-bold text-primary hover:text-white inline-flex items-center gap-1 transition-colors">
                Ver detalhes ↗
              </a>
            </div>
          </div>
        </div>

        <!-- PROJETO 3: CELERITAS -->
        <div class="group rounded-2xl bg-surface border border-surface-border overflow-hidden hover:border-sky-500/50 transition-all duration-300 flex flex-col justify-between shadow-xl">
          <div class="relative aspect-video w-full overflow-hidden bg-surface-raised">
            <img 
              src="assets/robos/celeritas.jpg" 
              alt="Robô Celeritas" 
              class="w-full h-full object-cover group-hover:scale-105 transition-transform duration-500"
            >
            <div class="absolute inset-0 bg-gradient-to-t from-background/90 via-transparent to-transparent"></div>
            <span class="absolute top-3 right-3 px-3 py-1 rounded-full bg-sky-700 text-white font-mono text-[10px] uppercase tracking-wider font-bold">
              Seguidor de Linha Pro
            </span>
          </div>
          <div class="p-6 flex-1 flex flex-col justify-between">
            <div>
              <div class="text-[10px] font-mono uppercase tracking-wider text-sky-400 font-bold mb-1">
                Autônomo · STM32 Cortex-M4
              </div>
              <h3 class="font-display font-bold text-2xl text-white mb-2">Celeritas</h3>
              <p class="text-xs sm:text-sm text-titanium-300 font-sans leading-relaxed mb-4">
                Seguidor de Linha Pro com microcontrolador STM32G473VET6 (170 MHz), 15 sensores de reflectância frontais + laterais, encoders magnéticos MA702 e IMU LSM6DSRX para mapeamento em Flash e corrida autônoma.
              </p>
            </div>
            <div class="pt-4 border-t border-surface-border flex items-center justify-between">
              <span class="text-xs font-mono text-titanium-400">6º Lugar · RCX 2026</span>
              <a href="#projetos" onclick="switchView('projetos'); setTimeout(() => openRobotModal('celeritas'), 120);" class="text-xs font-mono font-bold text-sky-400 hover:text-white inline-flex items-center gap-1 transition-colors">
                Ver detalhes ↗
              </a>
            </div>
          </div>
        </div>

      </div>

      <div class="text-center" style="margin-top: 3.5rem;">
        <a href="#projetos" onclick="switchView('projetos');" class="touch-target agency-btn inline-flex items-center gap-2 px-8 py-3.5 rounded-xl bg-surface-raised hover:bg-surface border border-surface-border text-white font-mono text-xs uppercase tracking-wider font-semibold transition-all">
          <span>Explorar Todos os Robôs da Equipe</span>
          <span>{SVG_ARROW_RIGHT}</span>
        </a>
      </div>
    </div>

    <!-- ========================================================= -->
    <!-- 1. NOSSOS PRINCÍPIOS (MISSÃO, VISÃO E VALORES)            -->
    <!-- ========================================================= -->
    <div class="relative w-full px-4 sm:px-6 lg:px-8 py-10 sm:py-14 overflow-hidden border-t border-surface-border" style="margin-top: 2.5rem;">
      <div class="max-w-7xl mx-auto w-full relative" style="z-index: 10;">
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
          <div class="flex lg:flex-col border-b lg:border-b-0 lg:border-r border-surface-border p-2 sm:p-3 gap-1.5 shrink-0">
            <button 
              type="button" 
              onclick="switchPrincipioTab('missao')" 
              id="tab-btn-missao" 
              class="principio-tab-btn px-6 py-4 rounded-xl font-display font-bold text-xs sm:text-sm uppercase tracking-wider text-left transition-all active-principio-tab"
            >
              <span data-i18n="principle_tab_mission">Missão</span>
            </button>
            <button 
              type="button" 
              onclick="switchPrincipioTab('visao')" 
              id="tab-btn-visao" 
              class="principio-tab-btn px-6 py-4 rounded-xl font-display font-bold text-xs sm:text-sm uppercase tracking-wider text-left transition-all text-titanium-400 hover:text-white"
            >
              <span data-i18n="principle_tab_vision">Visão</span>
            </button>
            <button 
              type="button" 
              onclick="switchPrincipioTab('valores')" 
              id="tab-btn-valores" 
              class="principio-tab-btn px-6 py-4 rounded-xl font-display font-bold text-xs sm:text-sm uppercase tracking-wider text-left transition-all text-titanium-400 hover:text-white"
            >
              <span data-i18n="principle_tab_values">Valores</span>
            </button>
          </div>

          <!-- CONTEÚDO DOS PRINCÍPIOS -->
          <div class="flex-1 p-8 sm:p-12 relative min-h-[280px] flex items-center">
            
            <!-- PAINEL MISSÃO -->
            <div id="panel-principio-missao" class="principio-panel w-full space-y-4">
              <div>
                <span class="text-[10px] font-mono uppercase tracking-widest text-primary font-bold block mb-1" data-i18n="mission_subtitle">Propósito Central</span>
                <h3 class="font-display font-bold text-2xl sm:text-3xl text-white tracking-tight" data-i18n="mission_title">Nossa Missão</h3>
              </div>
              <p class="text-sm sm:text-base text-titanium-300 font-sans leading-relaxed" data-i18n="mission_desc">
                Projetar, construir e pilotar robôs de alto desempenho para competições nacionais e internacionais, aplicando na prática os conhecimentos de engenharia e gestão. Fomentamos a capacitação técnica contínua e a formação humana de excelência para os estudantes da UFCI-MG (antigo CEFET-MG).
              </p>
            </div>

            <!-- PAINEL VISÃO -->
            <div id="panel-principio-visao" class="principio-panel w-full space-y-4 hidden">
              <div>
                <span class="text-[10px] font-mono uppercase tracking-widest text-primary font-bold block mb-1" data-i18n="vision_subtitle">Direção e Futuro</span>
                <h3 class="font-display font-bold text-2xl sm:text-3xl text-white tracking-tight" data-i18n="vision_title">Nossa Visão</h3>
              </div>
              <p class="text-sm sm:text-base text-titanium-300 font-sans leading-relaxed" data-i18n="vision_desc">
                Consolidar o Trincabotz como uma das principais referências mundiais em robótica de combate e modalidades autônomas, levando o nome da universidade e da engenharia brasileira aos mais prestigiados pódios globais.
              </p>
            </div>

            <!-- PAINEL VALORES -->
            <div id="panel-principio-valores" class="principio-panel w-full space-y-5 hidden">
              <div>
                <span class="text-[10px] font-mono uppercase tracking-widest text-primary font-bold block mb-1" data-i18n="values_subtitle">Cultura Operacional</span>
                <h3 class="font-display font-bold text-2xl sm:text-3xl text-white tracking-tight" data-i18n="values_title">Nossos Valores</h3>
              </div>
              <div class="grid grid-cols-1 sm:grid-cols-2 gap-3 font-sans">
                <div class="principio-value-card">
                  <div class="text-xs font-mono font-bold uppercase tracking-wider text-primary mb-1" data-i18n="val_1_title">Engenharia Prática</div>
                  <p class="text-xs text-titanium-300 leading-relaxed" data-i18n="value_1">Aprender na prática desde o primeiro dia, transformando teoria de sala de aula em protótipos de arena.</p>
                </div>
                <div class="principio-value-card">
                  <div class="text-xs font-mono font-bold uppercase tracking-wider text-primary mb-1" data-i18n="val_2_title">Trabalho em Equipe</div>
                  <p class="text-xs text-titanium-300 leading-relaxed" data-i18n="value_2">Sinergia e colaboração integral entre Mecânica, Eletrônica e Gestão para superar desafios complexos.</p>
                </div>
                <div class="principio-value-card">
                  <div class="text-xs font-mono font-bold uppercase tracking-wider text-primary mb-1" data-i18n="val_3_title">Capacitação Contínua</div>
                  <p class="text-xs text-titanium-300 leading-relaxed" data-i18n="value_3">Treinamento constante e transmissão de conhecimento entre gerações de membros da equipe.</p>
                </div>
                <div class="principio-value-card">
                  <div class="text-xs font-mono font-bold uppercase tracking-wider text-primary mb-1" data-i18n="val_4_title">Segurança Inegociável</div>
                  <p class="text-xs text-titanium-300 leading-relaxed" data-i18n="value_4">Rigor absoluto em bancada e arena, operando com baterias de alta potência, armas e usinagem pesada.</p>
                </div>
              </div>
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
    <div class="relative w-full px-4 sm:px-6 lg:px-8 py-10 sm:py-14 overflow-hidden border-t border-surface-border" style="margin-top: 2.5rem;">
      <div class="max-w-7xl mx-auto w-full relative" style="z-index: 10;">
      <div class="text-center" style="margin-bottom: 4.5rem;">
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
        <div class="division-card division-mecanica relative group p-8 rounded-2xl bg-surface border border-surface-border flex flex-col justify-between overflow-hidden">
          <div class="relative z-10">
            <h3 class="font-display font-bold text-2xl text-white mb-2" data-i18n="div_mec_title">Mecânica</h3>
            <p class="text-xs font-mono text-primary font-medium uppercase mb-4 tracking-wider" data-i18n="div_mec_sub">CAD, FEA &amp; Manufatura Mecânica</p>
            <p class="text-xs sm:text-sm text-titanium-300 font-sans leading-relaxed" data-i18n="div_mec_desc">
              Modelagem 3D, simulação de impacto em elementos finitos, usinagem CNC e conformação em ampla variedade de materiais (Hardox 500, alumínio aeronáutico 7075-T6, titânio grau 5 e polímeros industriais).
            </p>
          </div>
        </div>

        <!-- DIVISÃO 2: ELETRÔNICA -->
        <div class="division-card division-eletronica relative group p-8 rounded-2xl bg-surface border border-surface-border flex flex-col justify-between overflow-hidden">
          <div class="relative z-10">
            <h3 class="font-display font-bold text-2xl text-white mb-2" data-i18n="div_elec_title">Eletrônica</h3>
            <p class="text-xs font-mono text-sky-400 font-medium uppercase mb-4 tracking-wider" data-i18n="div_elec_sub">PCBs, Firmware &amp; Potência</p>
            <p class="text-xs sm:text-sm text-titanium-300 font-sans leading-relaxed" data-i18n="div_elec_desc">
              Desenvolvimento de placas de circuito impresso (PCBs), dimensionamento de pontes H e controladores brushless de alta amperagem, firmware em C/C++ e gerenciamento seguro de baterias LiPo.
            </p>
          </div>
        </div>

        <!-- DIVISÃO 3: GESTÃO & MÍDIA -->
        <div class="division-card division-gestao relative group p-8 rounded-2xl bg-surface border border-surface-border flex flex-col justify-between overflow-hidden">
          <div class="relative z-10">
            <h3 class="font-display font-bold text-2xl text-white mb-2" data-i18n="div_gest_title">Gestão &amp; Mídia</h3>
            <p class="text-xs font-mono text-titanium-300 font-medium uppercase mb-4 tracking-wider" data-i18n="div_gest_sub">Parcerias, Marketing &amp; Operações</p>
            <p class="text-xs sm:text-sm text-titanium-300 font-sans leading-relaxed" data-i18n="div_gest_desc">
              Captação e relacionamento com empresas patrocinadoras, gestão de orçamento, logística de expedições nacionais e internacionais, cobertura audiovisual e identidade de marca.
            </p>
          </div>
        </div>

      </div>
    </div>

      </div>
    </div>
    </div>

    <!-- ========================================================= -->
    <!-- 3. DESEMPENHO NA ARENA & COMO FUNCIONAM AS COMPETIÇÕES    -->
    <!-- ========================================================= -->
    <div id="rcx-arena-showcase" class="relative w-full px-4 sm:px-6 lg:px-8 border-t border-surface-border overflow-hidden" style="margin-top: 3rem; padding-top: 4rem; padding-bottom: 2rem;">
      <div class="max-w-7xl mx-auto w-full relative" style="z-index: 10;">

        <!-- TOPO: SÍNTESE DE ELITE + KPIS -->
        <div class="rounded-2xl bg-surface/90 border border-surface-border p-8 sm:p-10 mb-6">
          <div class="grid grid-cols-1 lg:grid-cols-12 items-center" style="gap: 2.5rem;">
            <div class="lg:col-span-7">
              <span class="text-[11px] font-mono font-bold tracking-[0.22em] text-primary uppercase block" style="margin-bottom: 0.5rem;">
                Circuito Oficial · RoboCore &amp; Mundial
              </span>
              <h2 class="font-display font-bold text-2xl sm:text-4xl text-white tracking-tight leading-tight" style="margin-bottom: 1rem;">
                Desempenho de Elite na Maior Arena da América Latina
              </h2>
              <p class="text-sm sm:text-base text-titanium-300 leading-relaxed">
                Presença constante na <strong class="text-white">RoboCore Experience (RCX)</strong> e em torneios internacionais, acumulando pódios do <em>Fairyweight</em> (150 g) ao <em>Middleweight</em> (54,4 kg) com máquinas como <strong class="text-white">Orthus</strong>, <strong class="text-white">F-18</strong>, <strong class="text-white">Cáragor</strong> e <strong class="text-white">Cronos</strong>.
              </p>
            </div>

            <div class="lg:col-span-5 grid grid-cols-3" style="gap: 1rem;">
              <div class="p-4 rounded-xl bg-surface-raised/80 border border-surface-border text-center">
                <div class="font-display font-black text-2xl sm:text-3xl text-white">+100</div>
                <div class="text-[11px] font-mono text-titanium-400 mt-1">Pódios no Circuito</div>
              </div>
              <div class="p-4 rounded-xl bg-surface-raised/80 border border-surface-border text-center">
                <div class="font-display font-black text-2xl sm:text-3xl text-white">7+</div>
                <div class="text-[11px] font-mono text-titanium-400 mt-1">Classes de Peso</div>
              </div>
              <div class="p-4 rounded-xl bg-surface-raised/80 border border-surface-border text-center">
                <div class="font-display font-black text-2xl sm:text-3xl text-white">2004</div>
                <div class="text-[11px] font-mono text-titanium-400 mt-1">Tradição UFCI-MG</div>
              </div>
            </div>
          </div>
        </div>

        <!-- BASE BENTO: COMO FUNCIONAM AS COMPETIÇÕES (3 PILARES ENXUTOS) -->
        <div class="grid grid-cols-1 md:grid-cols-3" style="gap: 1.25rem;">
          <div class="agency-card p-6 rounded-2xl bg-surface/90 border border-surface-border flex flex-col justify-between">
            <div>
              <div class="flex items-center justify-between mb-3">
                <span class="text-[10px] font-mono font-bold uppercase tracking-widest text-primary">01 · Combate</span>
                <span class="text-[10px] font-mono px-2 py-0.5 rounded bg-surface-raised text-titanium-400 border border-surface-border">3 min</span>
              </div>
              <h3 class="font-display font-bold text-lg text-white mb-2">Estilo MMA / UFC</h3>
              <p class="text-xs sm:text-sm text-titanium-300 leading-relaxed">
                Arena blindada de policarbonato. Spinners, tambores e flippers disputam por nocaute (K.O.) ou decisão dos juízes em dano, agressividade e controle.
              </p>
            </div>
          </div>

          <div class="agency-card p-6 rounded-2xl bg-surface/90 border border-surface-border flex flex-col justify-between">
            <div>
              <div class="flex items-center justify-between mb-3">
                <span class="text-[10px] font-mono font-bold uppercase tracking-widest text-sky-400">02 · Autônomos</span>
                <span class="text-[10px] font-mono px-2 py-0.5 rounded bg-surface-raised text-titanium-400 border border-surface-border">Zero R/C</span>
              </div>
              <h3 class="font-display font-bold text-lg text-white mb-2">Sumô &amp; Seguidor</h3>
              <p class="text-xs sm:text-sm text-titanium-300 leading-relaxed">
                Sensores infravermelhos, ultrassônicos e algoritmos embarcados decidem em milissegundos para vencer no dohyō ou bater recordes de pista.
              </p>
            </div>
          </div>

          <div class="agency-card p-6 rounded-2xl bg-surface/90 border border-surface-border flex flex-col justify-between">
            <div>
              <div class="flex items-center justify-between mb-3">
                <span class="text-[10px] font-mono font-bold uppercase tracking-widest text-emerald-400">03 · Engenharia</span>
                <span class="text-[10px] font-mono px-2 py-0.5 rounded bg-surface-raised text-titanium-400 border border-surface-border">NEAC</span>
              </div>
              <h3 class="font-display font-bold text-lg text-white mb-2">Hardware Proprietário</h3>
              <p class="text-xs sm:text-sm text-titanium-300 leading-relaxed">
                Projeto integral no NEAC/UFCI-MG: usinagem CNC em Hardox, alumínio aeronáutico, titânio e polímeros, além de PCBs de potência próprias.
              </p>
            </div>
          </div>
        </div>

        <p class="mt-4 text-[11px] font-mono text-titanium-400 text-center">
          Regulamentos oficiais RoboCore Experience (RCX) e torneios internacionais · Histórico oficial da equipe.
        </p>

      </div>
    </div>

    <!-- ========================================================= -->
    <!-- 4. FAÇA PARTE DA NOSSA JORNADA                            -->
    <!-- ========================================================= -->
    <div class="max-w-7xl mx-auto w-full" style="margin-top: 6.5rem; margin-bottom: 5.5rem;">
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
            <a href="#parcerias" onclick="switchView('parcerias');" class="btn-journey-sponsor touch-target px-6 py-3.5 rounded-xl font-mono text-xs uppercase tracking-wider font-bold text-center active:scale-95 whitespace-nowrap">
              <span data-i18n="hero_journey_btn_sponsors">Seja um Apoiador</span>
            </a>
            <a href="#contato" onclick="switchView('contato');" class="btn-journey-contact touch-target px-6 py-3.5 rounded-xl font-mono text-xs uppercase tracking-wider font-semibold text-center active:scale-95 whitespace-nowrap">
              <span data-i18n="hero_journey_btn_contact">Fale Conosco</span>
            </a>
          </div>
        </div>
      </div>
    </div>

    </div>
  </section>

  <!-- 02. SOBRE NÓS (01 · HISTÓRIA & ENGENHARIA) -->
  <section id="sobre" class="spa-view relative py-28 px-4 sm:px-6 lg:px-8 z-10 overflow-hidden">

    <div class="max-w-7xl mx-auto">
      <div class="mb-12 border-b border-surface-border pb-8 max-w-3xl">
        <span class="text-xs font-mono font-bold tracking-[0.25em] text-primary uppercase block mb-2" data-i18n="about_eyebrow">01 · HISTÓRIA & ESTRUTURA</span>
        <h1 class="font-display font-black text-3xl sm:text-5xl text-white uppercase tracking-tight mb-4">
          <span id="title-glitch-sobre"><span class="hero-glitch-word word-white" data-part-index="0" data-text="DUAS DÉCADAS DE">DUAS DÉCADAS DE</span> <span class="hero-glitch-word word-red" data-part-index="1" data-text="ENGENHARIA APLICADA">ENGENHARIA APLICADA</span></span>
        </h1>
        <p class="text-sm text-titanium-400 font-sans leading-relaxed" data-i18n="about_desc">
          Fundado em 2004 na UFCI-MG (antigo CEFET-MG), o Trincabotz consolida conhecimentos acadêmicos em projetos mecânicos, firmware embarcado e gestão industrial.
        </p>
      </div>

      <!-- ESTATÍSTICAS ROBOCORE & PÓDIOS LIGHTWEIGHT (LADO A LADO · DESIGN MINIMALISTA) -->
      <div id="sobre-robocore-stats" class="mb-16 pb-12 border-b border-surface-border">
        <div class="grid grid-cols-1 md:grid-cols-2 gap-6 items-stretch">
          
          <!-- COLUNA 1: RESUMO DE ESTATÍSTICAS ROBOCORE -->
          <div class="p-6 sm:p-7 rounded-2xl bg-surface/90 border border-surface-border flex flex-col justify-between">
            <div>
              <div class="flex items-center justify-between gap-2 mb-4">
                <span class="text-[10px] font-mono font-bold tracking-[0.2em] text-primary uppercase">Estatísticas Oficiais · RoboCore</span>
                <span class="text-[10px] font-mono text-titanium-400">#13 no Event Manager</span>
              </div>
              <h2 class="font-display font-black text-xl sm:text-2xl text-white tracking-tight mb-2">
                5ª Maior Equipe do Brasil
              </h2>
              <p class="text-xs text-titanium-300 leading-relaxed mb-6">
                Histórico consolidado do Trincabotz UFCI-MG no circuito nacional RoboCore (RCX, Winter Challenge e etapas nacionais).
              </p>

              <!-- 4 KPIs em Grid Clean sem caixas -->
              <div class="grid grid-cols-2" style="column-gap: 2rem; row-gap: 1.5rem;">
                <div>
                  <div class="text-[10px] font-mono uppercase tracking-wider text-titanium-400 mb-1">Ranking Nacional</div>
                  <div class="font-display font-black text-xl sm:text-2xl text-white">5ª Maior</div>
                  <div class="text-[11px] font-sans text-titanium-400 mt-1">Entre todas equipes BR</div>
                </div>
                <div>
                  <div class="text-[10px] font-mono uppercase tracking-wider text-titanium-400 mb-1">Pódios Oficiais</div>
                  <div class="font-display font-black text-xl sm:text-2xl text-white">53 Pódios</div>
                  <div class="text-[11px] font-sans text-titanium-400 mt-1">12 Ouro · 22 Prata · 19 Bronze</div>
                </div>
                <div class="pb-2">
                  <div class="text-[10px] font-mono uppercase tracking-wider text-titanium-400 mb-1">Histórico em Arena</div>
                  <div class="font-display font-black text-xl sm:text-2xl text-white">36 Eventos</div>
                  <div class="text-[11px] font-sans text-titanium-400 mt-1">343 classificações registradas</div>
                </div>
                <div class="pb-2">
                  <div class="text-[10px] font-mono uppercase tracking-wider text-titanium-400 mb-1">Ranking Lightweight</div>
                  <div class="font-display font-black text-xl sm:text-2xl text-white">#2 e #3</div>
                  <div class="text-[11px] font-sans text-titanium-400 mt-1">Astérion (#2) e Cáragor (#3)</div>
                </div>
              </div>
            </div>

            <div class="mt-5 pt-4 border-t border-surface-border/60 flex items-center justify-between text-[10px] font-mono text-titanium-400">
              <span>Fonte: RoboCore Event Manager</span>
              <a href="https://events.robocore.net/teams/13/results" target="_blank" rel="noopener noreferrer" class="text-titanium-300 hover:text-white underline underline-offset-4 transition-colors">Ver resultados ↗</a>
            </div>
          </div>

          <!-- COLUNA 2: HEGEMONIA RECENTE LIGHTWEIGHT -->
          <div class="p-6 sm:p-7 rounded-2xl bg-surface/90 border border-surface-border flex flex-col justify-between">
            <div>
              <div class="flex items-center justify-between gap-2 mb-4">
                <span class="text-[10px] font-mono font-bold tracking-[0.2em] text-primary uppercase">Categoria Lightweight</span>
                <span class="text-[10px] font-mono text-titanium-300 px-2 py-0.5 rounded bg-surface-raised border border-surface-border/60">27,2 kg / 60 lb</span>
              </div>
              <h2 class="font-display font-black text-xl sm:text-2xl text-white tracking-tight mb-2">
                Pódios Recentes (Últimos 5 Anos)
              </h2>
              <p class="text-xs text-titanium-300 leading-relaxed mb-6">
                5 pódios em 4 edições consecutivas com Astérion (35V/22D) e Cáragor (18V/13D).
              </p>

              <!-- 4 Edições Recentes em Grid Clean sem caixas -->
              <div class="grid grid-cols-2" style="column-gap: 2rem; row-gap: 1.5rem;">
                <div class="pb-4">
                  <div class="flex items-center justify-between mb-1">
                    <span class="text-[10px] font-mono text-primary font-bold">2026</span>
                    <span class="text-[10px] font-mono text-amber-400 font-semibold">3º · Bronze</span>
                  </div>
                  <div class="font-display font-bold text-sm text-white">RCX Mauá</div>
                  <div class="text-[11px] font-sans text-titanium-400 mt-1">Astérion no pódio Lightweight</div>
                </div>

                <div class="pb-4">
                  <div class="flex items-center justify-between mb-1">
                    <span class="text-[10px] font-mono text-primary font-bold">2025</span>
                    <span class="text-[10px] font-mono text-amber-300 font-semibold">1º e 2º · Dobradinha</span>
                  </div>
                  <div class="font-display font-bold text-sm text-white">RCX CPBR17</div>
                  <div class="text-[11px] font-sans text-titanium-400 mt-1">Cáragor (Ouro) e Astérion (Prata)</div>
                </div>

                <div class="pb-2">
                  <div class="flex items-center justify-between mb-1">
                    <span class="text-[10px] font-mono text-primary font-bold">2024</span>
                    <span class="text-[10px] font-mono text-amber-400 font-semibold">3º · Bronze</span>
                  </div>
                  <div class="font-display font-bold text-sm text-white">RCX CPBR16</div>
                  <div class="text-[11px] font-sans text-titanium-400 mt-1">Cáragor 3º lugar geral</div>
                </div>

                <div class="pb-2">
                  <div class="flex items-center justify-between mb-1">
                    <span class="text-[10px] font-mono text-primary font-bold">2022</span>
                    <span class="text-[10px] font-mono text-amber-300 font-semibold">1º · Campeão</span>
                  </div>
                  <div class="font-display font-bold text-sm text-white">RCX CPBR14</div>
                  <div class="text-[11px] font-sans text-titanium-400 mt-1">Astérion campeão nacional</div>
                </div>
              </div>
            </div>

            <div class="mt-5 pt-4 border-t border-surface-border/60 flex items-center justify-between text-[10px] font-mono text-titanium-400">
              <span>Ranking Histórico</span>
              <a href="https://rank.robocore.net/lightweight" target="_blank" rel="noopener noreferrer" class="text-titanium-300 hover:text-white underline underline-offset-4 transition-colors">Tabela Lightweight ↗</a>
            </div>
          </div>

        </div>
      </div>

      <!-- GRÁFICO INTERATIVO DE EVOLUÇÃO DE TROFÉUS & DESEMPENHO OFICIAL (PADRÃO CEFAST AERODESIGN) -->
      <style>
        .trinca-evo-scroll {{
          overflow-x: auto;
          padding-bottom: 0.5rem;
          scrollbar-width: none;
        }}
        .trinca-evo-scroll::-webkit-scrollbar {{
          display: none;
        }}
        .trinca-evo-svg {{
          display: block;
          width: 100%;
          height: auto;
          overflow: visible;
          user-select: none;
        }}
        .trinca-evo-grid-line {{
          stroke: rgba(255, 255, 255, 0.12);
          stroke-width: 1;
          stroke-dasharray: 2 6;
        }}
        body.theme-light .trinca-evo-grid-line {{
          stroke: rgba(15, 23, 42, 0.14);
        }}
        .trinca-evo-axis-label {{
          fill: #8C95A6;
          font: 600 11px 'JetBrains Mono', monospace;
        }}
        body.theme-light .trinca-evo-axis-label,
        body.theme-light .trinca-evo-year-label {{
          fill: #475569;
        }}
        .trinca-evo-line {{
          fill: none;
          stroke: #EC3136;
          stroke-width: 3.25;
          stroke-linecap: round;
          stroke-linejoin: round;
        }}
        .trinca-evo-area {{
          fill: url(#trinca-evo-area-grad);
          pointer-events: none;
        }}
        .trinca-evo-point {{
          cursor: pointer;
          outline: none;
          pointer-events: all;
        }}
        .trinca-evo-point-hit {{
          fill: rgba(255, 255, 255, 0.001);
          pointer-events: all;
        }}
        .trinca-evo-point-dot {{
          fill: #EC3136;
          stroke: #161B33;
          stroke-width: 2.5;
          transition: r 0.16s ease, fill 0.16s ease, stroke 0.16s ease;
        }}
        body.theme-light .trinca-evo-point-dot {{
          stroke: #FFFFFF;
        }}
        .trinca-evo-point:hover .trinca-evo-point-dot,
        .trinca-evo-point:focus .trinca-evo-point-dot,
        .trinca-evo-point.is-selected .trinca-evo-point-dot {{
          fill: #FFFFFF;
          stroke: #EC3136;
          stroke-width: 4;
          r: 7.5;
        }}
        .trinca-evo-val-label {{
          fill: #F0F2F5;
          font: 700 11.5px 'Inter', sans-serif;
          transition: fill 0.16s ease;
        }}
        body.theme-light .trinca-evo-val-label {{
          fill: #0F172A;
        }}
        .trinca-evo-point.is-selected .trinca-evo-val-label,
        .trinca-evo-point:hover .trinca-evo-val-label {{
          fill: #EC3136;
          font-weight: 800;
        }}
        .trinca-evo-year-label {{
          fill: #8C95A6;
          font: 500 11px 'JetBrains Mono', monospace;
          transition: fill 0.16s ease;
        }}
        .trinca-evo-point.is-selected .trinca-evo-year-label,
        .trinca-evo-point:hover .trinca-evo-year-label {{
          fill: #FFFFFF;
          font-weight: 700;
        }}
        body.theme-light .trinca-evo-point.is-selected .trinca-evo-year-label,
        body.theme-light .trinca-evo-point:hover .trinca-evo-year-label {{
          fill: #0F172A;
        }}
        .trinca-evo-metric-btn.is-active {{
          background-color: var(--color-primary) !important;
          border-color: var(--color-primary) !important;
          color: #FFFFFF !important;
        }}
      </style>

      <div id="trinca-evolution-panel" class="rounded-2xl bg-surface/90 border border-surface-border mb-12" style="padding: 2rem 2.25rem;">
        <!-- CABEÇALHO DO GRÁFICO + SELETOR DE MÉTRICAS -->
        <div class="flex flex-col lg:flex-row lg:items-end justify-between gap-6 pb-6 border-b border-surface-border">
          <div class="max-w-xl">
            <span class="text-[10px] font-mono font-bold tracking-[0.2em] text-primary uppercase block mb-2">
              01 / HISTÓRICO COMPETITIVO OFICIAL · TODAS AS CATEGORIAS
            </span>
            <h2 id="trinca-evo-main-title" class="font-display font-black text-2xl sm:text-3xl text-white uppercase tracking-tight">
              EVOLUÇÃO NO NÚMERO DE TROFÉUS
            </h2>
            <p id="trinca-evo-subtitle" class="text-xs font-sans text-titanium-400 mt-2 leading-relaxed">
              Trajetória acumulada de 94 troféus oficiais documentados (RoboCore, CoRA UFMG, FINIT, Summit SC, Copa Turing, Salão de Robótica, IWCA, RoboGames EUA, Techfest e TechnoXian Índia). Selecione um ponto para ver os dados do ano.
            </p>
          </div>

          <div class="trinca-evo-metrics-row shrink-0" role="group" aria-label="Selecionar métrica de evolução">
            <button type="button" onclick="window.setTrincaEvoMetric('cumTrophies')" data-evo-metric="cumTrophies" class="trinca-evo-metric-btn shrink-0 whitespace-nowrap bg-primary text-white touch-target rounded-xl border border-primary font-mono text-[11px] uppercase tracking-wider transition-all cursor-pointer font-semibold" style="padding: 0.55rem 0.95rem;">
              Troféus Acumulados (94)*
            </button>
            <button type="button" onclick="window.setTrincaEvoMetric('trophiesYear')" data-evo-metric="trophiesYear" class="trinca-evo-metric-btn shrink-0 whitespace-nowrap touch-target rounded-xl border border-surface-border font-mono text-[11px] uppercase tracking-wider text-titanium-300 hover:text-white transition-all cursor-pointer" style="padding: 0.55rem 0.95rem;">
              Troféus no Ano
            </button>
            <button type="button" onclick="window.setTrincaEvoMetric('rcScoreTotal')" data-evo-metric="rcScoreTotal" class="trinca-evo-metric-btn shrink-0 whitespace-nowrap touch-target rounded-xl border border-surface-border font-mono text-[11px] uppercase tracking-wider text-titanium-300 hover:text-white transition-all cursor-pointer" style="padding: 0.55rem 0.95rem;">
              Pontuação RoboCore
            </button>
            <button type="button" onclick="window.setTrincaEvoMetric('eventsCount')" data-evo-metric="eventsCount" class="trinca-evo-metric-btn shrink-0 whitespace-nowrap touch-target rounded-xl border border-surface-border font-mono text-[11px] uppercase tracking-wider text-titanium-300 hover:text-white transition-all cursor-pointer" style="padding: 0.55rem 0.95rem;">
              Competições (62)
            </button>
          </div>
        </div>

        <!-- ÁREA DO GRÁFICO SVG INTERATIVO -->
        <div class="pt-6 pb-2">
          <div id="trinca-evo-scroll-wrap" class="trinca-evo-scroll">
            <svg id="trinca-evolution-svg" class="trinca-evo-svg" role="group" aria-label="Evolução anual do Trincabotz em troféus, pontuação RoboCore e competições."></svg>
          </div>

          <!-- BARRA DE PROGRESSO HORIZONTAL ESTILO AERO -->
          <div class="mt-3">
            <div class="w-full rounded-full overflow-hidden" style="height: 6px; background-color: rgba(255, 255, 255, 0.08);">
              <div id="trinca-evo-progress-fill" class="h-full rounded-full transition-all duration-200" style="width: 94%; background: linear-gradient(90deg, #C81E23, #EC3136);"></div>
            </div>
            <div class="flex flex-wrap items-center justify-between gap-2 mt-2 text-[11px] font-mono text-titanium-400">
              <span class="hidden sm:inline">Clique ou passe o cursor sobre um ponto para explorar os dados oficiais do ano.</span>
              <span class="sm:hidden">Toque em um ano abaixo ou arraste o gráfico para explorar.</span>
              <span>★ Indica temporada com pódio internacional (EUA / Índia)</span>
            </div>
            <!-- CHIPS RÁPIDOS DE TEMPORADA NO MOBILE (ALVOS >=44PX) -->
            <div id="trinca-evo-mobile-chips" class="flex sm:hidden items-center gap-2 overflow-x-auto pt-3 pb-1" aria-label="Selecionar ano da temporada"></div>
          </div>
        </div>

        <!-- PAINEL DE INSPEÇÃO DO ANO SELECIONADO (CLEAN, SEM CAIXAS ANINHADAS) -->
        <div id="trinca-evo-year-inspector" class="mt-6 pt-6 border-t border-surface-border"></div>

        <!-- RODAPÉ DE FONTES OFICIAIS -->
        <div class="mt-6 pt-4 border-t border-surface-border flex flex-col gap-3 text-[10px] font-mono text-titanium-400">
          <p class="leading-relaxed text-titanium-400/90">
            * <strong class="text-titanium-300">Nota Metodológica e de Registro:</strong> A contagem apresentada reflete exclusivamente as premiações com lastro documental público ou registro oficial digitalizado até a presente data. Este levantamento não esgota o acervo físico total de troféus do Trincabotz, uma vez que contempla histórico desde 2004: incluindo competições de acesso restrito à imprensa, torneios internos/regionais e edições anteriores à digitalização dos arquivos, cujos registros oficiais não se encontram mais disponíveis para consulta pública, remanescendo apenas os troféus físicos no acervo da equipe.
          </p>
          <div class="flex flex-wrap items-center justify-between gap-4">
            <span>Fontes Oficiais: Tabela Oficial de Premiações Trincabotz · Tapout.gg · RoboCore Event Manager (#13) · RoboCore Elo · CEFET-MG · RoboGames · Techfest · TechnoXian</span>
            <div class="flex flex-wrap items-center" style="gap: 1rem;">
              <a href="https://drive.google.com/file/d/1ADzVnBak5x67XqTyeAAsUlnE5IUFOG97/view" target="_blank" rel="noopener noreferrer" class="text-titanium-300 hover:text-white underline underline-offset-4 transition-colors">Tabela de Premiações ↗</a>
              <a href="https://app.tapout.gg/teams/Trincabotz%20CEFET-MG" target="_blank" rel="noopener noreferrer" class="text-titanium-300 hover:text-white underline underline-offset-4 transition-colors">Tapout.gg ↗</a>
              <a href="https://events.robocore.net/teams/13/results" target="_blank" rel="noopener noreferrer" class="text-titanium-300 hover:text-white underline underline-offset-4 transition-colors">RoboCore Resultados ↗</a>
              <a href="https://rank.robocore.net/lightweight" target="_blank" rel="noopener noreferrer" class="text-titanium-300 hover:text-white underline underline-offset-4 transition-colors">RoboCore Ranking ↗</a>
            </div>
          </div>
        </div>
      </div>


      <!-- SUBDIVISÃO EM TRÊS ÁREAS DE ENGENHARIA -->
      <div class="mt-14 pt-12 border-t border-surface-border">
        <div class="mb-8 max-w-3xl">
          <span class="text-xs font-mono font-bold tracking-[0.25em] text-primary uppercase block mb-2" data-i18n="about_areas_eyebrow">ESTRUTURA TÉCNICA · TRÊS FRENTES DE ATUAÇÃO</span>
          <h2 class="font-display font-bold text-2xl sm:text-3xl text-white tracking-tight" data-i18n="about_areas_title">
            Como nos Organizamos: Nossas Três Áreas
          </h2>
          <p class="text-sm text-titanium-400 font-sans leading-relaxed mt-2" data-i18n="about_areas_desc">
            O Trincabotz é estruturado em três áreas integradas e complementares. Cada membro atua diretamente em projetos multidisciplinares com equipamentos de precisão, simuladores de ponta e metodologias profissionais da indústria:
          </p>
        </div>

      <!-- 3 NÚCLEOS (HIERÁRQUICOS) -->
      <div class="grid grid-cols-1 md:grid-cols-3 gap-6 mb-16">
        <!-- NÚCLEO 01: MECÂNICA -->
        <div class="area-card p-8 rounded-xl bg-surface border border-surface-border flex flex-col justify-between">
          <div>
            <span class="text-[10px] font-mono uppercase tracking-widest text-titanium-400 block mb-2" data-i18n="div_1_tag">Núcleo 01</span>
            <h3 class="font-display font-bold text-2xl text-white uppercase mb-1" data-i18n="div_1_title">Mecânica</h3>
            <p class="text-xs font-mono text-primary font-medium uppercase mb-4" data-i18n="div_1_sub">CAD, FEA, Usinagem & Resistência</p>
            <p class="text-xs text-titanium-400 font-sans leading-relaxed mb-5" data-i18n="div_1_desc">
              Modelagem 3D em SolidWorks, análise por elementos finitos, dimensionamento de eixos e mancais, cortes CNC a jato d'água e soldagem TIG em aços de alta resistência, ligas especiais e polímeros industriais, com direito a certificações profissionais CSWA e CSWP da Dassault Systèmes.
            </p>
          </div>
          <div class="pt-4 border-t border-surface-border/70">
            <div class="text-[10px] font-mono uppercase tracking-wider text-white font-semibold mb-3" data-i18n="softwares_taught_label">Softwares Ensinados</div>
            <div class="grid grid-cols-2 gap-2.5 text-[11px] font-sans text-titanium-200">
              <a href="https://www.solidworks.com/product/solidworks-3d-cad" target="_blank" rel="noopener noreferrer" class="flex items-center gap-2 hover:text-white transition-colors" style="min-height:auto"><img src="assets/software/solidworks.svg" alt="" aria-hidden="true" class="w-5 h-5 object-contain shrink-0"><span>SolidWorks</span></a>
              <a href="https://www.solidworks.com/product/solidworks-simulation" target="_blank" rel="noopener noreferrer" class="flex items-center gap-2 hover:text-white transition-colors" style="min-height:auto"><img src="assets/software/solidworks.svg" alt="" aria-hidden="true" class="w-5 h-5 object-contain shrink-0"><span>SW Simulation</span></a>
              <a href="https://www.solidworks.com/product/solidworks-pdm" target="_blank" rel="noopener noreferrer" class="flex items-center gap-2 hover:text-white transition-colors" style="min-height:auto"><img src="assets/software/solidworks.svg" alt="" aria-hidden="true" class="w-5 h-5 object-contain shrink-0"><span>SW PDM &amp; CAM</span></a>
              <a href="https://www.autodesk.com/products/autocad/overview" target="_blank" rel="noopener noreferrer" class="flex items-center gap-2 hover:text-white transition-colors" style="min-height:auto"><img src="assets/software/autocad.svg" alt="" aria-hidden="true" class="w-5 h-5 object-contain shrink-0"><span>AutoCAD 2D/3D</span></a>
              <a href="https://www.autodesk.com/products/autocad/included-toolsets/autocad-mechanical" target="_blank" rel="noopener noreferrer" class="flex items-center gap-2 hover:text-white transition-colors" style="min-height:auto"><img src="assets/software/autocad.svg" alt="" aria-hidden="true" class="w-5 h-5 object-contain shrink-0"><span>AutoCAD Mech</span></a>
              <a href="https://www.autodesk.com/products/autocad/included-toolsets/autocad-electrical" target="_blank" rel="noopener noreferrer" class="flex items-center gap-2 hover:text-white transition-colors" style="min-height:auto"><img src="assets/software/autocad.svg" alt="" aria-hidden="true" class="w-5 h-5 object-contain shrink-0"><span>AutoCAD Elec</span></a>
              <a href="https://www.prusa3d.com/page/prusaslicer_424/" target="_blank" rel="noopener noreferrer" class="flex items-center gap-2 hover:text-white transition-colors" style="min-height:auto"><img src="assets/software/prusaslicer.svg" alt="" aria-hidden="true" class="w-5 h-5 object-contain shrink-0"><span>PrusaSlicer</span></a>
              <a href="https://bambulab.com/en/download/studio" target="_blank" rel="noopener noreferrer" class="flex items-center gap-2 hover:text-white transition-colors" style="min-height:auto"><img src="assets/software/bambulab.svg" alt="" aria-hidden="true" class="w-5 h-5 object-contain shrink-0"><span>Bambu Studio</span></a>
              <a href="https://ultimaker.com/software/ultimaker-cura/" target="_blank" rel="noopener noreferrer" class="flex items-center gap-2 hover:text-white transition-colors" style="min-height:auto"><img src="assets/software/cura.svg" alt="" aria-hidden="true" class="w-5 h-5 object-contain shrink-0"><span>UltiMaker Cura</span></a>
            </div>
          </div>
        </div>

        <!-- NÚCLEO 02: ELETRÔNICA -->
        <div class="area-card p-8 rounded-xl bg-surface border border-surface-border flex flex-col justify-between">
          <div>
            <span class="text-[10px] font-mono uppercase tracking-widest text-titanium-400 block mb-2" data-i18n="div_2_tag">Núcleo 02</span>
            <h3 class="font-display font-bold text-2xl text-white uppercase mb-1" data-i18n="div_2_title">Eletrônica</h3>
            <p class="text-xs font-mono text-primary font-medium uppercase mb-4" data-i18n="div_2_sub">PCBs, Firmware & Potência</p>
            <p class="text-xs text-titanium-400 font-sans leading-relaxed mb-5" data-i18n="div_2_desc">
              Projeto de placas de circuito impresso multicamadas, firmware em C/C++ para STM32, dimensionamento de pontes H de alta corrente e segurança em baterias LiPo.
            </p>
          </div>
          <div class="pt-4 border-t border-surface-border/70">
            <div class="text-[10px] font-mono uppercase tracking-wider text-white font-semibold mb-3" data-i18n="softwares_taught_label">Softwares Ensinados</div>
            <div class="grid grid-cols-2 gap-2.5 text-[11px] font-sans text-titanium-200">
              <a href="https://www.altium.com/altium-designer" target="_blank" rel="noopener noreferrer" class="flex items-center gap-2 hover:text-white transition-colors" style="min-height:auto"><img src="assets/software/altium.svg" alt="" aria-hidden="true" class="w-5 h-5 object-contain shrink-0"><span>Altium</span></a>
              <a href="https://www.cadence.com/en_US/home/tools/pcb-design-and-analysis.html" target="_blank" rel="noopener noreferrer" class="flex items-center gap-2 hover:text-white transition-colors" style="min-height:auto"><img src="assets/software/cadence.svg" alt="" aria-hidden="true" class="w-5 h-5 object-contain shrink-0"><span>Cadence</span></a>
              <a href="https://code.visualstudio.com/docs" target="_blank" rel="noopener noreferrer" class="flex items-center gap-2 hover:text-white transition-colors" style="min-height:auto"><img src="assets/software/vscode.svg" alt="" aria-hidden="true" class="w-5 h-5 object-contain shrink-0"><span>VS Code</span></a>
              <a href="https://isocpp.org/about" target="_blank" rel="noopener noreferrer" class="flex items-center gap-2 hover:text-white transition-colors" style="min-height:auto"><img src="assets/software/cplusplus.svg" alt="" aria-hidden="true" class="w-5 h-5 object-contain shrink-0"><span>C++</span></a>
              <a href="https://learn.microsoft.com/dotnet/csharp/tour-of-csharp/" target="_blank" rel="noopener noreferrer" class="flex items-center gap-2 hover:text-white transition-colors" style="min-height:auto"><img src="assets/software/csharp.svg" alt="" aria-hidden="true" class="w-5 h-5 object-contain shrink-0"><span>C#</span></a>
              <a href="https://www.python.org/about/" target="_blank" rel="noopener noreferrer" class="flex items-center gap-2 hover:text-white transition-colors" style="min-height:auto"><img src="assets/software/python.svg" alt="" aria-hidden="true" class="w-5 h-5 object-contain shrink-0"><span>Python</span></a>
              <a href="https://www.st.com/en/development-tools/stm32cubeide.html" target="_blank" rel="noopener noreferrer" class="flex items-center gap-2 hover:text-white transition-colors" style="min-height:auto"><img src="assets/software/stmicro.svg" alt="" aria-hidden="true" class="w-5 h-5 object-contain shrink-0"><span>STM CubeIDE</span></a>
              <a href="https://www.st.com/en/development-tools/stm32cubemx.html" target="_blank" rel="noopener noreferrer" class="flex items-center gap-2 hover:text-white transition-colors" style="min-height:auto"><img src="assets/software/stmicro.svg" alt="" aria-hidden="true" class="w-5 h-5 object-contain shrink-0"><span>STM CubeMX</span></a>
              <a href="https://www.st.com/en/development-tools/stm32cubeprog.html" target="_blank" rel="noopener noreferrer" class="flex items-center gap-2 hover:text-white transition-colors" style="min-height:auto"><img src="assets/software/stmicro.svg" alt="" aria-hidden="true" class="w-5 h-5 object-contain shrink-0"><span>STM CubeProg</span></a>
              <a href="https://www.microchip.com/en-us/tools-resources/develop/mplab-x-ide" target="_blank" rel="noopener noreferrer" class="flex items-center gap-2 hover:text-white transition-colors" style="min-height:auto"><img src="assets/software/microchip.svg" alt="" aria-hidden="true" class="w-5 h-5 object-contain shrink-0"><span>MPLAB X IDE</span></a>
              <a href="https://github.com/about" target="_blank" rel="noopener noreferrer" class="flex items-center gap-2 hover:text-white transition-colors" style="min-height:auto"><img src="assets/software/github.svg" alt="" aria-hidden="true" class="sw-invert w-5 h-5 object-contain shrink-0"><span>GitHub</span></a>
              <a href="https://www.gitbook.com/about" target="_blank" rel="noopener noreferrer" class="flex items-center gap-2 hover:text-white transition-colors" style="min-height:auto"><img src="assets/software/gitbook.svg" alt="" aria-hidden="true" class="w-5 h-5 object-contain shrink-0"><span>GitBook</span></a>
              <a href="https://www.labcenter.com/simulation/" target="_blank" rel="noopener noreferrer" class="flex items-center gap-2 hover:text-white transition-colors" style="min-height:auto"><img src="assets/software/proteus.svg" alt="" aria-hidden="true" class="w-5 h-5 object-contain shrink-0"><span>Proteus</span></a>
              <a href="https://www.kicad.org/about/kicad/" target="_blank" rel="noopener noreferrer" class="flex items-center gap-2 hover:text-white transition-colors" style="min-height:auto"><img src="assets/software/kicad.svg" alt="" aria-hidden="true" class="w-5 h-5 object-contain shrink-0"><span>KiCad</span></a>
            </div>
          </div>
        </div>

        <!-- NÚCLEO 03: GESTÃO & MÍDIA -->
        <div class="area-card p-8 rounded-xl bg-surface border border-surface-border flex flex-col justify-between">
          <div>
            <span class="text-[10px] font-mono uppercase tracking-widest text-titanium-400 block mb-2" data-i18n="div_3_tag">Núcleo 03</span>
            <h3 class="font-display font-bold text-2xl text-white uppercase mb-1" data-i18n="div_3_title">Gestão & Mídia</h3>
            <p class="text-xs font-mono text-primary font-medium uppercase mb-4" data-i18n="div_3_sub">Parcerias & Operações</p>
            <p class="text-xs text-titanium-400 font-sans leading-relaxed mb-5" data-i18n="div_3_desc">
              Captação de apoios industriais, prestação de contas, produção audiovisual dos combates, gestão de logística e cronograma de torneios.
            </p>
          </div>
          <div class="pt-4 border-t border-surface-border/70">
            <div class="text-[10px] font-mono uppercase tracking-wider text-white font-semibold mb-3" data-i18n="softwares_taught_label">Softwares Ensinados</div>
            <div class="grid grid-cols-2 gap-2.5 text-[11px] font-sans text-titanium-200">
              <a href="https://www.adobe.com/products/photoshop.html" target="_blank" rel="noopener noreferrer" class="flex items-center gap-2 hover:text-white transition-colors" style="min-height:auto"><img src="assets/software/photoshop.svg" alt="" aria-hidden="true" class="w-5 h-5 object-contain shrink-0"><span>Photoshop</span></a>
              <a href="https://www.adobe.com/products/illustrator.html" target="_blank" rel="noopener noreferrer" class="flex items-center gap-2 hover:text-white transition-colors" style="min-height:auto"><img src="assets/software/illustrator.svg" alt="" aria-hidden="true" class="w-5 h-5 object-contain shrink-0"><span>Illustrator</span></a>
              <a href="https://www.adobe.com/products/premiere.html" target="_blank" rel="noopener noreferrer" class="flex items-center gap-2 hover:text-white transition-colors" style="min-height:auto"><img src="assets/software/premiere.svg" alt="" aria-hidden="true" class="w-5 h-5 object-contain shrink-0"><span>Premiere</span></a>
              <a href="https://www.adobe.com/products/photoshop-lightroom.html" target="_blank" rel="noopener noreferrer" class="flex items-center gap-2 hover:text-white transition-colors" style="min-height:auto"><img src="assets/software/lightroom.svg" alt="" aria-hidden="true" class="w-5 h-5 object-contain shrink-0"><span>Lightroom</span></a>
              <a href="https://www.canva.com/about/" target="_blank" rel="noopener noreferrer" class="flex items-center gap-2 hover:text-white transition-colors" style="min-height:auto"><img src="assets/software/canva.svg" alt="" aria-hidden="true" class="w-5 h-5 object-contain shrink-0"><span>Canva</span></a>
              <a href="https://www.capcut.com/about" target="_blank" rel="noopener noreferrer" class="flex items-center gap-2 hover:text-white transition-colors" style="min-height:auto"><img src="assets/software/capcut.png" alt="" aria-hidden="true" class="w-5 h-5 object-contain shrink-0"><span>CapCut</span></a>
              <a href="https://www.microsoft.com/power-platform/products/power-bi" target="_blank" rel="noopener noreferrer" class="flex items-center gap-2 hover:text-white transition-colors" style="min-height:auto"><img src="assets/software/powerbi.svg" alt="" aria-hidden="true" class="w-5 h-5 object-contain shrink-0"><span>Power BI</span></a>
              <a href="https://www.microsoft.com/microsoft-365/excel" target="_blank" rel="noopener noreferrer" class="flex items-center gap-2 hover:text-white transition-colors" style="min-height:auto"><img src="assets/software/excel.svg" alt="" aria-hidden="true" class="w-5 h-5 object-contain shrink-0"><span>Excel</span></a>
              <a href="https://obsproject.com/about" target="_blank" rel="noopener noreferrer" class="flex items-center gap-2 hover:text-white transition-colors" style="min-height:auto"><img src="assets/software/obs.svg" alt="" aria-hidden="true" class="sw-invert w-5 h-5 object-contain shrink-0"><span>OBS Studio</span></a>
              <a href="https://www.blackmagicdesign.com/products/davinciresolve" target="_blank" rel="noopener noreferrer" class="flex items-center gap-2 hover:text-white transition-colors" style="min-height:auto"><img src="assets/software/davinci.png" alt="" aria-hidden="true" class="w-5 h-5 object-contain shrink-0"><span>DaVinci</span></a>
              <a href="https://www.figma.com/about/" target="_blank" rel="noopener noreferrer" class="flex items-center gap-2 hover:text-white transition-colors" style="min-height:auto"><img src="assets/software/figma.svg" alt="" aria-hidden="true" class="w-5 h-5 object-contain shrink-0"><span>Figma</span></a>
            </div>
          </div>
        </div>
      </div>

      </div>

      <!-- O LABORATÓRIO & O ECOSSISTEMA DO NEAC -->
      <div class="mt-12 pt-12 border-t border-surface-border">
        <div class="mb-8">
          <span class="text-xs font-mono font-bold tracking-[0.25em] text-primary uppercase block mb-2">Campus II · Prédio 10</span>
          <h2 class="font-display font-bold text-2xl sm:text-3xl text-white tracking-tight">
            O Laboratório &amp; o Núcleo de Engenharia Aplicada a Competições (NEAC)
          </h2>
          <p class="text-sm text-titanium-400 font-sans leading-relaxed mt-2 max-w-3xl">
            Sediado no Campus II da UFCI-MG (antigo CEFET-MG) e articulado junto ao Departamento de Engenharia de Materiais (DEMAT), nosso laboratório é um polo de prototipagem pesada, instrumentação de potência e eletrônica embarcada.
          </p>
        </div>

        <div class="grid grid-cols-1 lg:grid-cols-12 gap-6 mb-8">
          
          <!-- INFRAESTRUTURA DO LABORATÓRIO (7 COLS) -->
          <div class="lg:col-span-7 p-8 rounded-2xl bg-surface border border-surface-border flex flex-col justify-between">
            <div>

              <h3 class="font-display font-bold text-xl text-white mb-3">
                Manufatura Avançada, Usinagem e Bancadas de Ensaio
              </h3>
              <p class="text-sm text-titanium-300 font-sans leading-relaxed mb-4">
                Nosso espaço técnico conta com bancadas completas de eletrônica de potência, fontes de bancada de alta corrente, osciloscópios, estações de solda SMD e montagem de baterias LiPo/LiFePO4 de alta taxa de descarga (C-rate). 
              </p>
              <p class="text-sm text-titanium-300 font-sans leading-relaxed mb-6">
                Na área mecânica, atuamos em sinergia com os galpões de manufatura do campus para torneamento, fresamento CNC, soldagem e usinagem em ampla variedade de materiais. Robôs como o Astérion e o Cáragor passam por testes e ajustes antes de cada torneio oficial.
              </p>
            </div>

          </div>

          <!-- O QUE É O NEAC (5 COLS) -->
          <div class="lg:col-span-5 p-8 rounded-2xl bg-surface border border-surface-border flex flex-col justify-between">
            <div>

              <h3 class="font-display font-bold text-xl text-white mb-3">
                O que é o NEAC?
              </h3>
              <p class="text-sm text-titanium-300 font-sans leading-relaxed mb-4">
                O <strong class="text-white">Núcleo de Engenharia Aplicada a Competições (NEAC)</strong> é a entidade institucional do CEFET-MG / UFCI-MG criada para gerenciar, apoiar e integrar as equipes de competição estudantis da universidade.
              </p>
              <p class="text-sm text-titanium-300 font-sans leading-relaxed">
                O núcleo atua como uma incubadora de talentos multidisciplinares, oferecendo ambiente com padrão industrial para os estudantes aplicarem na prática os conceitos teóricos das salas de aula, gerando patentes, artigos científicos e profissionais de altíssimo calibre para o mercado.
              </p>
            </div>
            <div class="mt-6 p-4 rounded-xl bg-surface border border-surface-border text-xs font-mono text-titanium-300 flex items-center gap-3">
              <span class="text-primary font-bold text-base shrink-0">✦</span>
              <span>Ecossistema colaborativo com intercâmbio de conhecimento entre Mecânica, Elétrica, Materiais e Computação.</span>
            </div>
          </div>

        </div>

        <!-- OUTRAS EQUIPES DE COMPETIÇÃO DO NEAC -->
        <div class="p-8 sm:p-10 rounded-2xl bg-surface/90 border border-surface-border">
          <div class="flex flex-col sm:flex-row sm:items-center justify-between gap-3 mb-6">
            <div>
              <h3 class="font-display font-bold text-xl text-white tracking-tight">
                Equipes Irmãs do NEAC
              </h3>
              <p class="text-xs text-titanium-400 font-sans mt-1">
                Ao lado do Trincabotz, outras equipes representam a excelência da engenharia da UFCI-MG em torneios mundiais:
              </p>
            </div>
            <span class="text-xs font-mono text-titanium-400 shrink-0">SAE · Shell Eco-marathon · RoboCore</span>
          </div>

          <div class="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-6">
            
            <!-- CEFAST BAJA -->
            <a href="https://www.instagram.com/cefastbaja/" target="_blank" rel="noopener noreferrer" class="group p-5 rounded-xl border border-surface-border/80 hover:border-primary/50 bg-surface-raised/30 hover:bg-surface-raised/70 transition-all duration-300 flex flex-col justify-between hover:-translate-y-0.5 active:scale-[0.98]">
              <div>
                <div class="flex items-center justify-between mb-1">
                  <span class="text-[10px] font-mono uppercase tracking-wider text-primary font-semibold block">Baja SAE</span>
                  <span class="text-xs text-titanium-400 group-hover:text-primary transition-colors">↗</span>
                </div>
                <h4 class="font-display font-bold text-base text-white group-hover:text-primary transition-colors mb-2">CEFAST Baja</h4>
                <p class="text-xs text-titanium-300 font-sans leading-relaxed">
                  Projeto e construção de veículos monomotores off-road todo-terreno para as etapas nacional e mundial da SAE, com múltiplos títulos e destaque internacional.
                </p>
              </div>
            </a>

            <!-- FÓRMULA CEFAST -->
            <a href="https://www.formulacefast.com.br" target="_blank" rel="noopener noreferrer" class="group p-5 rounded-xl border border-surface-border/80 hover:border-sky-400/50 bg-surface-raised/30 hover:bg-surface-raised/70 transition-all duration-300 flex flex-col justify-between hover:-translate-y-0.5 active:scale-[0.98]">
              <div>
                <div class="flex items-center justify-between mb-1">
                  <span class="text-[10px] font-mono uppercase tracking-wider text-sky-400 font-semibold block">Fórmula SAE</span>
                  <span class="text-xs text-titanium-400 group-hover:text-sky-400 transition-colors">↗</span>
                </div>
                <h4 class="font-display font-bold text-base text-white group-hover:text-sky-400 transition-colors mb-2">Fórmula CEFAST</h4>
                <p class="text-xs text-titanium-300 font-sans leading-relaxed">
                  Desenvolvimento de monopostos de corrida de alta velocidade estilo Fórmula, com aerodinâmica em fibra de carbono, telemetria e calibração de motores de alto giro.
                </p>
              </div>
            </a>

            <!-- CEFAST AERODESIGN -->
            <a href="https://cefastaerodesign.com.br/" target="_blank" rel="noopener noreferrer" class="group p-5 rounded-xl border border-surface-border/80 hover:border-emerald-400/50 bg-surface-raised/30 hover:bg-surface-raised/70 transition-all duration-300 flex flex-col justify-between hover:-translate-y-0.5 active:scale-[0.98]">
              <div>
                <div class="flex items-center justify-between mb-1">
                  <span class="text-[10px] font-mono uppercase tracking-wider text-emerald-400 font-semibold block">SAE AeroDesign</span>
                  <span class="text-xs text-titanium-400 group-hover:text-emerald-400 transition-colors">↗</span>
                </div>
                <h4 class="font-display font-bold text-base text-white group-hover:text-emerald-400 transition-colors mb-2">CEFAST AeroDesign</h4>
                <p class="text-xs text-titanium-300 font-sans leading-relaxed">
                  Equipe pioneira fundada em 1999 que projeta e pilota aeronaves radiocontroladas de carga cargueira, com títulos nacionais e participações no mundial nos EUA.
                </p>
              </div>
            </a>

            <!-- ECOFET & AEROSPACE -->
            <a href="https://www.ecofet.com.br/" target="_blank" rel="noopener noreferrer" class="group p-5 rounded-xl border border-surface-border/80 hover:border-amber-400/50 bg-surface-raised/30 hover:bg-surface-raised/70 transition-all duration-300 flex flex-col justify-between hover:-translate-y-0.5 active:scale-[0.98]">
              <div>
                <div class="flex items-center justify-between mb-1">
                  <span class="text-[10px] font-mono uppercase tracking-wider text-amber-400 font-semibold block">Eficiência &amp; Espaço</span>
                  <span class="text-xs text-titanium-400 group-hover:text-amber-400 transition-colors">↗</span>
                </div>
                <h4 class="font-display font-bold text-base text-white group-hover:text-amber-400 transition-colors mb-2">ECOFET &amp; Drones</h4>
                <p class="text-xs text-titanium-300 font-sans leading-relaxed">
                  Veículos de altíssima eficiência energética para a Shell Eco-marathon e iniciativas de engenharia aeroespacial, satélites CubeSat e veículos aéreos não-tripulados.
                </p>
              </div>
            </a>

          </div>
        </div>

      </div>

            <!-- ESTATÍSTICAS OFICIAIS & EXPEDIÇÕES INTERNACIONAIS -->
      <div class="mt-20 pt-12 border-t border-surface-border grid grid-cols-1 lg:grid-cols-12 gap-8" style="margin-top: 5rem; padding-top: 3.5rem;">
        <!-- Estatísticas RoboCore & TechnoXian -->
        <div class="lg:col-span-5 p-8 sm:p-10 rounded-2xl bg-surface/90 border border-surface-border flex flex-col justify-between">
          <div>
            <h2 class="font-display font-bold text-2xl text-white tracking-tight" style="margin-bottom: 1.25rem;">
              Estatísticas &amp; Legado desde 2004
            </h2>
            <p class="text-sm text-titanium-300 leading-relaxed mb-8">
              Fundada em <strong class="text-white">2004</strong> como <em>ROBOCEFET</em> e consolidada em <strong class="text-white">2007</strong> como <strong class="text-white">Trincabotz UFCI-MG (antigo CEFET-MG)</strong> dentro do <strong class="text-white">NEAC</strong> (Núcleo de Engenharia Aplicada a Competições), a equipe reúne estudantes de cursos técnicos e engenharias no desenvolvimento de robôs de combate, autônomos e placas de potência.
            </p>
            <div class="grid grid-cols-2 gap-6 pt-2">
              <div>
                <div class="font-display font-bold text-2xl text-white">+100</div>
                <div class="text-[11px] font-mono text-titanium-400 mt-1">Pódios Nacionais &amp; Internacionais</div>
              </div>
              <div>
                <div class="font-display font-bold text-2xl text-white">26</div>
                <div class="text-[11px] font-mono text-titanium-400 mt-1">Robôs &amp; Projetos Ativos</div>
              </div>
              <div>
                <div class="font-display font-bold text-2xl text-white">20+ Anos</div>
                <div class="text-[11px] font-mono text-titanium-400 mt-1">História no UFCI-MG</div>
              </div>
              <div>
                <div class="font-display font-bold text-2xl text-white">3 Continentes</div>
                <div class="text-[11px] font-mono text-titanium-400 mt-1">Américas &amp; Ásia em Arena</div>
              </div>
            </div>
          </div>
          <p class="mt-8 text-[11px] font-mono text-titanium-400">Fontes oficiais: UFCI-MG, RoboCore e TechnoXian.</p>
        </div>

        <!-- Viagens & Pódios Internacionais -->
        <div class="lg:col-span-7 p-8 sm:p-10 rounded-2xl bg-surface/90 border border-surface-border flex flex-col justify-between">
          <div>
            <h2 class="font-display font-bold text-2xl text-white tracking-tight" style="margin-bottom: 1.75rem;">
              Viagens &amp; Pódios Internacionais
            </h2>
            <div class="text-sm text-titanium-300" style="display: flex; flex-direction: column; gap: 1.75rem;">
              <div>
                <div class="font-display font-bold text-white" style="margin-bottom: 0.5rem;">RoboGames: Califórnia, EUA</div>
                <p class="leading-relaxed">Conquista histórica do <strong class="text-white">3º lugar internacional (Bronze)</strong> na categoria Sumô LEGO em 2017, levando o nome da UFCI-MG (antigo CEFET-MG) ao pódio das "Olimpíadas da Robótica".</p>
              </div>
              <div>
                <div class="font-display font-bold text-white" style="margin-bottom: 0.5rem;">TechnoXian, Nova Délhi, Índia</div>
                <p class="leading-relaxed">Participação nas finais mundiais do maior campeonato de robótica da Ásia (apoiado pela AICRA e Governo da Índia), competindo em combate de robôs e modalidades de alta complexidade.</p>
              </div>
              <div>
                <div class="font-display font-bold text-white" style="margin-bottom: 0.5rem;">Techfest IIT Bombay &amp; Campus Party</div>
                <p class="leading-relaxed">Expedições internacionais e grandes arenas de tecnologia divulgando a engenharia brasileira e o trabalho do NEAC/UFCI-MG (antigo CEFET-MG).</p>
              </div>
            </div>
          </div>
          <p class="mt-8 text-[11px] font-mono text-titanium-400">Representando o Brasil e o UFCI-MG em competições internacionais.</p>
        </div>
      </div>



    </div>

  </section>

  <!-- 03. PROJETOS (02 · CATÁLOGO DE ENGENHARIA - 26 PROJETOS) -->
  <section id="projetos" class="spa-view relative py-28 px-4 sm:px-6 lg:px-8 z-10 overflow-hidden">

    <div class="max-w-7xl mx-auto">
      
      <!-- SECTION HEADER + PARALLEL VIEW TABS (CATÁLOGO / VISUALIZADOR 3D CAD) -->
      <div class="mb-8 flex flex-col lg:flex-row lg:items-end justify-between gap-6 pb-6 border-b border-surface-border">
        <div>
          <span class="text-xs font-mono font-bold tracking-[0.25em] text-primary uppercase block mb-2" data-i18n="proj_eyebrow">02 · PROJETOS TÉCNICOS</span>
          <h1 class="font-display font-black text-white uppercase tracking-tight" style="font-size: clamp(1.35rem, 2.55vw, 2.35rem); line-height: 1.15;">
            <span id="title-glitch-projetos" class="inline-block" style="white-space: nowrap;"><span class="hero-glitch-word word-white" data-text="COMBATE E AUTÔNOMOS">COMBATE E AUTÔNOMOS</span></span>
          </h1>
          <p class="text-sm text-titanium-400 font-sans mt-2 max-w-2xl" data-i18n="proj_desc">
            Alguns dos projetos desenvolvidos pela equipe ao longo de mais de 20 anos de aprendizado.
          </p>
        </div>

        <!-- PARALLEL VIEW SWITCHER: CATÁLOGO DE PROJETOS vs VISUALIZADOR 3D -->
        <div id="proj-view-tablist" role="tablist" aria-label="Modo de visualização de projetos" class="items-center rounded-2xl bg-surface/90 border border-surface-border shrink-0 self-start lg:self-end" style="padding: 0.375rem; gap: 0.375rem;">
          <button
            type="button"
            role="tab"
            id="proj-view-tab-catalog"
            aria-selected="true"
            onclick="switchProjectsMainTab('catalog')"
            class="touch-target inline-flex items-center justify-center gap-2 rounded-xl font-mono text-xs uppercase tracking-wider transition-all cursor-pointer bg-primary text-white font-semibold"
            style="padding: 0.65rem 1.15rem;"
          >
            <span class="proj-tab-short">Catálogo ({count_all})</span>
            <span class="proj-tab-full" data-i18n="proj_tab_catalog">Catálogo de Projetos ({count_all})</span>
          </button>
          <button
            type="button"
            role="tab"
            id="proj-view-tab-3d"
            aria-selected="false"
            onclick="switchProjectsMainTab('3d')"
            class="touch-target inline-flex items-center justify-center rounded-xl font-mono text-xs uppercase tracking-wider transition-all cursor-pointer text-titanium-300 hover:text-white"
            style="padding: 0.65rem 1.15rem; gap: 0.5rem;"
          >
            {SVG_CUBE_3D}
            <span class="proj-tab-short">Lab 3D</span>
            <span class="proj-tab-full" data-i18n="proj_tab_3d">Visualizador 3D</span>
          </button>
        </div>
      </div>

      <!-- ABA 1: CATÁLOGO DE PROJETOS -->
      <div id="projects-catalog-view">
      <!-- REFORMULATED UI/UX NAVIGATION BAR: SEGMENTED PILLS + SEARCH -->
      <div class="mb-10 rounded-2xl bg-surface/90 border border-surface-border flex flex-col lg:flex-row items-stretch lg:items-center justify-between gap-4" style="padding: 0.875rem 1.25rem;">
        <!-- CATEGORY FILTER PILLS -->
        <div class="flex flex-wrap items-center gap-1.5">
          <button id="filter-btn-all" onclick="filterProjects('all')" class="filter-pill active touch-target px-4 py-2 rounded-xl text-xs font-mono uppercase tracking-wider whitespace-nowrap bg-primary text-white font-semibold" data-i18n="filter_all">
            Todos ({count_all})
          </button>
          <button id="filter-btn-combate" onclick="filterProjects('combate')" class="filter-pill touch-target px-4 py-2 rounded-xl text-xs font-mono uppercase tracking-wider whitespace-nowrap text-titanium-300 border border-transparent hover:text-white" data-i18n="filter_combat">
            Combate ({count_combate})
          </button>
          <button id="filter-btn-autonomos" onclick="filterProjects('autonomos')" class="filter-pill touch-target px-4 py-2 rounded-xl text-xs font-mono uppercase tracking-wider whitespace-nowrap text-titanium-300 border border-transparent hover:text-white" data-i18n="filter_autonomous">
            Autônomos ({count_autonomos})
          </button>
          <button id="filter-btn-sumo" onclick="filterProjects('sumo')" class="filter-pill touch-target px-4 py-2 rounded-xl text-xs font-mono uppercase tracking-wider whitespace-nowrap text-titanium-300 border border-transparent hover:text-white" data-i18n="filter_sumo">
            Sumô ({count_sumo})
          </button>
          <button id="filter-btn-hockeys" onclick="filterProjects('hockeys')" class="filter-pill touch-target px-4 py-2 rounded-xl text-xs font-mono uppercase tracking-wider whitespace-nowrap text-titanium-300 border border-transparent hover:text-white" data-i18n="filter_hockeys">
            Hockeys ({count_hockeys})
          </button>
          <button id="filter-btn-hardware" onclick="filterProjects('hardware')" class="filter-pill touch-target px-4 py-2 rounded-xl text-xs font-mono uppercase tracking-wider whitespace-nowrap text-titanium-300 border border-transparent hover:text-white" data-i18n="filter_hardware">
            Hardware ({count_hardware})
          </button>
        </div>

        <!-- SEARCH INPUT (BIOPULSE PILL) -->
        <div id="project-search-bar" class="flex items-center bg-surface-raised/80 border border-surface-border focus-within:border-primary transition-colors w-full lg:flex-1" style="gap: 0.875rem; padding: 0.75rem 1.25rem; min-height: 48px; border-radius: 9999px; max-width: 480px;">
          <label for="project-search-input" class="sr-only" data-i18n="lbl_search_projects">Buscar robô, categoria ou modalidade</label>
          <span class="text-titanium-300 pointer-events-none flex items-center shrink-0" aria-hidden="true">{SVG_SEARCH}</span>
          <input
            id="project-search-input"
            type="text"
            placeholder="Buscar robô, categoria, modalidade... (/)"
            data-i18n-ph="search_ph"
            oninput="handleProjectSearch(this.value)"
            class="w-full text-sm font-sans text-white"
            style="background: transparent !important; border: none !important; outline: none !important; box-shadow: none !important; padding: 0 !important;"
          >
          <button id="project-search-clear" type="button" aria-label="Limpar busca de projetos" onclick="clearProjectSearch()" class="text-titanium-300 hover:text-white hidden shrink-0 p-1" style="min-height: auto; min-width: auto;">
            {SVG_CLOSE}
          </button>
        </div>
      </div>

      <!-- DESTAQUE PRINCIPAL: CELERITAS (SEGUIDOR DE LINHA PRO) -->
      <div id="featured-celeritas-blueprint" style="display: none;" class="mb-12 bg-surface border border-surface-border rounded-2xl p-6 sm:p-10 relative overflow-hidden">
        <div class="flex flex-col lg:flex-row lg:items-center justify-between gap-6 mb-8 pb-6 border-b border-surface-border">
          <div>
            <div class="flex items-center gap-2 text-titanium-400 text-xs font-mono uppercase tracking-wider mb-3">
              <span data-i18n="feat_badge">Projeto em Destaque</span>
              <span>·</span>
              <span data-i18n="feat_sub">Odometria, Fusão Sensorial &amp; Mapeamento</span>
            </div>
            <h2 class="font-display font-black text-4xl sm:text-5xl text-white uppercase tracking-tight">Celeritas</h2>
            <p class="text-sm font-mono text-titanium-400 mt-1" data-i18n="feat_desc">Seguidor de Linha Pro · Microcontrolador STM32G473VET6 (ARM Cortex-M4, 170 MHz)</p>
          </div>
          <div class="flex flex-wrap items-center gap-3 font-mono text-xs">
            <button onclick="openRobotModal('celeritas')" class="touch-target agency-btn rounded bg-surface-raised hover:bg-surface border border-surface-border text-white font-mono text-xs uppercase tracking-wider transition-all" style="padding: 0.75rem 1.5rem;">
              <span data-i18n="feat_btn_details">Detalhes Técnicos</span>
              <span class="ml-1.5">{SVG_ARROW_RIGHT}</span>
            </button>
          </div>
        </div>

        <div class="grid grid-cols-1 lg:grid-cols-12 gap-8 items-center">
          <div class="lg:col-span-5 relative h-72 sm:h-80 rounded-xl overflow-hidden border border-surface-border bg-surface-raised agency-img-frame">
            <img src="assets/robos/celeritas.jpg" alt="Celeritas Seguidor de Linha" class="w-full h-full object-cover">
          </div>
          <div class="lg:col-span-7 grid grid-cols-1 sm:grid-cols-2 text-xs font-mono" style="column-gap: 2rem; row-gap: 1.5rem;">
            <div class="pb-2">
              <span class="text-white font-medium block mb-1.5" data-i18n="feat_bento_1_title">01 · Sensores de Pista</span>
              <p class="text-titanium-400 text-xs font-sans leading-relaxed" data-i18n="feat_bento_1_desc">15 sensores de reflectância frontais para leitura da pista e sensores laterais esquerdo e direito para marcações de curva, início e fim.</p>
            </div>
            <div class="pb-2">
              <span class="text-white font-medium block mb-1.5" data-i18n="feat_bento_2_title">02 · Odometria &amp; Fusão Sensorial</span>
              <p class="text-titanium-400 text-xs font-sans leading-relaxed" data-i18n="feat_bento_2_desc">Encoders magnéticos MA702 acoplados ao eixo dos motores combinados à IMU LSM6DSRX para cálculo contínuo de posição, orientação e velocidade.</p>
            </div>
            <div class="pb-2">
              <span class="text-white font-medium block mb-1.5" data-i18n="feat_bento_3_title">03 · Mapeamento &amp; Modo Corrida</span>
              <p class="text-titanium-400 text-xs font-sans leading-relaxed" data-i18n="feat_bento_3_desc">Grava os pontos de trajetória na memória Flash interna durante o mapeamento para calcular velocidades por seção e correr sem leitura direta da linha.</p>
            </div>
            <div class="pb-2">
              <span class="text-white font-medium block mb-1.5" data-i18n="feat_bento_4_title">04 · Telemetria &amp; Evolução</span>
              <p class="text-titanium-400 text-xs font-sans leading-relaxed" data-i18n="feat_bento_4_desc">Comunicação e captura de dados via módulo Bluetooth integrado por UART, com arquitetura preparada para futura integração de sistema de sucção.</p>
            </div>
          </div>
        </div>
      </div>

      <!-- GRADE DOS {count_all} PROJETOS -->
      <div id="projects-grid" class="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-6">
{projects_grid_str}
      </div>

      <!-- PAGINAÇÃO MOBILE (REDUZ FADIGA DE SCROLL EM TELAS PEQUENAS) -->
      <div id="mobile-projects-expand-wrap" class="md:hidden mt-8 text-center hidden">
        <button id="mobile-show-all-projects-btn" type="button" onclick="window.toggleMobileAllProjects()" class="touch-target w-full sm:w-auto px-6 py-3.5 rounded-xl bg-surface-raised border border-surface-border hover:border-primary text-xs font-mono uppercase tracking-wider text-white font-semibold transition-all">
          Ver todos os {count_all} projetos (+{mobile_remaining_count})
        </button>
      </div>

      <!-- EMPTY STATE (BEYOND HAPPY PATH) -->
      <div id="projects-empty-state" class="hidden p-12 text-center rounded-xl bg-surface border border-surface-border my-6">
        <p class="font-mono text-sm text-titanium-400 uppercase tracking-wider mb-2" data-i18n="empty_projects_text">Nenhum projeto registrado nesta categoria</p>
        <button onclick="filterProjects('all')" class="mt-4 px-4 py-2 rounded bg-surface-raised border border-surface-border text-xs font-mono text-titanium-200 hover:text-white transition-colors" data-i18n="empty_projects_btn">Exibir catálogo completo ({count_all})</button>
      </div>
      </div>

      <!-- ABA 2 (PARALELA): VISUALIZADOR 3D INTERATIVO -->
      <style>
        #trinca-3d-split {{
          display: grid;
          grid-template-columns: minmax(0, 1.65fr) minmax(300px, 0.85fr);
          min-height: 580px;
        }}
        /* Uniform theme-safe styling for 3D viewer action buttons across Dark, Midnight & Light */
        #projects-3d-view aside .trinca-3d-action-btn {{
          background-color: var(--color-surface-raised, #1A2038) !important;
          border: 1px solid var(--color-border, rgba(255,255,255,0.12)) !important;
          color: var(--color-text, #F0F2F5) !important;
        }}
        #projects-3d-view aside .trinca-3d-action-btn span {{
          background-color: transparent !important;
        }}
        #projects-3d-view aside .trinca-3d-action-btn:not(:disabled):hover {{
          background-color: rgba(236, 49, 54, 0.14) !important;
          border-color: var(--color-primary, #EC3136) !important;
          color: var(--color-text, #F0F2F5) !important;
        }}
        #projects-3d-view aside .trinca-3d-action-btn:not(:disabled):hover span:first-child {{
          color: var(--color-text, #F0F2F5) !important;
        }}
        html body.theme-light #projects-3d-view aside button.trinca-3d-action-btn {{
          background-color: #FFFFFF !important;
          border-color: rgba(15, 23, 42, 0.16) !important;
          color: #0E1221 !important;
        }}
        html body.theme-light #projects-3d-view aside button.trinca-3d-action-btn span {{
          color: #0E1221 !important;
        }}
        html body.theme-light #projects-3d-view aside button.trinca-3d-action-btn:not(:disabled):hover {{
          background-color: #0E1221 !important;
          border-color: #0E1221 !important;
          color: #FFFFFF !important;
        }}
        html body.theme-light #projects-3d-view aside button.trinca-3d-action-btn:not(:disabled):hover span {{
          color: #FFFFFF !important;
        }}
        @media (max-width: 960px) {{
          #trinca-3d-split {{
            grid-template-columns: 1fr;
          }}
          #trinca-model-stage {{
            min-height: 440px !important;
            border-right: none !important;
            border-bottom: 1px solid var(--color-border);
          }}
        }}
      </style>
      <div id="projects-3d-view" class="hidden">
        <!-- PALCO 3D + PAINEL LATERAL COM SELETOR INTEGRADO (CLEAN, SEM BARRA HORIZONTAL DE PILLS) -->
        <div id="trinca-3d-split" class="rounded-2xl bg-surface border border-surface-border overflow-hidden">
          <!-- PALCO WEBGL -->
          <div id="trinca-model-stage" class="relative overflow-hidden" style="min-height: 560px; border-right: 1px solid var(--color-border); background-color: #111526; background-image: linear-gradient(rgba(255,255,255,0.035) 1px, transparent 1px), linear-gradient(90deg, rgba(255,255,255,0.035) 1px, transparent 1px), radial-gradient(ellipse at center, #222946 0%, #0d101f 72%); background-size: 44px 44px, 44px 44px, 100% 100%;">
            <!-- HUD SUPERIOR -->
            <div class="z-10 flex items-center justify-between gap-4 text-[10px] font-mono font-bold uppercase tracking-[0.16em] text-titanium-400 pointer-events-none" style="position: absolute; top: 22px; left: 26px; right: 26px;">
              <span data-i18n="viewer_hud_top_left">TRINCABOTZ / VISUALIZAÇÃO 3D</span>
              <span id="trinca-stage-robot-tag" class="text-white">ASTÉRION · LIGHTWEIGHT (27,2 KG)</span>
            </div>

            <!-- CANVAS THREE.JS -->
            <div id="trinca-model-canvas" style="position: absolute; inset: 0;"></div>

            <!-- PLACEHOLDER / LOADING OVERLAY / TAP-TO-LOAD MOBILE 4G -->
            <div id="trinca-model-placeholder" class="flex flex-col items-center justify-center text-center z-10" style="position: absolute; inset: 48px 28px;">
              <div class="relative grid place-items-center w-24 h-24 rounded-full border border-white/25 text-white mb-6 pointer-events-none">
                <span class="font-display font-black text-xl tracking-widest">3D</span>
                <span class="absolute w-2 h-2 rounded-full bg-primary" style="top: 6px; right: 18px;"></span>
              </div>
              <p id="trinca-placeholder-title" class="font-display font-black text-xl sm:text-2xl text-white uppercase tracking-tight pointer-events-none" data-i18n="viewer_loading_title">CARREGANDO MODELO 3D…</p>
              <button id="trinca-3d-tap-load-btn" type="button" onclick="window.confirmMobile3DLoad()" class="hidden mt-5 touch-target px-6 py-3 rounded-xl bg-primary hover:bg-primary-hover text-white font-mono text-xs font-bold uppercase tracking-wider shadow-lg cursor-pointer transition-all">
                Carregar Modelo 3D Interativo
              </button>
            </div>

            <!-- HUD INFERIOR -->
            <div id="trinca-model-hints" class="z-10 flex flex-col sm:flex-row sm:items-center justify-between gap-2 text-[10px] font-mono font-bold uppercase tracking-[0.14em] text-titanium-400 pointer-events-none" style="position: absolute; bottom: 22px; left: 26px; right: 26px;">
              <span data-i18n="viewer_hint_drag">ARRASTE PARA GIRAR (360°)</span>
              <span data-i18n="viewer_hint_zoom">ROLE OU PINCE PARA APROXIMAR</span>
            </div>
          </div>

          <!-- PAINEL LATERAL CLEAN COM SELETOR DE ROBÔ INTEGRADO -->
          <aside class="flex flex-col justify-between" style="padding: 2.25rem 2rem;" aria-label="Detalhes do modelo 3D selecionado">
            <div>
              <!-- SELETOR DE ROBÔ (DROPDOWN INTEGRADO) -->
              <div class="pb-5 mb-6 border-b border-surface-border/60">
                <div class="flex items-center justify-between gap-2 mb-2">
                  <label for="trinca-3d-select" class="text-[10px] font-mono font-bold uppercase tracking-[0.2em] text-primary" data-i18n="viewer_select_label">SELECIONAR ROBÔ</label>
                  <span class="text-[10px] font-mono text-titanium-400">{viewer_3d_available_count} de {viewer_3d_total_count} disponíveis</span>
                </div>
                <select
                  id="trinca-3d-select"
                  onchange="if (typeof window.selectTrinca3DRobot === 'function') window.selectTrinca3DRobot(this.value)"
                  class="w-full rounded-xl bg-surface-raised border border-surface-border text-white font-mono text-xs uppercase tracking-wider cursor-pointer focus:border-primary transition-colors"
                  style="padding: 0.75rem 1rem; outline: none;"
                >
                  <optgroup label="Disponíveis em 3D">
{viewer_3d_options_enabled}
                  </optgroup>
                  <optgroup label="Em breve">
{viewer_3d_options_disabled}
                  </optgroup>
                </select>
              </div>

              <h2 id="trinca-meta-name" class="font-display font-black text-3xl sm:text-4xl text-white uppercase tracking-tight mb-1">Astérion</h2>
              <p id="trinca-meta-cat" class="text-xs font-mono text-titanium-400 mb-5">Lightweight · 27,2 kg (60 lb)</p>
              <p id="trinca-meta-desc" class="text-xs sm:text-sm font-sans text-titanium-300 leading-relaxed mb-6">
                Robô de combate invertível de duas rodas da categoria <strong class="text-white font-semibold">Lightweight (27,2 kg / 60 lb)</strong>, em atividade desde 2016 e equipado com <strong class="text-white font-semibold">disco vertical (vertical spinner)</strong>. Ocupa o <strong class="text-white font-semibold">#2 lugar no ranking histórico</strong> da RoboCore na categoria, com <strong class="text-white font-semibold">7 pódios oficiais</strong>: incluindo <strong class="text-white font-semibold">1º lugar na RCX CPBR14 (2022)</strong>, 2º na RCX CPBR17 (2025), 3º na RCX 2026 Mauá: e participações na <strong class="text-white font-semibold">RoboGames 2017 e 2018</strong> (2V-2D em ambas).
              </p>

              <p id="trinca-model-status" role="status" aria-live="polite" class="sr-only">
                CARREGANDO MODELO 3D…
              </p>

              <!-- CONTROLES DE CÂMERA 3D -->
              <div class="flex flex-col" style="gap: 0.625rem;">
                <button
                  type="button"
                  id="trinca-model-rotate"
                  disabled
                  class="trinca-3d-action-btn touch-target w-full inline-flex items-center justify-between rounded-xl font-mono text-xs uppercase tracking-wider transition-all disabled:opacity-40 disabled:cursor-not-allowed cursor-pointer"
                  style="padding: 0.75rem 1.125rem; gap: 0.75rem;"
                >
                  <span id="trinca-rotate-label" data-i18n="viewer_btn_pause">PAUSAR ROTAÇÃO</span>
                  <span class="text-primary font-bold" aria-hidden="true">Ⅱ</span>
                </button>
                <button
                  type="button"
                  id="trinca-model-reset"
                  disabled
                  class="trinca-3d-action-btn touch-target w-full inline-flex items-center justify-between rounded-xl font-mono text-xs uppercase tracking-wider transition-all disabled:opacity-40 disabled:cursor-not-allowed cursor-pointer"
                  style="padding: 0.75rem 1.125rem; gap: 0.75rem;"
                >
                  <span data-i18n="viewer_btn_reset">REINICIAR VISÃO</span>
                  <span class="text-primary font-bold" aria-hidden="true">↺</span>
                </button>
                <button
                  type="button"
                  id="trinca-model-ficha-btn"
                  onclick="openRobotModal(window.currentTrinca3DRobotId || 'asterion')"
                  class="trinca-3d-action-btn touch-target w-full inline-flex items-center justify-between rounded-xl font-mono text-xs uppercase tracking-wider transition-all cursor-pointer"
                  style="padding: 0.75rem 1.125rem; gap: 0.75rem;"
                >
                  <span data-i18n="viewer_btn_datasheet">FICHA TÉCNICA COMPLETA</span>
                  <span aria-hidden="true">↗</span>
                </button>
              </div>
            </div>
          </aside>
        </div>
      </div>

    </div>

  </section>

  <!-- 04. AÇÕES SOCIAIS, COMPETIÇÕES & EVENTOS (CATÁLOGO 2022-2026 INTEGRADO AO DECAP CMS) -->
  <section id="acoes" class="spa-view relative py-28 px-4 sm:px-6 lg:px-8 z-10 overflow-hidden">

    <div class="max-w-7xl mx-auto">

      <div class="mb-10 border-b border-surface-border pb-8 flex flex-col lg:flex-row lg:items-end justify-between gap-6">
        <div class="max-w-3xl">
          <span class="text-xs font-mono font-bold tracking-[0.25em] text-primary uppercase block mb-2" data-i18n="actions_eyebrow">03 · EXTENSÃO &amp; EVENTOS</span>
          <h1 class="font-display font-black text-3xl sm:text-5xl text-white uppercase tracking-tight mb-4">
            <span id="title-glitch-acoes"><span class="hero-glitch-word word-white" data-text="EVENTOS">EVENTOS</span></span>
          </h1>
          <p class="text-sm text-titanium-400 font-sans leading-relaxed" data-i18n="actions_desc">
            Competições oficiais, ações sociais em escolas e instituições, visitas técnicas, mostras, palestras e eventos do Trincabotz entre 2022 e 2026.
          </p>
        </div>
        <a href="https://www.instagram.com/trincabotz/" target="_blank" rel="noopener noreferrer" class="shrink-0 self-start lg:self-end inline-flex items-center gap-2 px-5 py-2.5 rounded-xl bg-primary text-white text-xs font-mono uppercase tracking-wider font-semibold hover:bg-primary-hover transition-colors">
          {SVG_INSTAGRAM}
          <span>Seguir @trincabotz ↗</span>
        </a>
      </div>

      <!-- NAVIGATION BAR: SEGMENTED PILLS + SEARCH (MESMA LINGUAGEM DE #PROJETOS) -->
      <div class="mb-10 rounded-2xl bg-surface/90 border border-surface-border flex flex-col lg:flex-row items-stretch lg:items-center justify-between gap-4" style="padding: 0.875rem 1.25rem;">
        <div class="flex flex-wrap items-center gap-1.5">
          <button id="ev-filter-btn-all" onclick="filterEvents('all')" class="filter-pill active touch-target px-4 py-2 rounded-xl text-xs font-mono uppercase tracking-wider whitespace-nowrap bg-primary text-white font-semibold" data-i18n="ev_filter_all">
            Todos ({ev_count_all})
          </button>
          <button id="ev-filter-btn-competicoes" onclick="filterEvents('competicoes')" class="filter-pill touch-target px-4 py-2 rounded-xl text-xs font-mono uppercase tracking-wider whitespace-nowrap text-titanium-300 border border-transparent hover:text-white" data-i18n="ev_filter_competicoes">
            Competições ({ev_count_competicoes})
          </button>
          <button id="ev-filter-btn-acoes-sociais" onclick="filterEvents('acoes-sociais')" class="filter-pill touch-target px-4 py-2 rounded-xl text-xs font-mono uppercase tracking-wider whitespace-nowrap text-titanium-300 border border-transparent hover:text-white" data-i18n="ev_filter_acoes">
            Ações Sociais ({ev_count_acoes})
          </button>
          <button id="ev-filter-btn-eventos" onclick="filterEvents('eventos')" class="filter-pill touch-target px-4 py-2 rounded-xl text-xs font-mono uppercase tracking-wider whitespace-nowrap text-titanium-300 border border-transparent hover:text-white" data-i18n="ev_filter_eventos">
            Eventos ({ev_count_eventos})
          </button>
        </div>

        <div id="event-search-bar" class="flex items-center bg-surface-raised/80 border border-surface-border focus-within:border-primary transition-colors w-full lg:flex-1" style="gap: 0.875rem; padding: 0.75rem 1.25rem; min-height: 48px; border-radius: 9999px; max-width: 480px;">
          <label for="event-search-input" class="sr-only" data-i18n="ev_search_ph">Buscar evento, competição, escola ou ano</label>
          <span class="text-titanium-300 pointer-events-none flex items-center shrink-0" aria-hidden="true">{SVG_SEARCH}</span>
          <input
            id="event-search-input"
            type="text"
            placeholder="Buscar competição, ação social, ano ou local..."
            data-i18n-ph="ev_search_ph"
            oninput="handleEventSearch(this.value)"
            class="w-full text-sm font-sans text-white"
            style="background: transparent !important; border: none !important; outline: none !important; box-shadow: none !important; padding: 0 !important;"
          >
          <button id="event-search-clear" type="button" aria-label="Limpar busca de eventos" onclick="clearEventSearch()" class="text-titanium-300 hover:text-white hidden shrink-0 p-1" style="min-height: auto; min-width: auto;">
            {SVG_CLOSE}
          </button>
        </div>
      </div>

      <!-- GRADE DOS {ev_count_all} EVENTOS, COMPETIÇÕES E AÇÕES SOCIAIS (2022-2026) -->
      <div id="events-grid" class="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-6">
{events_grid_str}
      </div>

      <!-- PAGINAÇÃO MOBILE -->
      <div id="mobile-events-expand-wrap" class="md:hidden mt-8 text-center hidden">
        <button id="mobile-show-all-events-btn" type="button" onclick="window.toggleMobileAllEvents()" class="touch-target w-full sm:w-auto px-6 py-3.5 rounded-xl bg-surface-raised border border-surface-border hover:border-primary text-xs font-mono uppercase tracking-wider text-white font-semibold transition-all">
          Ver todos os {ev_count_all} registros (+{ev_mobile_remaining_count})
        </button>
      </div>

      <!-- EMPTY STATE -->
      <div id="events-empty-state" class="hidden p-12 text-center rounded-xl bg-surface border border-surface-border my-6">
        <p class="font-mono text-sm text-titanium-400 uppercase tracking-wider mb-2" data-i18n="ev_empty_text">Nenhum evento encontrado para este filtro</p>
        <button onclick="clearEventSearch(); filterEvents('all');" class="mt-4 px-4 py-2 rounded bg-surface-raised border border-surface-border text-xs font-mono text-titanium-200 hover:text-white transition-colors" data-i18n="ev_empty_btn">Exibir todos os registros ({ev_count_all})</button>
      </div>

    </div>

  </section>

  <!-- 05. PARCERIAS (04 · PLANO OFICIAL 2025) -->
  <section id="parcerias" class="spa-view relative py-28 px-4 sm:px-6 lg:px-8 z-10">
    <div class="max-w-7xl mx-auto">
      
      <div class="mb-12 border-b border-surface-border pb-8 max-w-3xl">
        <span class="text-xs font-mono font-bold tracking-[0.25em] text-primary uppercase block mb-2" data-i18n="part_eyebrow">04 · PARCERIAS INSTITUCIONAIS</span>
        <h1 class="font-display font-black text-3xl sm:text-5xl text-white uppercase tracking-tight mb-4">
          <span id="title-glitch-parcerias"><span class="hero-glitch-word word-white" data-text="APOIE O DESENVOLVIMENTO E O ACESSO À ROBÓTICA!">APOIE O DESENVOLVIMENTO E O ACESSO À ROBÓTICA!</span></span>
        </h1>
        <p class="text-sm text-titanium-400 font-sans leading-relaxed" data-i18n="part_desc">
          Não atuamos com orçamentos comerciais; construímos parcerias com empresas que buscam visibilidade técnica em competições e acesso direto aos estudantes de engenharia da UFCI-MG (antigo CEFET-MG).
        </p>
      </div>

      <!-- CONQUISTAS RECENTES & IMPACTO PARA APOIADORES (MODELO 4 CARDS) -->
      <div class="mb-16">
        <div class="impact-cards-grid">
          
          <!-- CARD 1: VISIBILIDADE NACIONAL E INTERNACIONAL -->
          <div class="impact-achievement-card">
            <div class="impact-card-badge" aria-hidden="true">
              {SVG_GLOBE_20}
            </div>
            <h3 class="impact-card-title" data-i18n="impact_c1_title">
              Visibilidade Nacional e Internacional
            </h3>
            <p class="impact-card-desc" data-i18n="impact_c1_desc">
              Sua marca será vista em competições nacionais e internacionais, alcançando milhares de pessoas do meio acadêmico, industrial e profissional.
            </p>
          </div>

          <!-- CARD 2: NETWORKING QUALIFICADO -->
          <div class="impact-achievement-card">
            <div class="impact-card-badge" aria-hidden="true">
              {SVG_USERS}
            </div>
            <h3 class="impact-card-title" data-i18n="impact_c2_title">
              Networking Qualificado
            </h3>
            <p class="impact-card-desc" data-i18n="impact_c2_desc">
              Acesso direto a estudantes talentosos de engenharia e futuros profissionais das áreas mecânica, elétrica, computação e materiais da UFCI-MG.
            </p>
          </div>

          <!-- CARD 3: RETORNO DE INVESTIMENTO -->
          <div class="impact-achievement-card">
            <div class="impact-card-badge" aria-hidden="true">
              {SVG_TRENDING_UP}
            </div>
            <h3 class="impact-card-title" data-i18n="impact_c3_title">
              Retorno de Investimento
            </h3>
            <p class="impact-card-desc" data-i18n="impact_c3_desc">
              Associação com inovação de alto nível, manufatura avançada e excelência acadêmica que agrega valor imediato à reputação da sua empresa.
            </p>
          </div>

          <!-- CARD 4: ASSOCIAÇÃO COM O SUCESSO -->
          <div class="impact-achievement-card">
            <div class="impact-card-badge" aria-hidden="true">
              {SVG_TROPHY}
            </div>
            <h3 class="impact-card-title" data-i18n="impact_c4_title">
              Associação com o Sucesso
            </h3>
            <p class="impact-card-desc" data-i18n="impact_c4_desc">
              Seja parte de uma equipe campeã nacional com mais de 53 pódios na RoboCore, dobradinha histórica na Campus Party e bronze mundial na RoboGames (EUA).
            </p>
          </div>

        </div>
      </div>

      <!-- 5 COTAS OFICIAIS COM HIERARQUIA -->
      <h2 class="sr-only">Cotas Oficiais de Parceria</h2>
      <div class="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 xl:grid-cols-5 gap-6 mb-16">
        
        <!-- COTA APOIO -->
        <div class="tier-card tier-apoio p-6 rounded-xl flex flex-col justify-between group hover:-translate-y-0.5">
          <div>
            <span class="text-[10px] font-mono uppercase tracking-wider text-titanium-400 block mb-2" data-i18n="cota_1_tag">01 · Apoio</span>
            <div class="font-display font-bold text-xl text-white uppercase mb-1" data-i18n="cota_1_val">Até R$ 1.500</div>
            <h3 class="font-mono text-xs text-titanium-300 uppercase mb-3" data-i18n="cota_1_name">Insumos & Permuta</h3>
            <p class="text-xs text-titanium-400 font-sans leading-relaxed mb-4" data-i18n="cota_1_desc">Fornecimento de ferramentas, componentes, insumos e serviços de corte essenciais para a equipe.</p>
            <div class="space-y-2 pt-4 text-xs text-titanium-300 font-sans">
              <div class="flex items-start gap-2">{SVG_CHECK} <span data-i18n="cota_1_b1">Certificado anual</span></div>
              <div class="flex items-start gap-2">{SVG_CHECK} <span data-i18n="cota_1_b2">Logo no site oficial</span></div>
              <div class="flex items-start gap-2">{SVG_CHECK} <span data-i18n="cota_1_b3">Divulgação nas redes</span></div>
            </div>
          </div>
          <div class="mt-6 pt-3">
            <a href="mailto:equipe@trincabotz.com.br" data-email-tier="apoio" onclick="this.href = buildSponsorMailto('apoio', currentAppLang)" class="touch-target w-full inline-flex items-center justify-center rounded-xl border border-surface-border hover:border-primary/50 text-xs font-mono uppercase tracking-wider font-semibold text-titanium-200 transition-all" style="padding: 0.75rem 1.5rem;" data-i18n="cota_select_btn">Apoiar</a>
          </div>
        </div>

        <!-- COTA BRONZE -->
        <div class="tier-card tier-bronze p-6 rounded-xl flex flex-col justify-between group hover:-translate-y-0.5">
          <div>
            <span class="text-[10px] font-mono uppercase tracking-wider text-[#CD7F32] block mb-2" data-i18n="cota_2_tag">02 · Bronze</span>
            <div class="font-display font-bold text-xl text-white uppercase mb-1" data-i18n="cota_2_val">R$ 1.5k a 4k</div>
            <h3 class="font-mono text-xs text-titanium-300 uppercase mb-3" data-i18n="cota_2_name">Exposição Regional</h3>
            <p class="text-xs text-titanium-400 font-sans leading-relaxed mb-4" data-i18n="cota_2_desc">Divulgação em banners de eventos, feiras tecnológicas e nos vídeos do YouTube (+9.200 views/ano).</p>
            <div class="space-y-2 pt-4 text-xs text-titanium-300 font-sans">
              <div class="flex items-start gap-2">{SVG_CHECK} <span data-i18n="cota_2_b1">Benefícios Apoio</span></div>
              <div class="flex items-start gap-2">{SVG_CHECK} <span data-i18n="cota_2_b2">Banner em eventos</span></div>
              <div class="flex items-start gap-2">{SVG_CHECK} <span data-i18n="cota_2_b3">Vídeos no YouTube</span></div>
            </div>
          </div>
          <div class="mt-6 pt-3">
            <a href="mailto:equipe@trincabotz.com.br" data-email-tier="bronze" onclick="this.href = buildSponsorMailto('bronze', currentAppLang)" class="touch-target w-full inline-flex items-center justify-center rounded-xl border border-surface-border hover:border-primary/50 text-xs font-mono uppercase tracking-wider font-semibold text-titanium-200 transition-all" style="padding: 0.75rem 1.5rem;" data-i18n="cota_select_btn">Apoiar</a>
          </div>
        </div>

        <!-- COTA PRATA -->
        <div class="tier-card tier-prata p-6 rounded-xl flex flex-col justify-between group hover:-translate-y-0.5">
          <div>
            <span class="text-[10px] font-mono uppercase tracking-wider text-slate-300 block mb-2" data-i18n="cota_3_tag">03 · Prata</span>
            <div class="font-display font-bold text-xl text-white uppercase mb-1" data-i18n="cota_3_val">R$ 4k a 8k</div>
            <h3 class="font-mono text-xs text-titanium-300 uppercase mb-3" data-i18n="cota_3_name">Camisa Oficial</h3>
            <p class="text-xs text-titanium-400 font-sans leading-relaxed mb-4" data-i18n="cota_3_desc">Logomarca estampada na camisa oficial anual e presença em torneios nacionais com relatório.</p>
            <div class="space-y-2 pt-4 text-xs text-titanium-300 font-sans">
              <div class="flex items-start gap-2">{SVG_CHECK} <span data-i18n="cota_3_b1">Benefícios Bronze</span></div>
              <div class="flex items-start gap-2">{SVG_CHECK} <span data-i18n="cota_3_b2">Camisa da equipe</span></div>
              <div class="flex items-start gap-2">{SVG_CHECK} <span data-i18n="cota_3_b3">Relatório anual</span></div>
            </div>
          </div>
          <div class="mt-6 pt-3">
            <a href="mailto:equipe@trincabotz.com.br" data-email-tier="prata" onclick="this.href = buildSponsorMailto('prata', currentAppLang)" class="touch-target w-full inline-flex items-center justify-center rounded-xl border border-surface-border hover:border-primary/50 text-xs font-mono uppercase tracking-wider font-semibold text-titanium-200 transition-all" style="padding: 0.75rem 1.5rem;" data-i18n="cota_select_btn">Apoiar</a>
          </div>
        </div>

        <!-- COTA OURO (DESTAQUE) -->
        <div class="tier-card tier-ouro p-6 rounded-xl flex flex-col justify-between group hover:-translate-y-0.5">
          <div>
            <span class="text-[10px] font-mono uppercase tracking-wider text-amber-400 font-bold block mb-2" data-i18n="cota_4_tag">04 · Ouro</span>
            <div class="font-display font-bold text-xl text-white uppercase mb-1" data-i18n="cota_4_val">R$ 8k a 16k</div>
            <h3 class="font-mono text-xs text-titanium-300 uppercase mb-3" data-i18n="cota_4_name">Logo nas Armaduras</h3>
            <p class="text-xs text-titanium-400 font-sans leading-relaxed mb-4" data-i18n="cota_4_desc">Logomarca adesivada diretamente nos robôs de combate em arena (Astérion, Cáragor, F-18).</p>
            <div class="space-y-2 pt-4 text-xs text-titanium-300 font-sans">
              <div class="flex items-start gap-2">{SVG_CHECK} <span data-i18n="cota_4_b1">Benefícios Prata</span></div>
              <div class="flex items-start gap-2">{SVG_CHECK} <span data-i18n="cota_4_b2">Logo nas armaduras</span></div>
              <div class="flex items-start gap-2">{SVG_CHECK} <span data-i18n="cota_4_b3">Posição na camisa</span></div>
            </div>
          </div>
          <div class="mt-6 pt-3">
            <a href="mailto:equipe@trincabotz.com.br" data-email-tier="ouro" onclick="this.href = buildSponsorMailto('ouro', currentAppLang)" class="touch-target w-full inline-flex items-center justify-center rounded-xl border border-surface-border hover:border-primary/50 text-xs font-mono uppercase tracking-wider font-semibold text-titanium-200 transition-all" style="padding: 0.75rem 1.5rem;" data-i18n="cota_select_btn">Apoiar</a>
          </div>
        </div>

        <!-- COTA DIAMANTE (MASTER) -->
        <div class="tier-card tier-diamante p-6 rounded-xl flex flex-col justify-between group hover:-translate-y-0.5">
          <div>
            <span class="text-[10px] font-mono uppercase tracking-wider text-sky-400 font-bold block mb-2" data-i18n="cota_5_tag">05 · Diamante Master</span>
            <div class="font-display font-bold text-xl text-white uppercase mb-1" data-i18n="cota_5_val">A partir R$ 16k</div>
            <h3 class="font-mono text-xs text-titanium-300 uppercase mb-3" data-i18n="cota_5_name">Naming Rights</h3>
            <p class="text-xs text-titanium-400 font-sans leading-relaxed mb-4" data-i18n="cota_5_desc">Parceria estratégica máxima com naming rights de projetos e recrutamento prioritário na UFCI-MG.</p>
            <div class="space-y-2 pt-4 text-xs text-titanium-300 font-sans">
              <div class="flex items-start gap-2">{SVG_CHECK} <span data-i18n="cota_5_b1">Benefícios Ouro</span></div>
              <div class="flex items-start gap-2">{SVG_CHECK} <span data-i18n="cota_5_b2">Naming rights de robô</span></div>
              <div class="flex items-start gap-2">{SVG_CHECK} <span data-i18n="cota_5_b3">Acesso a talentos</span></div>
            </div>
          </div>
          <div class="mt-6 pt-3">
            <a href="mailto:equipe@trincabotz.com.br" data-email-tier="diamante" onclick="this.href = buildSponsorMailto('diamante', currentAppLang)" class="touch-target agency-btn w-full inline-flex items-center justify-center rounded-xl bg-primary text-white text-xs font-mono uppercase tracking-wider font-semibold transition-all" style="padding: 0.75rem 1.5rem;" data-i18n="cota_select_btn">Apoiar</a>
          </div>
        </div>

      </div>

      <!-- APOIADORES DIAMANTE -->
      <div class="mb-14 p-8 sm:p-10 rounded-2xl bg-surface/90">
        <div class="flex flex-col sm:flex-row sm:items-center justify-between gap-4 mb-8">
          <h2 class="font-display font-bold text-2xl text-white tracking-tight">
            Apoiadores Diamante
          </h2>
          <a href="mailto:equipe@trincabotz.com.br" data-email-tier="diamante" onclick="this.href = buildSponsorMailto('diamante', currentAppLang)" class="shrink-0 px-4 py-2 rounded-xl bg-primary text-white text-xs font-mono uppercase tracking-wider font-semibold">
            Seja Apoiador Diamante
          </a>
        </div>
        <div class="diamond-sponsors-grid">
          <a href="https://www.cefetmg.br/" target="_blank" rel="noopener noreferrer" class="diamond-sponsor-card bg-surface-raised/80 group">
            <div class="diamond-sponsor-logo-box" aria-hidden="true">
              <img src="assets/logos/ufcimg/trimmed/logo_ufcimg_completa_vertical_branca.png" alt="" class="logo-ufcimg-dark">
              <img src="assets/logos/ufcimg/trimmed/logo_ufcimg_completa_vertical.png" alt="" class="logo-ufcimg-light">
            </div>
            <span class="sponsor-name text-titanium-300">UFCI-MG</span>
          </a>
          <a href="https://kaishin.com.br/" target="_blank" rel="noopener noreferrer" class="diamond-sponsor-card bg-surface-raised/80 group">
            <div class="diamond-sponsor-logo-box" aria-hidden="true">
              <span class="inline-flex items-center justify-center rounded-lg px-3 py-1" style="height: 52px; background-color: rgba(255, 255, 255, 0.95);">
                <img src="assets/patrocinadores/kaishin.png" alt="" style="height: 44px; width: auto; max-width: 200px; object-fit: contain;">
              </span>
            </div>
            <span class="sponsor-name text-titanium-400">KAISHIN</span>
          </a>
          <a href="https://www.isso.org.br/" target="_blank" rel="noopener noreferrer" class="diamond-sponsor-card bg-surface-raised/80 group">
            <div class="diamond-sponsor-logo-box" aria-hidden="true">
              <span class="inline-flex items-center justify-center rounded-lg px-3 py-1" style="height: 52px; background-color: rgba(255, 255, 255, 0.95);">
                <img src="assets/patrocinadores/isso-sotreq.png" alt="" style="height: 44px; width: auto; max-width: 200px; object-fit: contain;">
              </span>
            </div>
            <span class="sponsor-name text-titanium-400">iSSO Sotreq</span>
          </a>
          <a href="https://treffer.com.br/" target="_blank" rel="noopener noreferrer" class="diamond-sponsor-card bg-surface-raised/80 group">
            <div class="diamond-sponsor-logo-box" aria-hidden="true">
              <img src="assets/patrocinadores/treffer.png" alt="">
            </div>
            <span class="sponsor-name text-titanium-300">Treffer</span>
          </a>
          <a href="https://www.s4e.tech/" target="_blank" rel="noopener noreferrer" class="diamond-sponsor-card bg-surface-raised/80 group">
            <div class="diamond-sponsor-logo-box" aria-hidden="true">
              <img src="assets/patrocinadores/s4etech.svg" alt="">
            </div>
            <span class="sponsor-name text-titanium-400">S4E Tech</span>
          </a>
          <a href="https://www.cefetmg.br/" target="_blank" rel="noopener noreferrer" class="diamond-sponsor-card bg-surface-raised/80 group">
            <div class="diamond-sponsor-logo-box" aria-hidden="true">
              <span class="inline-flex items-center justify-center rounded-lg px-3 py-1" style="height: 52px; background-color: rgba(255, 255, 255, 0.95);">
                <img src="assets/branding/neac-d400.png" alt="" style="height: 44px; width: auto; max-width: 200px; object-fit: contain;">
              </span>
            </div>
            <span class="sponsor-name text-titanium-300">NEAC</span>
          </a>
        </div>
      </div>

      <!-- ESTEIRA ANIMADA DE APOIADORES (EM ORDEM DE IMPORTÂNCIA) -->
      <div class="p-8 sm:p-10 rounded-2xl bg-surface/90" style="margin-bottom: 4.5rem;">
        <div class="flex flex-col sm:flex-row sm:items-center justify-between gap-2 mb-6">
          <h2 class="font-display font-bold text-xl text-white tracking-tight">
            Apoiadores &amp; Parceiros Técnicos
          </h2>
          <span class="text-[11px] font-mono text-titanium-400">Dispostos por ordem de apoio</span>
        </div>
        <div class="sponsor-marquee-viewport py-4">
          <div class="sponsor-marquee-track">
            {MARQUEE_HTML}
            {MARQUEE_HTML_DUP}
          </div>
        </div>
      </div>

      <!-- FORMULÁRIO E CONTATO -->
      <div id="contato-form" class="grid grid-cols-1 lg:grid-cols-12 gap-8 items-stretch">
        
        <!-- DIRECT INFO (5 COLS) -->
        <div class="lg:col-span-5 rounded-xl bg-surface border border-surface-border p-8 flex flex-col justify-between">
          <div>
            <h2 class="font-display font-bold text-2xl text-white uppercase mb-4" data-i18n="contact_corp_title">Fale com a Capitania</h2>
            <p class="text-xs text-titanium-300 font-sans leading-relaxed mb-6" data-i18n="contact_corp_desc">
              Agende uma visita técnica à equipe na UFCI-MG (antigo CEFET-MG) ou uma reunião com a capitania para alinhar formas de apoio, ações sociais, visitas técnicas e outros assuntos.
            </p>
            <div class="space-y-4 text-xs font-mono text-titanium-300 divide-y divide-surface-border/50">
              <div class="pt-2 flex items-center gap-3">
                <span class="text-primary" aria-hidden="true">{SVG_MAIL}</span>
                <a href="mailto:equipe@trincabotz.com.br" data-email-tier="geral" onclick="this.href = buildSponsorMailto('geral', currentAppLang)" class="text-white hover:text-primary transition-colors">equipe@trincabotz.com.br</a>
              </div>
              <div class="pt-4 flex items-center gap-3">
                <span class="text-primary" aria-hidden="true">{SVG_PHONE}</span>
                <a href="https://wa.me/5531972642554?text=Ol%C3%A1%20equipe%20Trincabotz%20UFCI-MG!%20Vim%20pelo%20site%20oficial%20e%20gostaria%20de%20conversar%20com%20voc%C3%AAs." data-wpp-link="true" onclick="this.href = buildWhatsappUrl(currentAppLang)" target="_blank" rel="noopener noreferrer" class="text-white hover:text-primary transition-colors">+55 (31) 97264-2554 (WhatsApp Oficial)</a>
              </div>
              <div class="pt-4 flex items-start gap-3">
                <span class="text-primary mt-0.5" aria-hidden="true">{SVG_LOCATION}</span>
                <a href="https://www.google.com/maps/search/?api=1&query=CEFET-MG+Campus+II+Av.+Amazonas+7675+Nova+Gameleira+Belo+Horizonte+MG" target="_blank" rel="noopener noreferrer" class="text-titanium-300 hover:text-white transition-colors leading-tight">Av. Amazonas, 7675 · Campus II, Nova Gameleira, Belo Horizonte - MG (NEAC / DEMAT)</a>
              </div>
            </div>
          </div>
        </div>

        <!-- FORMULÁRIO (7 COLS) -->
        <div class="lg:col-span-7 rounded-xl bg-surface border border-surface-border p-8">
          <h2 class="font-display font-bold text-xl text-white uppercase mb-2" data-i18n="form_title">Envie uma Proposta de Parceria</h2>
          <p class="text-xs text-titanium-400 font-sans mb-6" data-i18n="form_sub">Preencha o formulário para receber nossa proposta completa e agendar uma reunião técnica.</p>
          
          <form onsubmit="handlePartnershipSubmit(event)" class="space-y-4">
            <div class="grid grid-cols-1 sm:grid-cols-2 gap-4">
              <div>
                <label for="part-company-input" class="sr-only" data-i18n="form_ph_company">Nome da Empresa *</label>
                <input id="part-company-input" name="company" type="text" autocomplete="organization" required placeholder="Nome da Empresa *" data-i18n-ph="form_ph_company" class="w-full h-11 px-3.5 rounded bg-surface-raised border border-surface-border text-xs text-white placeholder-titanium-500 focus:outline-none focus:border-primary">
              </div>
              <div>
                <label for="part-rep-input" class="sr-only" data-i18n="form_ph_rep">Representante ou Cargo *</label>
                <input id="part-rep-input" name="representative" type="text" autocomplete="name" required placeholder="Representante ou Cargo *" data-i18n-ph="form_ph_rep" class="w-full h-11 px-3.5 rounded bg-surface-raised border border-surface-border text-xs text-white placeholder-titanium-500 focus:outline-none focus:border-primary">
              </div>
            </div>
            <div class="grid grid-cols-1 sm:grid-cols-2 gap-4">
              <div>
                <label for="part-email-input" class="sr-only" data-i18n="form_ph_email">E-mail Corporativo *</label>
                <input id="part-email-input" name="email" type="email" autocomplete="email" required placeholder="E-mail Corporativo *" data-i18n-ph="form_ph_email" class="w-full h-11 px-3.5 rounded bg-surface-raised border border-surface-border text-xs text-white placeholder-titanium-500 focus:outline-none focus:border-primary">
              </div>
              <div>
                <label for="form-tier-select" class="sr-only" data-i18n="lbl_tier_select">Selecionar Cota de Parceria</label>
                <select id="form-tier-select" name="tier" class="w-full h-11 px-3.5 rounded bg-surface-raised border border-surface-border text-xs text-white focus:outline-none focus:border-primary">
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
            </div>
            <div>
              <label for="part-msg-textarea" class="sr-only" data-i18n="form_ph_msg">Descreva o formato de interesse da sua empresa</label>
              <textarea id="part-msg-textarea" name="message" rows="4" required placeholder="Descreva brevemente o formato de interesse da sua empresa..." data-i18n-ph="form_ph_msg" class="w-full p-3.5 rounded bg-surface-raised border border-surface-border text-xs text-white placeholder-titanium-500 focus:outline-none focus:border-primary"></textarea>
            </div>
            <button type="submit" class="w-full touch-target agency-btn py-3 rounded bg-primary hover:bg-primary-hover text-white font-mono font-bold text-xs uppercase tracking-wider transition-all">
              <span data-i18n="form_submit_btn">Registrar Contato</span>
              <span class="ml-2" aria-hidden="true">{SVG_ARROW_RIGHT}</span>
            </button>
          </form>
          <div id="partnership-success" role="status" aria-live="polite" class="hidden mt-4 p-4 rounded bg-surface-raised border border-emerald-500/40 text-emerald-400 text-xs font-mono text-center" data-i18n="form_success_msg">
            Proposta enviada com sucesso. A capitania do Trincabotz entrará em contato em breve.
          </div>
        </div>

      </div>

      <!-- DOWNLOAD OFFICIAL DOCUMENTS CALLOUT (MOVIDO PARA O FIM DA PÁGINA) -->
      <div class="mt-12 p-6 rounded-xl bg-surface border border-surface-border flex flex-col sm:flex-row sm:items-center justify-between gap-4">
        <div class="flex items-center gap-4">
          <div class="text-primary shrink-0" aria-hidden="true">
            {SVG_DOWNLOAD}
          </div>
          <div>
            <h2 class="font-display font-bold text-white text-base uppercase" data-i18n="part_callout_title">Documentação Oficial de Parceria</h2>
            <p class="text-xs text-titanium-400 font-sans" data-i18n="part_callout_desc">Acesse a proposta completa com detalhamento de contrapartidas, alcance nas redes (+23.500 visualizações) e cotas.</p>
          </div>
        </div>
        <div class="flex flex-wrap items-center gap-3">
          <a href="assets/docs/proposta_parceria_trincabotz_2025.pdf" download class="touch-target agency-btn px-4 py-2 rounded border border-surface-border hover:border-primary/50 text-xs font-mono text-white transition-all">
            <span data-i18n="part_btn_prop">Proposta 2025 (PDF)</span>
            <span class="ml-2" aria-hidden="true">{SVG_DOWNLOAD}</span>
          </a>
          <a href="assets/docs/midia_kit_trincabotz.pdf" download class="touch-target agency-btn px-4 py-2 rounded border border-surface-border hover:border-primary/50 text-xs font-mono text-white transition-all">
            <span data-i18n="part_btn_media">Mídia Kit (PDF)</span>
            <span class="ml-2" aria-hidden="true">{SVG_DOWNLOAD}</span>
          </a>
        </div>
      </div>

    </div>

  </section>

  <!-- 06. PROCESSO SELETIVO (05 · PROCESSO SELETIVO & TRAINEE) -->
  <section id="equipe" class="spa-view relative py-28 px-4 sm:px-6 lg:px-8 z-10 overflow-hidden">

    <div class="max-w-7xl mx-auto">
      <div class="grid grid-cols-1 lg:grid-cols-12 gap-8 lg:gap-10 items-start">
        
        <!-- COLUNA ESQUERDA: TÍTULO + PORTAL DO PROCESSO SELETIVO -->
        <div class="lg:col-span-7">
          <div class="mb-8 border-b border-surface-border pb-6">
            <span class="text-xs font-mono font-bold tracking-[0.25em] text-primary uppercase block mb-2" data-i18n="team_eyebrow">05 · PROCESSO SELETIVO</span>
            <h1 class="font-display font-black text-3xl sm:text-5xl text-white uppercase tracking-tight mb-4">
              <span id="title-glitch-equipe"><span class="hero-glitch-word word-white" data-text="PROCESSO SELETIVO &amp; TRAINEE">PROCESSO SELETIVO &amp; TRAINEE</span></span>
            </h1>
            <p class="text-sm text-titanium-400 font-sans leading-relaxed" data-i18n="team_desc">
              Capacitação semestral intensiva para discentes dos cursos técnicos e de graduação da UFCI-MG (antigo CEFET-MG). Venha projetar robôs campeões!
            </p>
          </div>

          <!-- PORTAL DO PROCESSO SELETIVO (4 ETAPAS REAIS) -->
          <div class="rounded-2xl bg-surface border border-surface-border p-8 sm:p-10 relative overflow-hidden">
            <span class="text-xs font-mono uppercase tracking-widest text-primary font-bold block mb-2" data-i18n="ps_eyebrow">
              Processo Seletivo Semestral · UFCI-MG
            </span>
            <h2 class="font-display font-black text-2xl sm:text-3xl text-white uppercase tracking-tight mb-4" data-i18n="ps_title">
              Ingresse na Equipe de Competição
            </h2>
            <p class="text-sm text-titanium-300 font-sans leading-relaxed mb-8" data-i18n="ps_desc">
              Processo voltado a discentes dos cursos técnicos e de graduação da UFCI-MG (antigo CEFET-MG). O programa capacita o trainee nos fundamentos da engenharia mecânica, eletrônica e de projetos antes da atuação nas arenas.
            </p>

            <!-- 4 ETAPAS (MINIMALISTA) -->
            <div class="grid grid-cols-2 sm:grid-cols-4 gap-4 mb-8 text-xs font-mono">
              <div class="py-3 border-b-2 border-primary/60">
                <span class="text-titanium-400 text-[11px] block mb-1" data-i18n="ps_s1_label">Etapa 01</span>
                <span class="text-white font-semibold text-sm" data-i18n="ps_s1_name">Inscrições</span>
              </div>
              <div class="py-3 border-b-2 border-surface-border">
                <span class="text-titanium-400 text-[11px] block mb-1" data-i18n="ps_s2_label">Etapa 02</span>
                <span class="text-white font-semibold text-sm" data-i18n="ps_s2_name">Dinâmica em Grupo</span>
              </div>
              <div class="py-3 border-b-2 border-surface-border">
                <span class="text-titanium-400 text-[11px] block mb-1" data-i18n="ps_s3_label">Etapa 03</span>
                <span class="text-white font-semibold text-sm" data-i18n="ps_s3_name">Desafio Técnico</span>
              </div>
              <div class="py-3 border-b-2 border-surface-border">
                <span class="text-titanium-400 text-[11px] block mb-1" data-i18n="ps_s4_label">Etapa 04</span>
                <span class="text-white font-semibold text-sm" data-i18n="ps_s4_name">Entrevistas</span>
              </div>
            </div>

            <div class="flex flex-wrap items-center gap-4">
              <a href="https://ps.trincabotz.com.br/" target="_blank" rel="noopener noreferrer" class="touch-target agency-btn rounded bg-primary hover:bg-primary-hover text-white font-mono font-bold text-xs uppercase tracking-wider transition-all" style="padding: 0.9rem 2rem;">
                <span data-i18n="ps_btn_portal">Portal Oficial do Trainee</span>
                <span class="ml-2">{SVG_ARROW_UP_RIGHT}</span>
              </a>
              <a href="https://www.instagram.com/trincabotz/" target="_blank" rel="noopener noreferrer" class="touch-target px-6 py-3.5 rounded border border-surface-border hover:border-titanium-400 font-mono text-xs text-titanium-300 hover:text-white transition-all">
                <span data-i18n="ps_btn_insta">Acompanhar Editais no Instagram</span>
                <span class="ml-1.5">{SVG_ARROW_UP_RIGHT}</span>
              </a>
            </div>
          </div>
        </div>

        <!-- COLUNA DIREITA: REEL OFICIAL INSTAGRAM -->
        <div class="lg:col-span-5 flex justify-center lg:justify-end">
            <div class="hero-reel-container group">
              <video 
                id="hero-reel-player"
                class="w-full h-full object-cover"
                src="assets/videos/hero_reel.mp4"
                muted
                loop
                playsinline
                preload="metadata"
              ></video>

              <div class="hero-reel-bottom-overlay">
                <div class="flex items-center justify-between gap-3">
                  <button 
                    id="hero-reel-play-btn" 
                    onclick="toggleHeroReelPlay()"
                    aria-label="Pausar ou reproduzir vídeo"
                    class="touch-target p-2 rounded-full bg-black/60 backdrop-blur-md border border-white/15 text-white hover:bg-primary hover:border-primary transition-all active:scale-95 flex items-center justify-center w-9 h-9"
                  >
                    <span id="hero-reel-play-icon">{SVG_PAUSE}</span>
                  </button>

                  <button 
                    id="hero-reel-mute-btn" 
                    onclick="toggleHeroReelMute()"
                    aria-label="Ativar Som"
                    class="touch-target px-3.5 py-1.5 rounded-full bg-black/60 backdrop-blur-md border border-white/15 text-white/90 hover:bg-white/10 hover:border-white/30 transition-all active:scale-95 flex items-center gap-2 text-[10px] font-mono font-medium"
                  >
                    <span id="hero-reel-mute-icon">{SVG_VOLUME_X}</span>
                    <span id="hero-reel-mute-label" data-i18n="hero_reel_sound_off">Ativar Som</span>
                  </button>
                </div>

                <div class="hero-reel-progress-track" onclick="seekHeroReel(event)">
                  <div id="hero-reel-progress" class="hero-reel-progress-fill" style="width: 0%;"></div>
                </div>
              </div>
            </div>
          </div>
        </div>
      </div>

    </div>

  </section>
  <!-- 07. CONTATO OFICIAL (06 · CANAIS DE COMUNICAÇÃO, KANBAN, MAPA & FAQ INTERATIVO) -->
  <section id="contato" class="spa-view relative py-28 px-4 sm:px-6 lg:px-8 z-10 overflow-hidden">
    <div class="max-w-7xl mx-auto">

      <!-- HEADER + CTAs RÁPIDOS -->
      <div class="border-b border-surface-border flex flex-col lg:flex-row lg:items-end justify-between" style="margin-bottom: 4rem; padding-bottom: 2.5rem; gap: 1.5rem;">
        <div class="max-w-3xl">
          <span class="text-xs font-mono font-bold tracking-[0.25em] text-primary uppercase block mb-2" data-i18n="contact_eyebrow">06 · CANAIS DE COMUNICAÇÃO</span>
          <h1 class="font-display font-black text-3xl sm:text-5xl text-white uppercase tracking-tight mb-4">
            <span id="title-glitch-contato" class="inline-block" style="white-space: nowrap;"><span class="hero-glitch-word word-white" data-text="FALE COM O">FALE COM O</span> <span class="hero-glitch-word word-red" data-text="TRINCABOTZ">TRINCABOTZ</span></span>
          </h1>
          <p class="text-sm text-titanium-400 font-sans leading-relaxed" data-i18n="contact_page_desc">
            Canais diretos para propostas de patrocínio, agendamento de visitas técnicas à nossa oficina, palestras escolares, imprensa e informações institucionais sobre a equipe de robótica da UFCI-MG (antigo CEFET-MG).
          </p>
        </div>
        <div class="flex flex-wrap items-center gap-3 shrink-0">
          <a href="mailto:equipe@trincabotz.com.br" data-email-tier="geral" onclick="this.href = buildSponsorMailto('geral', currentAppLang)" class="touch-target agency-btn inline-flex items-center gap-2 px-5 py-3 rounded-xl bg-primary hover:bg-primary-hover text-white font-mono text-xs font-semibold uppercase tracking-wider transition-all">
            {SVG_MAIL}
            <span>Enviar E-mail ↗</span>
          </a>
          <a href="https://wa.me/5531972642554?text=Ol%C3%A1%20equipe%20Trincabotz%20UFCI-MG!%20Vim%20pelo%20site%20oficial%20e%20gostaria%20de%20conversar%20com%20voc%C3%AAs." data-wpp-link="true" onclick="this.href = buildWhatsappUrl(currentAppLang)" target="_blank" rel="noopener noreferrer" class="touch-target agency-btn inline-flex items-center gap-2 px-5 py-3 rounded-xl bg-surface-raised border border-surface-border hover:border-emerald-500/60 text-white font-mono text-xs font-semibold uppercase tracking-wider transition-all">
            {SVG_PHONE}
            <span>WhatsApp ↗</span>
          </a>
        </div>
      </div>

      <!-- TRIAGEM RÁPIDA: COMO PODEMOS AJUDAR? -->
      <div style="margin-bottom: 4.5rem;">
        <div class="flex items-center justify-between gap-4" style="margin-bottom: 1.75rem;">
          <div>
            <span class="text-[11px] font-mono uppercase tracking-[0.2em] text-primary font-bold block" style="margin-bottom: 0.45rem;">Direcionamento Rápido</span>
            <h2 class="font-display font-bold text-2xl text-white uppercase tracking-tight">Como Podemos Ajudar?</h2>
          </div>
          <span class="hidden sm:inline-block text-xs font-mono text-titanium-400">Clique para pré-selecionar o assunto no formulário</span>
        </div>
        <div id="contato-triage-grid">
          <button type="button" onclick="selectContactTopic('patrocinio')" class="agency-card group text-left p-5 rounded-xl bg-surface/90 border border-surface-border hover:border-primary/60 transition-all duration-300 hover:-translate-y-0.5 cursor-pointer">
            <span class="text-[10px] font-mono uppercase tracking-widest text-primary font-bold block mb-2">01 · Empresas</span>
            <h3 class="font-display font-bold text-lg text-white uppercase group-hover:text-primary transition-colors mb-1.5">Patrocínio</h3>
            <p class="text-xs text-titanium-400 font-sans leading-relaxed">Apoie os robôs, ganhe visibilidade em arenas nacionais e receba contrapartidas.</p>
          </button>
          <button type="button" onclick="selectContactTopic('ps')" class="agency-card group text-left p-5 rounded-xl bg-surface/90 border border-surface-border hover:border-primary/60 transition-all duration-300 hover:-translate-y-0.5 cursor-pointer">
            <span class="text-[10px] font-mono uppercase tracking-widest text-sky-400 font-bold block mb-2">02 · Estudantes</span>
            <h3 class="font-display font-bold text-lg text-white uppercase group-hover:text-primary transition-colors mb-1.5">Participar da Equipe</h3>
            <p class="text-xs text-titanium-400 font-sans leading-relaxed">Dúvidas sobre o Processo Seletivo em Mecânica, Eletrônica, Computação ou Gestão.</p>
          </button>
          <button type="button" onclick="selectContactTopic('visita')" class="agency-card group text-left p-5 rounded-xl bg-surface/90 border border-surface-border hover:border-primary/60 transition-all duration-300 hover:-translate-y-0.5 cursor-pointer">
            <span class="text-[10px] font-mono uppercase tracking-widest text-emerald-400 font-bold block mb-2">03 · Comunidade</span>
            <h3 class="font-display font-bold text-lg text-white uppercase group-hover:text-primary transition-colors mb-1.5">Visitas &amp; Oficinas</h3>
            <p class="text-xs text-titanium-400 font-sans leading-relaxed">Agende visitas à oficina no NEAC ou convide a equipe para palestras e escolas.</p>
          </button>
          <button type="button" onclick="selectContactTopic('imprensa')" class="agency-card group text-left p-5 rounded-xl bg-surface/90 border border-surface-border hover:border-primary/60 transition-all duration-300 hover:-translate-y-0.5 cursor-pointer">
            <span class="text-[10px] font-mono uppercase tracking-widest text-amber-400 font-bold block mb-2">04 · Mídia</span>
            <h3 class="font-display font-bold text-lg text-white uppercase group-hover:text-primary transition-colors mb-1.5">Imprensa &amp; Parcerias</h3>
            <p class="text-xs text-titanium-400 font-sans leading-relaxed">Entrevistas, reportagens, feiras tecnológicas e parcerias institucionais.</p>
          </button>
        </div>
      </div>

      <!-- KANBAN DE INFORMAÇÕES DE CONTATO (BOARD MODULAR EM 3 COLUNAS) -->
      <div style="margin-bottom: 4.5rem;">
        <div class="flex items-center justify-between gap-4" style="margin-bottom: 1.75rem;">
          <div>
            <span class="text-[11px] font-mono uppercase tracking-[0.2em] text-primary font-bold block" style="margin-bottom: 0.45rem;">Quadro Operacional</span>
            <h2 class="font-display font-bold text-2xl text-white uppercase tracking-tight">Informações de Contato</h2>
          </div>
        </div>

        <div class="grid grid-cols-1 lg:grid-cols-3 items-stretch" style="gap: 1.5rem;">
          <!-- COLUNA KANBAN 1: CANAIS DIRETOS -->
          <div class="rounded-2xl bg-surface/70 border border-surface-border flex flex-col" style="padding: 1.5rem; gap: 1rem;">
            <div class="flex items-center justify-between pb-2.5 border-b border-surface-border/70">
              <span class="inline-flex items-center gap-2 text-xs font-mono font-bold uppercase tracking-wider text-white">
                <span class="w-2 h-2 rounded-full bg-primary"></span>
                Canais Diretos
              </span>
              <span class="text-[10px] font-mono px-2 py-0.5 rounded bg-surface-raised text-titanium-400 border border-surface-border">02</span>
            </div>

            <a href="mailto:equipe@trincabotz.com.br" data-email-tier="geral" onclick="this.href = buildSponsorMailto('geral', currentAppLang)" class="agency-card group p-4 rounded-xl bg-surface-raised/80 border border-surface-border hover:border-primary/60 transition-all duration-300 hover:-translate-y-0.5 flex flex-col justify-between gap-3">
              <div>
                <span class="text-[10px] font-mono uppercase tracking-wider text-primary font-bold block mb-1">Capitania &amp; Patrocínios</span>
                <h3 class="font-display font-bold text-base text-white group-hover:text-primary transition-colors">E-mail Oficial</h3>
                <p class="text-xs text-titanium-300 font-mono mt-1 break-all">equipe@trincabotz.com.br</p>
              </div>
              <span class="text-[11px] font-mono text-titanium-400 flex items-center justify-between pt-2 border-t border-surface-border/60">
                <span>Propostas, editais e mídia</span>
                <span class="text-primary">{SVG_ARROW_RIGHT}</span>
              </span>
            </a>

            <a href="https://wa.me/5531972642554?text=Ol%C3%A1%20equipe%20Trincabotz%20UFCI-MG!%20Vim%20pelo%20site%20oficial%20e%20gostaria%20de%20conversar%20com%20voc%C3%AAs." data-wpp-link="true" onclick="this.href = buildWhatsappUrl(currentAppLang)" target="_blank" rel="noopener noreferrer" class="agency-card group p-4 rounded-xl bg-surface-raised/80 border border-surface-border hover:border-emerald-500/60 transition-all duration-300 hover:-translate-y-0.5 flex flex-col justify-between gap-3">
              <div>
                <span class="text-[10px] font-mono uppercase tracking-wider text-emerald-400 font-bold block mb-1">Atendimento Ágil</span>
                <h3 class="font-display font-bold text-base text-white group-hover:text-emerald-400 transition-colors">WhatsApp Oficial</h3>
                <p class="text-xs text-titanium-300 font-mono mt-1">+55 (31) 97264-2554</p>
              </div>
              <span class="text-[11px] font-mono text-titanium-400 flex items-center justify-between pt-2 border-t border-surface-border/60">
                <span>Conversa direta com a gestão</span>
                <span class="text-emerald-400">{SVG_ARROW_UP_RIGHT}</span>
              </span>
            </a>
          </div>

          <!-- COLUNA KANBAN 2: SEDE & HORÁRIOS -->
          <div class="rounded-2xl bg-surface/70 border border-surface-border flex flex-col" style="padding: 1.5rem; gap: 1rem;">
            <div class="flex items-center justify-between pb-2.5 border-b border-surface-border/70">
              <span class="inline-flex items-center gap-2 text-xs font-mono font-bold uppercase tracking-wider text-white">
                <span class="w-2 h-2 rounded-full bg-sky-400"></span>
                Sede &amp; Operação
              </span>
              <span class="text-[10px] font-mono px-2 py-0.5 rounded bg-surface-raised text-titanium-400 border border-surface-border">02</span>
            </div>

            <a href="https://www.google.com/maps/search/?api=1&query=CEFET-MG+Campus+II+Av.+Amazonas+7675+Nova+Gameleira+Belo+Horizonte+MG" target="_blank" rel="noopener noreferrer" class="agency-card group p-4 rounded-xl bg-surface-raised/80 border border-surface-border hover:border-sky-400/60 transition-all duration-300 hover:-translate-y-0.5 flex flex-col justify-between gap-3">
              <div>
                <span class="text-[10px] font-mono uppercase tracking-wider text-sky-400 font-bold block mb-1">Oficina &amp; Laboratório</span>
                <h3 class="font-display font-bold text-base text-white group-hover:text-sky-400 transition-colors">Campus II · Prédio 10 (NEAC)</h3>
                <p class="text-xs text-titanium-300 font-sans mt-1 leading-relaxed">Av. Amazonas, 7675 · Nova Gameleira, Belo Horizonte - MG, CEP 30510-000</p>
              </div>
              <span class="text-[11px] font-mono text-titanium-400 flex items-center justify-between pt-2 border-t border-surface-border/60">
                <span>Abrir no Google Maps</span>
                <span class="text-sky-400">{SVG_ARROW_UP_RIGHT}</span>
              </span>
            </a>

            <div class="agency-card p-4 rounded-xl bg-surface-raised/80 border border-surface-border flex flex-col justify-between gap-3 flex-1">
              <div>
                <span class="text-[10px] font-mono uppercase tracking-wider text-titanium-400 font-bold block mb-1">Funcionamento &amp; Acesso</span>
                <h3 class="font-display font-bold text-base text-white">Segunda a Sexta · 08h às 18h</h3>
                <p class="text-xs text-titanium-400 font-sans mt-1 leading-relaxed">Visitas técnicas mediante agendamento prévio. Acesso via Estação BRT Gameleira e Via Expressa Leste-Oeste.</p>
              </div>
              <span class="text-[11px] font-mono text-titanium-400 pt-2 border-t border-surface-border/60 block">
                UFCI-MG (antigo CEFET-MG) · DEMAT
              </span>
            </div>
          </div>

          <!-- COLUNA KANBAN 3: REDES & ARENAS -->
          <div class="rounded-2xl bg-surface/70 border border-surface-border flex flex-col" style="padding: 1.5rem; gap: 1rem;">
            <div class="flex items-center justify-between pb-2.5 border-b border-surface-border/70">
              <span class="inline-flex items-center gap-2 text-xs font-mono font-bold uppercase tracking-wider text-white">
                <span class="w-2 h-2 rounded-full bg-amber-400"></span>
                Redes &amp; Circuito
              </span>
              <span class="text-[10px] font-mono px-2 py-0.5 rounded bg-surface-raised text-titanium-400 border border-surface-border">02</span>
            </div>

            <div class="p-4 rounded-xl bg-surface-raised/80 border border-surface-border flex flex-col justify-between gap-3">
              <div>
                <span class="text-[10px] font-mono uppercase tracking-wider text-titanium-400 font-bold block mb-1">Comunidade &amp; Bastidores</span>
                <h3 class="font-display font-bold text-base text-white mb-3">Redes Sociais</h3>
              </div>
              <div class="grid grid-cols-2" style="gap: 0.625rem;">
                <a href="https://www.instagram.com/trincabotz/" target="_blank" rel="noopener noreferrer" class="social-banner-btn btn-insta">
                  <div class="social-banner-icon">
                    <svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><rect width="20" height="20" x="2" y="2" rx="5" ry="5"/><path d="M16 11.37A4 4 0 1 1 12.63 8 4 4 0 0 1 16 11.37z"/><line x1="17.5" x2="17.51" y1="6.5" y2="6.5"/></svg>
                  </div>
                  <div class="social-banner-label"><span>Instagram</span><span class="opacity-80 text-[10px]">↗</span></div>
                </a>
                <a href="https://www.youtube.com/user/trincabotz" target="_blank" rel="noopener noreferrer" class="social-banner-btn btn-youtube">
                  <div class="social-banner-icon">
                    <svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M2.5 17a24.12 24.12 0 0 1 0-10 2 2 0 0 1 1.4-1.4 49.56 49.56 0 0 1 16.2 0A2 2 0 0 1 21.5 7a24.12 24.12 0 0 1 0 10 2 2 0 0 1-1.4 1.4 49.55 49.55 0 0 1-16.2 0A2 2 0 0 1 2.5 17"/><path d="m10 15 5-3-5-3v6Z"/></svg>
                  </div>
                  <div class="social-banner-label"><span>YouTube</span><span class="opacity-80 text-[10px]">↗</span></div>
                </a>
                <a href="https://www.linkedin.com/company/trincabotz-cefet-mg/" target="_blank" rel="noopener noreferrer" class="social-banner-btn btn-linkedin">
                  <div class="social-banner-icon">
                    <svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M16 8a6 6 0 0 1 6 6v7h-4v-7a2 2 0 0 0-2-2 2 2 0 0 0-2 2v7h-4v-7a6 6 0 0 1 6-6z"/><rect width="4" height="12" x="2" y="9"/><circle cx="4" cy="4" r="2"/></svg>
                  </div>
                  <div class="social-banner-label"><span>LinkedIn</span><span class="opacity-80 text-[10px]">↗</span></div>
                </a>
                <a href="https://events.robocore.net/teams/13" target="_blank" rel="noopener noreferrer" class="social-banner-btn btn-robocore">
                  <div class="social-banner-icon">
                    <svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M6 9H4.5a2.5 2.5 0 0 1 0-5H6"/><path d="M18 9h1.5a2.5 2.5 0 0 0 0-5H18"/><path d="M4 22h16"/><path d="M10 14.66V17c0 .55-.47.98-.97 1.21C7.85 18.75 7 20.24 7 22"/><path d="M14 14.66V17c0 .55.47.98.97 1.21C16.15 18.75 17 20.24 17 22"/><path d="M18 2H6v7a6 6 0 0 0 12 0V2Z"/></svg>
                  </div>
                  <div class="social-banner-label"><span>RoboCore</span><span class="opacity-80 text-[10px]">↗</span></div>
                </a>
              </div>
            </div>

            <a href="https://app.tapout.gg/teams/Trincabotz%20CEFET-MG" target="_blank" rel="noopener noreferrer" class="agency-card group p-4 rounded-xl bg-surface-raised/80 border border-surface-border hover:border-amber-400/60 transition-all duration-300 hover:-translate-y-0.5 flex flex-col justify-between gap-2 flex-1">
              <div>
                <span class="text-[10px] font-mono uppercase tracking-wider text-amber-400 font-bold block mb-1">Resultados Oficiais</span>
                <h3 class="font-display font-bold text-base text-white group-hover:text-amber-400 transition-colors">Tapout.gg · Equipe #13</h3>
              </div>
              <span class="text-[11px] font-mono text-titanium-400 flex items-center justify-between pt-2 border-t border-surface-border/60">
                <span>Histórico de lutas e rankings</span>
                <span class="text-amber-400">{SVG_ARROW_UP_RIGHT}</span>
              </span>
            </a>
          </div>
        </div>
      </div>

      <!-- FORMULÁRIO COMPLETO E MAPA -->
      <div id="contato-form-card" class="grid grid-cols-1 lg:grid-cols-12 items-start" style="gap: 2.25rem; margin-bottom: 4.5rem;">

        <!-- FORMULÁRIO DE MENSAGEM DIRETA (7 COLS) -->
        <div class="lg:col-span-7 rounded-xl bg-surface border border-surface-border p-8">
          <span class="text-xs font-mono text-primary uppercase tracking-widest block mb-2" data-i18n="contact_form_badge">Mensagem Direta</span>
          <h2 class="font-display font-bold text-2xl text-white uppercase mb-2" data-i18n="contact_form_title">Envie uma Mensagem para a Equipe</h2>
          <p class="text-xs text-titanium-400 font-sans leading-relaxed mb-6" data-i18n="contact_form_sub">
            Preencha seus dados abaixo para iniciar um diálogo técnico, agendar visita à nossa oficina ou solicitar informações para sua empresa ou instituição de ensino.
          </p>

          <form onsubmit="handleContactPageSubmit(event)" class="space-y-4">
            <div class="grid grid-cols-1 sm:grid-cols-2 gap-4">
              <div>
                <label for="contact-name-input" class="block text-[11px] font-mono uppercase tracking-wider text-titanium-400 mb-1.5" data-i18n="lbl_name">Seu Nome / Empresa *</label>
                <input id="contact-name-input" name="name" type="text" autocomplete="name" required placeholder="Ex: Roberto Silva (Empresa XYZ)" data-i18n-ph="contact_ph_name" class="w-full h-11 px-3.5 rounded bg-surface-raised border border-surface-border text-xs text-white placeholder-titanium-500 focus:outline-none focus:border-primary">
              </div>
              <div>
                <label for="contact-email-input" class="block text-[11px] font-mono uppercase tracking-wider text-titanium-400 mb-1.5" data-i18n="lbl_email">E-mail Corporativo ou Pessoal *</label>
                <input id="contact-email-input" name="email" type="email" autocomplete="email" required placeholder="Ex: contato@empresa.com.br" data-i18n-ph="contact_ph_email" class="w-full h-11 px-3.5 rounded bg-surface-raised border border-surface-border text-xs text-white placeholder-titanium-500 focus:outline-none focus:border-primary">
              </div>
            </div>

            <div class="grid grid-cols-1 sm:grid-cols-2 gap-4">
              <div>
                <label for="contact-phone-input" class="block text-[11px] font-mono uppercase tracking-wider text-titanium-400 mb-1.5" data-i18n="lbl_phone">Telefone / WhatsApp</label>
                <input id="contact-phone-input" name="phone" type="tel" autocomplete="tel" placeholder="Ex: +55 (31) 99999-9999" data-i18n-ph="contact_ph_phone" class="w-full h-11 px-3.5 rounded bg-surface-raised border border-surface-border text-xs text-white placeholder-titanium-500 focus:outline-none focus:border-primary">
              </div>
              <div>
                <label for="contact-subject-select" class="block text-[11px] font-mono uppercase tracking-wider text-titanium-400 mb-1.5" data-i18n="lbl_subject">Assunto Principal *</label>
                <select id="contact-subject-select" name="subject" class="w-full h-11 px-3.5 rounded bg-surface-raised border border-surface-border text-xs text-white focus:outline-none focus:border-primary">
                  <option value="patrocinio" data-i18n="opt_subj_sponsor">Proposta de Patrocínio / Parceria</option>
                  <option value="visita" data-i18n="opt_subj_visit">Agendamento de Visita Técnica</option>
                  <option value="oficina" data-i18n="opt_subj_workshop">Palestra ou Oficina em Escola</option>
                  <option value="imprensa" data-i18n="opt_subj_press">Imprensa, Mídia ou Divulgação</option>
                  <option value="ps" data-i18n="opt_subj_ps">Processo Seletivo (Dúvidas)</option>
                  <option value="outro" data-i18n="opt_subj_other">Outros Assuntos Institucionais</option>
                </select>
              </div>
            </div>

            <div>
              <label for="contact-msg-textarea" class="block text-[11px] font-mono uppercase tracking-wider text-titanium-400 mb-1.5" data-i18n="lbl_msg">Mensagem Detalhada *</label>
              <textarea id="contact-msg-textarea" name="message" rows="5" required placeholder="Descreva brevemente como podemos colaborar ou qual a sua solicitação..." data-i18n-ph="contact_ph_msg" class="w-full p-3.5 rounded bg-surface-raised border border-surface-border text-xs text-white placeholder-titanium-500 focus:outline-none focus:border-primary"></textarea>
            </div>

            <button type="submit" class="w-full touch-target agency-btn py-3.5 rounded bg-primary hover:bg-primary-hover text-white font-mono font-bold text-xs uppercase tracking-wider transition-all flex items-center justify-center gap-2">
              <span data-i18n="contact_send_btn">Enviar Mensagem para a Capitania</span>
              <span aria-hidden="true">{SVG_ARROW_RIGHT}</span>
            </button>
          </form>

          <div id="contact-page-success" role="status" aria-live="polite" class="hidden mt-4 p-4 rounded bg-surface-raised border border-emerald-500/40 text-emerald-400 text-xs font-mono text-center">
            Mensagem registrada com sucesso! A capitania do Trincabotz entrará em contato em breve.
          </div>
        </div>

        <!-- INFORMAÇÕES DETALHADAS & MAPA (5 COLS) -->
        <div class="lg:col-span-5 space-y-6">

          <div class="p-6 rounded-xl bg-surface border border-surface-border">
            <h2 class="font-display font-bold text-base text-white uppercase tracking-tight mb-3">
              Universidade Federal de Ciência e Inovação de Minas Gerais
            </h2>
            <div class="space-y-3 text-xs font-mono text-titanium-300">
              <a href="https://www.google.com/maps/search/?api=1&query=CEFET-MG+Campus+II+Av.+Amazonas+7675+Nova+Gameleira+Belo+Horizonte+MG" target="_blank" rel="noopener noreferrer" class="group flex items-start gap-3 hover:text-white transition-colors">
                <span class="text-primary mt-0.5 shrink-0">{SVG_LOCATION}</span>
                <div>
                  <p class="text-white font-medium group-hover:text-primary transition-colors">Campus II · Prédio 10 ↗</p>
                  <p class="text-titanium-400 group-hover:text-titanium-200 leading-relaxed transition-colors">Av. Amazonas, 7675 - Nova Gameleira<br>Belo Horizonte - MG, CEP 30510-000</p>
                  <p class="text-[11px] text-titanium-500 mt-1">Núcleo de Engenharia Aplicada a Competições (NEAC) · DEMAT</p>
                </div>
              </a>
              <div class="flex flex-wrap gap-2 pt-2 border-t border-surface-border">
                <span class="text-[10px] font-mono px-2.5 py-1 rounded bg-surface-raised border border-surface-border text-titanium-300">Estação BRT Gameleira</span>
                <span class="text-[10px] font-mono px-2.5 py-1 rounded bg-surface-raised border border-surface-border text-titanium-300">Via Expressa Leste-Oeste</span>
                <span class="text-[10px] font-mono px-2.5 py-1 rounded bg-surface-raised border border-surface-border text-titanium-300">Portaria Principal</span>
              </div>
            </div>
          </div>

          <!-- MAPA INTERATIVO EMBUTIDO -->
          <div class="rounded-xl overflow-hidden border border-surface-border bg-surface-raised shadow-xl" style="height: 310px;">
            <iframe
              src="https://maps.google.com/maps?q=Av.%20Amazonas%2C%207675%20-%20Nova%20Gameleira%2C%20Belo%20Horizonte%20-%20MG&t=&z=16&ie=UTF8&iwloc=&output=embed"
              title="Mapa Campus II - Trincabotz UFCI-MG"
              loading="lazy"
              referrerpolicy="no-referrer-when-downgrade"
              style="width: 100%; height: 100%; border: 0;"
              allowfullscreen
            ></iframe>
          </div>

        </div>

      </div>

      <!-- PERGUNTAS FREQUENTES (DECK INTERATIVO AUTORAL: SPLIT-PANE) -->
      <div id="contato-faq" class="rounded-2xl bg-surface/90 border border-surface-border" style="padding: 2.25rem;">
        <div class="flex flex-col sm:flex-row sm:items-end justify-between gap-4 border-b border-surface-border" style="margin-bottom: 2rem; padding-bottom: 1.5rem;">
          <div>
            <span class="text-[11px] font-mono uppercase tracking-[0.2em] text-primary font-bold block" style="margin-bottom: 0.45rem;">Central de Respostas</span>
            <h2 class="font-display font-bold text-2xl sm:text-3xl text-white uppercase tracking-tight">Perguntas Frequentes</h2>
          </div>
          <span class="text-xs font-mono text-titanium-400">Selecione um tópico ao lado para ver os detalhes</span>
        </div>

        <div class="grid grid-cols-1 lg:grid-cols-12 gap-6 items-stretch">
          <div class="lg:col-span-5 flex flex-col gap-2.5" role="tablist" aria-label="Perguntas Frequentes">
            <button type="button" role="tab" aria-selected="true" onclick="selectFaqTopic(0)" class="faq-topic-btn active text-left px-4 py-3.5 rounded-xl border border-primary/60 bg-primary/15 text-white transition-all cursor-pointer flex items-center justify-between gap-3">
              <span class="text-xs font-mono font-semibold"><span class="text-primary mr-2">01</span> Como entrar para o Trincabotz?</span>
              <span class="text-primary shrink-0">{SVG_ARROW_RIGHT}</span>
            </button>
            <button type="button" role="tab" aria-selected="false" onclick="selectFaqTopic(1)" class="faq-topic-btn text-left px-4 py-3.5 rounded-xl border border-surface-border bg-surface-raised/60 text-titanium-300 hover:text-white hover:border-primary/40 transition-all cursor-pointer flex items-center justify-between gap-3">
              <span class="text-xs font-mono font-semibold"><span class="text-titanium-500 mr-2">02</span> Como patrocinar ou doar materiais?</span>
              <span class="text-titanium-500 shrink-0">{SVG_ARROW_RIGHT}</span>
            </button>
            <button type="button" role="tab" aria-selected="false" onclick="selectFaqTopic(2)" class="faq-topic-btn text-left px-4 py-3.5 rounded-xl border border-surface-border bg-surface-raised/60 text-titanium-300 hover:text-white hover:border-primary/40 transition-all cursor-pointer flex items-center justify-between gap-3">
              <span class="text-xs font-mono font-semibold"><span class="text-titanium-500 mr-2">03</span> A equipe aceita visitas e palestras?</span>
              <span class="text-titanium-500 shrink-0">{SVG_ARROW_RIGHT}</span>
            </button>
            <button type="button" role="tab" aria-selected="false" onclick="selectFaqTopic(3)" class="faq-topic-btn text-left px-4 py-3.5 rounded-xl border border-surface-border bg-surface-raised/60 text-titanium-300 hover:text-white hover:border-primary/40 transition-all cursor-pointer flex items-center justify-between gap-3">
              <span class="text-xs font-mono font-semibold"><span class="text-titanium-500 mr-2">04</span> Preciso saber robótica antes de entrar?</span>
              <span class="text-titanium-500 shrink-0">{SVG_ARROW_RIGHT}</span>
            </button>
            <button type="button" role="tab" aria-selected="false" onclick="selectFaqTopic(4)" class="faq-topic-btn text-left px-4 py-3.5 rounded-xl border border-surface-border bg-surface-raised/60 text-titanium-300 hover:text-white hover:border-primary/40 transition-all cursor-pointer flex items-center justify-between gap-3">
              <span class="text-xs font-mono font-semibold"><span class="text-titanium-500 mr-2">05</span> Como acompanhar competições e resultados?</span>
              <span class="text-titanium-500 shrink-0">{SVG_ARROW_RIGHT}</span>
            </button>
          </div>

          <div id="faq-answer-panel" class="lg:col-span-7 rounded-xl bg-surface-raised/80 border border-surface-border p-6 sm:p-8 flex flex-col justify-between transition-all duration-300">
            <div>
              <span id="faq-answer-tag" class="inline-flex px-2.5 py-1 rounded bg-primary/15 text-primary border border-primary/40 font-mono text-[10px] font-bold uppercase tracking-wider mb-4">Processo Seletivo</span>
              <h3 id="faq-answer-title" class="font-display font-bold text-xl sm:text-2xl text-white uppercase tracking-tight mb-3">Como entrar para o Trincabotz?</h3>
              <p id="faq-answer-body" class="text-sm text-titanium-300 font-sans leading-relaxed">
                Realizamos Processos Seletivos periódicos para estudantes dos cursos técnicos e superiores da UFCI-MG (antigo CEFET-MG), com vagas para Mecânica, Eletrônica, Computação e Gestão. Acompanhe o Instagram @trincabotz e a aba PS aqui do portal para as datas de abertura.
              </p>
            </div>
            <div class="mt-6 pt-5 border-t border-surface-border flex flex-wrap items-center justify-between gap-3">
              <span class="text-[11px] font-mono text-titanium-400">Dúvida não listada? Envie pela mensagem direta acima.</span>
              <a id="faq-answer-cta" href="#equipe" class="inline-flex items-center gap-2 px-4 py-2 rounded-lg bg-surface border border-surface-border hover:border-primary text-xs font-mono text-white transition-colors">
                <span>Ver página do PS</span>
                <span aria-hidden="true">{SVG_ARROW_RIGHT}</span>
              </a>
            </div>
          </div>
        </div>
      </div>

    </div>
  </section>
  </main>


  <!-- FOOTER (ZERO EMOJIS, SVGS SEMÂNTICOS) -->
  <footer class="relative px-6 sm:px-10 lg:px-12 border-t border-surface-border bg-surface/50" style="z-index: 10; padding-top: 4.5rem; padding-bottom: 4rem;">
    <div class="max-w-7xl mx-auto">
      <div class="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-12 pb-14 border-b border-surface-border" style="column-gap: 4rem; row-gap: 3rem;">
        
        <div class="lg:col-span-3 space-y-6">
          <img src="assets/logos/logo_inline.png" alt="Trincabotz UFCI-MG" class="h-8 w-auto">
          <p class="text-xs text-titanium-400 font-sans max-w-sm leading-relaxed" data-i18n="footer_desc">
            Equipe de Robótica de Competição do UFCI-MG (antigo CEFET-MG). Vinculada ao NEAC e ao DEMAT. Fundada em 2004.
          </p>
          <div class="pt-2 flex flex-wrap items-center gap-3.5">
            <a href="assets/docs/proposta_parceria_trincabotz_2025.pdf" download class="inline-flex items-center px-3.5 py-2.5 rounded-lg bg-surface-raised border border-surface-border text-xs font-mono text-titanium-200 hover:text-white transition-colors" style="min-height:auto; gap: 0.5rem;">
              <span>Proposta 2025 (PDF)</span>
              <span aria-hidden="true">{SVG_DOWNLOAD}</span>
            </a>
            <a href="assets/docs/midia_kit_trincabotz.pdf" download class="inline-flex items-center px-3.5 py-2.5 rounded-lg bg-surface-raised border border-surface-border text-xs font-mono text-titanium-200 hover:text-white transition-colors" style="min-height:auto; gap: 0.5rem;">
              <span>Mídia Kit (PDF)</span>
              <span aria-hidden="true">{SVG_DOWNLOAD}</span>
            </a>
          </div>
        </div>

        <div class="lg:col-span-2 space-y-5">
          <h2 class="text-xs font-mono uppercase tracking-widest text-titanium-400 whitespace-nowrap" style="white-space: nowrap; word-break: normal; overflow-wrap: normal;" data-i18n="footer_nav_title">Navegação</h2>
          <ul class="space-y-3.5 text-xs font-mono">
            <li><a href="#hero" class="inline-block py-1 text-titanium-300 hover:text-white transition-colors" style="min-height:auto" data-i18n="nav_home">Início</a></li>
            <li><a href="#sobre" class="inline-block py-1 text-titanium-300 hover:text-white transition-colors" style="min-height:auto" data-i18n="nav_about">Sobre Nós</a></li>
            <li><a href="#projetos" class="inline-block py-1 text-titanium-300 hover:text-white transition-colors" style="min-height:auto" data-i18n="nav_projects">Catálogo de Projetos</a></li>
            <li><a href="#acoes" class="inline-block py-1 text-titanium-300 hover:text-white transition-colors" style="min-height:auto" data-i18n="nav_actions">Eventos</a></li>
            <li><a href="#parcerias" class="inline-block py-1 text-titanium-300 hover:text-white transition-colors" style="min-height:auto" data-i18n="nav_partnerships">Parcerias</a></li>
            <li><a href="#equipe" class="inline-block py-1 text-titanium-300 hover:text-white transition-colors" style="min-height:auto" data-i18n="nav_team">PS</a></li>
            <li><a href="#contato" class="inline-block py-1 text-titanium-300 hover:text-white transition-colors" style="min-height:auto" data-i18n="nav_contact">Contato</a></li>
            <li><button type="button" onclick="openA11yModal()" class="footer-inline-btn text-left text-titanium-300 hover:text-white transition-colors" style="min-height:auto" data-i18n="footer_a11y_short">Acessibilidade (WCAG)</button></li>
          </ul>
        </div>

        <div class="lg:col-span-3 space-y-7 min-w-0">
          <div>
            <h2 class="text-xs font-mono uppercase tracking-widest text-titanium-400 mb-5" style="word-break: normal; overflow-wrap: normal;" data-i18n="footer_contact_title">Contato & Localização</h2>
            <div class="space-y-4 text-xs font-mono text-titanium-300">
              <p class="flex items-start min-w-0" style="gap: 0.875rem;"><span class="shrink-0 mt-0.5" aria-hidden="true">{SVG_LOCATION}</span> <a href="https://www.google.com/maps/search/?api=1&query=CEFET-MG+Campus+II+Av.+Amazonas+7675+Nova+Gameleira+Belo+Horizonte+MG" target="_blank" rel="noopener noreferrer" class="min-w-0 flex-1 hover:text-white transition-colors leading-relaxed" style="min-height:auto; justify-content:flex-start; text-align:left; white-space:normal;">Av. Amazonas, 7675 · Campus II, Nova Gameleira, BH - MG</a></p>
              <p class="flex items-center min-w-0" style="gap: 0.875rem;"><span class="shrink-0" aria-hidden="true">{SVG_MAIL}</span> <a href="mailto:equipe@trincabotz.com.br" data-email-tier="geral" onclick="this.href = buildSponsorMailto('geral', currentAppLang)" class="min-w-0 flex-1 hover:text-white transition-colors break-all" style="min-height:auto; justify-content:flex-start; text-align:left;">equipe@trincabotz.com.br</a></p>
              <p class="flex items-center min-w-0" style="gap: 0.875rem;"><span class="shrink-0" aria-hidden="true">{SVG_PHONE}</span> <a href="https://wa.me/5531972642554?text=Ol%C3%A1%20equipe%20Trincabotz%20UFCI-MG!%20Vim%20pelo%20site%20oficial%20e%20gostaria%20de%20conversar%20com%20voc%C3%AAs." data-wpp-link="true" onclick="this.href = buildWhatsappUrl(currentAppLang)" target="_blank" rel="noopener noreferrer" class="min-w-0 flex-1 hover:text-white transition-colors" style="min-height:auto; justify-content:flex-start; text-align:left;">+55 (31) 97264-2554</a></p>
            </div>
          </div>
          <div class="pt-3">
            <h2 class="text-xs font-mono uppercase tracking-widest text-titanium-400 mb-4">Social</h2>
            <div class="flex flex-wrap items-center" style="gap: 0.75rem;">
              <a href="https://www.instagram.com/trincabotz/" target="_blank" rel="noopener noreferrer" aria-label="Instagram @trincabotz" title="Instagram @trincabotz" class="touch-target inline-flex items-center justify-center rounded-xl bg-surface-raised border border-surface-border text-titanium-300 transition-colors" style="width: 42px; height: 42px;">
                <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><rect width="20" height="20" x="2" y="2" rx="5" ry="5"/><path d="M16 11.37A4 4 0 1 1 12.63 8 4 4 0 0 1 16 11.37z"/><line x1="17.5" x2="17.51" y1="6.5" y2="6.5"/></svg>
              </a>
              <a href="https://www.youtube.com/user/trincabotz" target="_blank" rel="noopener noreferrer" aria-label="YouTube Trincabotz" title="YouTube Trincabotz" class="touch-target inline-flex items-center justify-center rounded-xl bg-surface-raised border border-surface-border text-titanium-300 transition-colors" style="width: 42px; height: 42px;">
                <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M2.5 17a24.12 24.12 0 0 1 0-10 2 2 0 0 1 1.4-1.4 49.56 49.56 0 0 1 16.2 0A2 2 0 0 1 21.5 7a24.12 24.12 0 0 1 0 10 2 2 0 0 1-1.4 1.4 49.55 49.55 0 0 1-16.2 0A2 2 0 0 1 2.5 17"/><path d="m10 15 5-3-5-3v6Z"/></svg>
              </a>
              <a href="https://www.linkedin.com/company/trincabotz-cefet-mg/" target="_blank" rel="noopener noreferrer" aria-label="LinkedIn Trincabotz UFCI-MG" title="LinkedIn Trincabotz UFCI-MG" class="touch-target inline-flex items-center justify-center rounded-xl bg-surface-raised border border-surface-border text-titanium-300 transition-colors" style="width: 42px; height: 42px;">
                <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M16 8a6 6 0 0 1 6 6v7h-4v-7a2 2 0 0 0-2-2 2 2 0 0 0-2 2v7h-4v-7a6 6 0 0 1 6-6z"/><rect width="4" height="12" x="2" y="9"/><circle cx="4" cy="4" r="2"/></svg>
              </a>
              <a href="https://www.facebook.com/trincabotzcefetmg/?locale=pt_BR" target="_blank" rel="noopener noreferrer" aria-label="Facebook Trincabotz" title="Facebook Trincabotz" class="touch-target inline-flex items-center justify-center rounded-xl bg-surface-raised border border-surface-border text-titanium-300 transition-colors" style="width: 42px; height: 42px;">
                <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M18 2h-3a5 5 0 0 0-5 5v3H7v4h3v8h4v-8h3l1-4h-4V7a1 1 0 0 1 1-1h3z"/></svg>
              </a>
              <a href="https://events.robocore.net/teams/13" target="_blank" rel="noopener noreferrer" aria-label="RoboCore · Equipe Trincabotz" title="RoboCore · Página Oficial da Equipe" class="touch-target inline-flex items-center justify-center rounded-xl bg-surface-raised border border-surface-border text-titanium-300 transition-colors" style="width: 42px; height: 42px;">
                <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M6 9H4.5a2.5 2.5 0 0 1 0-5H6"/><path d="M18 9h1.5a2.5 2.5 0 0 0 0-5H18"/><path d="M4 22h16"/><path d="M10 14.66V17c0 .55-.47.98-.97 1.21C7.85 18.75 7 20.24 7 22"/><path d="M14 14.66V17c0 .55.47.98.97 1.21C16.15 18.75 17 20.24 17 22"/><path d="M18 2H6v7a6 6 0 0 0 12 0V2Z"/></svg>
              </a>
            </div>
          </div>
        </div>

        <div class="lg:col-span-4 space-y-4">
          <h2 class="text-xs font-mono uppercase tracking-widest text-titanium-400">Localização · Campus II</h2>
          <div class="rounded-xl overflow-hidden border border-surface-border bg-surface-raised" style="height: 220px;">
            <iframe
              src="https://maps.google.com/maps?q=Av.%20Amazonas%2C%207675%20-%20Nova%20Gameleira%2C%20Belo%20Horizonte%20-%20MG&t=&z=16&ie=UTF8&iwloc=&output=embed"
              title="Minimapa UFCI-MG Campus II - Trincabotz"
              loading="lazy"
              referrerpolicy="no-referrer-when-downgrade"
              style="width: 100%; height: 100%; border: 0;"
              allowfullscreen
            ></iframe>
          </div>
        </div>

      </div>

      <div class="pt-10 flex flex-col sm:flex-row items-center justify-between gap-6 text-xs font-mono text-titanium-500">
        <div class="flex flex-wrap items-center justify-center sm:justify-start gap-3">
          <p data-i18n="footer_rights">© 2026 Equipe Trincabotz UFCI-MG. Todos os direitos reservados.</p>
          <span aria-hidden="true" class="hidden sm:inline text-titanium-500">·</span>
          <button type="button" onclick="openLegalModal()" class="footer-inline-btn text-titanium-300 hover:text-white underline underline-offset-4 transition-colors" style="min-height:auto" data-i18n="footer_legal">
            Termos de Uso &amp; Privacidade (LGPD)
          </button>
          <span aria-hidden="true" class="hidden sm:inline text-titanium-500">·</span>
          <button type="button" onclick="openA11yModal()" class="footer-inline-btn text-titanium-300 hover:text-white underline underline-offset-4 transition-colors inline-flex items-center gap-1.5" style="min-height:auto">
            {SVG_ACCESSIBILITY}
            <span data-i18n="footer_a11y">Acessibilidade &amp; Conformidade WCAG 2.2 AA</span>
          </button>
        </div>
        <div class="flex flex-wrap items-center gap-4" style="padding-right: 4.25rem;">
          <span id="footer-active-theme" class="text-xs font-mono text-titanium-500">Tema ativo: Noite</span>
          <span aria-hidden="true" class="hidden sm:inline text-titanium-500">·</span>
          <button type="button" onclick="window.scrollTo({{top:0, behavior:'smooth'}})" class="footer-inline-btn text-titanium-300 hover:text-white transition-colors" style="min-height:auto" data-i18n="footer_back_top">
            Voltar ao Topo
          </button>
        </div>
      </div>
    </div>
  </footer>

  <!-- MOBILE BOTTOM NAVIGATION BAR (5 THUMB-ZONE TABS + MAIS ☰ BOTTOM SHEET) -->
  <nav id="mobile-dock" aria-label="Navegação móvel inferior" class="md:hidden fixed bottom-0 left-0 right-0 z-50 flex items-center justify-around border-t border-surface-border backdrop-blur-md">
    <a href="#hero" class="mobile-dock-item flex-1 text-titanium-400 hover:text-white transition-all active:scale-95" data-section="hero">
      <svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="m3 9 9-7 9 7v11a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2z"/><polyline points="9 22 9 12 15 12 15 22"/></svg>
      <span class="text-[11px] font-mono uppercase tracking-wider" data-i18n="dock_home">Início</span>
    </a>
    <a href="#sobre" class="mobile-dock-item flex-1 text-titanium-400 hover:text-white transition-all active:scale-95" data-section="sobre">
      <svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><circle cx="12" cy="12" r="10"/><path d="M12 16v-4"/><path d="M12 8h.01"/></svg>
      <span class="text-[11px] font-mono uppercase tracking-wider" data-i18n="dock_about">Sobre</span>
    </a>
    <a href="#projetos" class="mobile-dock-item flex-1 text-titanium-400 hover:text-white transition-all active:scale-95" data-section="projetos">
      <svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><rect width="16" height="16" x="4" y="4" rx="2"/><rect width="6" height="6" x="9" y="9"/><path d="M15 2v2"/><path d="M15 20v2"/><path d="M2 15h2"/><path d="M2 9h2"/><path d="M20 15h2"/><path d="M20 9h2"/><path d="M9 2v2"/><path d="M9 20v2"/></svg>
      <span class="text-[11px] font-mono uppercase tracking-wider" data-i18n="dock_robots">Robôs</span>
    </a>
    <a href="#parcerias" class="mobile-dock-item flex-1 text-titanium-400 hover:text-white transition-all active:scale-95" data-section="parcerias">
      <svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="m11 17 2 2a1 1 0 0 0 1.4 0l6.6-6.6a2 2 0 0 0 0-2.8l-4.6-4.6a2 2 0 0 0-2.8 0L7 11.6"/><path d="m3.5 15.5 4 4"/><path d="m2 17 3 3"/><path d="m14 2 2 2"/></svg>
      <span class="text-[11px] font-mono uppercase tracking-wider" data-i18n="dock_support">Apoio</span>
    </a>
    <button id="mobile-dock-more-btn" type="button" onclick="toggleMobileMoreSheet()" aria-expanded="false" aria-controls="mobile-more-sheet" class="mobile-dock-item flex-1 text-titanium-400 hover:text-white transition-all active:scale-95 cursor-pointer" data-section="more">
      <svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><line x1="4" x2="20" y1="6" y2="6"/><line x1="4" x2="20" y1="12" y2="12"/><line x1="4" x2="20" y1="18" y2="18"/></svg>
      <span class="text-[11px] font-mono uppercase tracking-wider">Mais</span>
    </button>
  </nav>

  <!-- MOBILE BOTTOM SHEET ("MAIS ☰") -->
  <div id="mobile-more-sheet" class="md:hidden fixed inset-0 z-50 hidden items-end justify-center bg-black/70 backdrop-blur-sm" role="dialog" aria-modal="true" aria-label="Menu adicional e preferências" onclick="if(event.target===this) closeMobileMoreSheet();">
    <div class="w-full rounded-t-2xl bg-surface border-t border-surface-border p-5 pb-[calc(1.5rem+env(safe-area-inset-bottom,0px))] shadow-2xl max-h-[85dvh] overflow-y-auto">
      <div class="w-12 h-1.5 rounded-full bg-titanium-600 mx-auto mb-4" aria-hidden="true"></div>
      <div class="flex items-center justify-between mb-4 pb-3 border-b border-surface-border">
        <span class="text-xs font-mono font-bold uppercase tracking-widest text-primary">Navegação &amp; Preferências</span>
        <button type="button" onclick="closeMobileMoreSheet()" aria-label="Fechar menu adicional" class="touch-target px-3 py-1.5 rounded-lg bg-surface-raised border border-surface-border text-xs font-mono text-titanium-300 hover:text-white">Fechar</button>
      </div>

      <!-- Quick Links -->
      <div class="grid grid-cols-2 gap-2.5 mb-5">
        <a href="#acoes" onclick="closeMobileMoreSheet()" class="touch-target flex items-center gap-2.5 px-3.5 py-3 rounded-xl bg-surface-raised border border-surface-border text-xs font-mono uppercase tracking-wider text-white">
          <span>Eventos</span>
        </a>
        <a href="#equipe" onclick="closeMobileMoreSheet()" class="touch-target flex items-center gap-2.5 px-3.5 py-3 rounded-xl bg-surface-raised border border-surface-border text-xs font-mono uppercase tracking-wider text-white">
          <span>Seja Membro (PS)</span>
        </a>
        <a href="#contato" onclick="closeMobileMoreSheet()" class="touch-target flex items-center gap-2.5 px-3.5 py-3 rounded-xl bg-surface-raised border border-surface-border text-xs font-mono uppercase tracking-wider text-white">
          <span>Contato</span>
        </a>
        <button type="button" onclick="closeMobileMoreSheet(); openCommandPalette();" class="touch-target flex items-center gap-2 px-3.5 py-3 rounded-xl bg-primary/15 border border-primary/40 text-xs font-mono uppercase tracking-wider text-white text-left">
          <span>Buscar no Site</span>
        </button>
      </div>

      <!-- Language Selector -->
      <div class="mb-4">
        <span class="text-[11px] font-mono uppercase tracking-wider text-titanium-400 block mb-2">Idioma</span>
        <div class="grid grid-cols-3 gap-2">
          <button type="button" onclick="selectAppLang('pt')" class="touch-target py-2 rounded-lg bg-surface-raised border border-surface-border text-xs font-mono text-white">PT-BR</button>
          <button type="button" onclick="selectAppLang('en')" class="touch-target py-2 rounded-lg bg-surface-raised border border-surface-border text-xs font-mono text-white">English</button>
          <button type="button" onclick="selectAppLang('es')" class="touch-target py-2 rounded-lg bg-surface-raised border border-surface-border text-xs font-mono text-white">Español</button>
        </div>
      </div>

      <!-- Theme Selector -->
      <div class="mb-4">
        <span class="text-[11px] font-mono uppercase tracking-wider text-titanium-400 block mb-2">Tema Visual</span>
        <div class="grid grid-cols-3 gap-2">
          <button type="button" onclick="selectAppTheme('dark')" class="touch-target py-2 rounded-lg bg-surface-raised border border-surface-border text-xs font-mono text-white">Noite</button>
          <button type="button" onclick="selectAppTheme('midnight')" class="touch-target py-2 rounded-lg bg-surface-raised border border-surface-border text-xs font-mono text-white">OLED</button>
          <button type="button" onclick="selectAppTheme('light')" class="touch-target py-2 rounded-lg bg-surface-raised border border-surface-border text-xs font-mono text-white">Claro</button>
        </div>
      </div>

      <!-- Accessibility -->
      <button type="button" onclick="closeMobileMoreSheet(); if(typeof window.openA11yModal==='function') window.openA11yModal();" style="background-color: rgba(255,255,255,0.06); color: var(--color-text, #F1F5F9); border: 1px solid var(--color-border, rgba(255,255,255,0.14));" class="touch-target w-full py-3 px-4 rounded-xl text-xs font-mono uppercase tracking-wider flex items-center justify-between">
        <span>Acessibilidade (WCAG 2.2 AA)</span>
        <span aria-hidden="true">↗</span>
      </button>
    </div>
  </div>

  <!-- FLOATING SEARCH ACTION BUTTON (CANTO INFERIOR DIREITO) -->
  <aside aria-label="Atalho de busca global">
    <button
      id="cmd-palette-trigger"
      type="button"
      onclick="openCommandPalette()"
      class="floating-search-btn shadow-2xl active:scale-90 transition-all duration-300 flex items-center justify-center group"
      aria-label="Pesquisa Global e Comandos (Ctrl+K / ⌘K)"
    >
      <svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true" class="transition-transform group-hover:scale-110">
        <circle cx="11" cy="11" r="8"/>
        <path d="m21 21-4.3-4.3"/>
      </svg>
      <span class="floating-search-tooltip font-mono text-[11px] uppercase tracking-wider font-semibold pointer-events-none" aria-hidden="true">
        Buscar <kbd class="ml-1">⌘K</kbd>
      </span>
    </button>
  </aside>

  <!-- ROBOT TEAR-DOWN MODAL (BOTTOM-SHEET NO MOBILE COM SAFE AREA E 85DVH) -->
  <div id="robot-modal" role="dialog" aria-modal="true" aria-labelledby="robot-modal-title" class="fixed inset-0 z-50 hidden items-end sm:items-center justify-center p-0 sm:p-4 bg-background/80 backdrop-blur-xl">
    <div id="robot-modal-dialog" class="modal-animate-in relative w-full max-w-3xl rounded-t-2xl sm:rounded-2xl bg-surface border border-surface-border p-6 sm:p-8 max-h-[85dvh] overflow-y-auto shadow-2xl pb-[calc(1.5rem+env(safe-area-inset-bottom))] animate-bottom-sheet">
      <!-- Tactile drag handle for mobile bottom-sheet (BioPulse Standard) -->
      <div class="sm:hidden w-12 h-1.5 rounded-full bg-titanium-600 mx-auto mb-4" aria-hidden="true"></div>
      <button id="robot-modal-close" type="button" aria-label="Fechar ficha técnica do robô" onclick="closeRobotModal()" class="touch-target absolute top-4 right-4 p-2 rounded-lg bg-surface-raised border border-surface-border text-titanium-400 hover:text-white active:scale-95">
        {SVG_CLOSE}
      </button>
      <div id="robot-modal-content"></div>
    </div>
  </div>

  <!-- COMMAND PALETTE / BUSCA GLOBAL (MENU_AND_SEARCH_SYSTEM_SPEC §3) -->
  <div id="cmd-palette-modal" class="fixed inset-0 z-50 hidden items-center justify-center bg-black/70" role="dialog" aria-modal="true" aria-label="Busca Global e Centro de Comandos">
    <div id="cmd-palette-dialog" class="modal-animate-in rounded-2xl">
      <div class="flex items-center gap-3 px-5 py-3.5 border-b border-white/10 shrink-0">
        <label for="cmd-palette-input" class="sr-only">Buscar seções, robôs, ações ou termos</label>
        <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true" class="text-primary shrink-0"><circle cx="11" cy="11" r="8"/><path d="m21 21-4.3-4.3"/></svg>
        <input
          id="cmd-palette-input"
          type="text"
          autocomplete="off"
          spellcheck="false"
          placeholder="Buscar seções, robôs, ações ou termos... (Ctrl+K)"
          data-i18n-ph="cmd_placeholder"
          class="w-full bg-transparent text-sm sm:text-base font-sans focus:outline-none text-white placeholder:text-titanium-400"
        >
        <button id="cmd-palette-close" type="button" onclick="closeCommandPalette()" class="cmd-kbd hover:text-white transition-colors shrink-0" style="min-height:auto;" aria-label="Fechar busca">
          Esc
        </button>
      </div>
      <div id="cmd-palette-results" class="space-y-5" role="listbox" aria-label="Resultados da busca global"></div>
      <div class="px-5 py-3 border-t border-white/10 flex flex-wrap items-center justify-center gap-6 text-xs font-mono text-titanium-400 shrink-0">
        <span class="inline-flex items-center gap-1.5"><kbd class="cmd-kbd">↑↓</kbd> <span>navegar</span></span>
        <span class="inline-flex items-center gap-1.5"><kbd class="cmd-kbd">↵</kbd> <span>abrir</span></span>
        <span class="inline-flex items-center gap-1.5"><kbd class="cmd-kbd">Esc</kbd> <span>fechar</span></span>
      </div>
    </div>
  </div>

  <!-- MARCO JURÍDICO: TERMOS DE USO, PRIVACIDADE & LGPD (LEGAL_TERMS_PRIVACY_FRAMEWORK) -->
  <div id="legal-modal" class="fixed inset-0 z-50 hidden items-center justify-center p-2 sm:p-6 bg-black/75 backdrop-blur-md" role="dialog" aria-modal="true" aria-labelledby="legal-modal-title">
    <div id="legal-modal-dialog" class="modal-animate-in w-full max-w-5xl rounded-2xl flex flex-col overflow-hidden shadow-2xl" style="max-height: 88dvh;">
      <!-- Header -->
      <div class="legal-no-print flex items-center justify-between gap-3 px-5 py-4 border-b border-white/10 shrink-0">
        <div>
          <span class="text-[10px] font-mono uppercase tracking-widest text-primary block">Marco Jurídico · LGPD &amp; Transparência</span>
          <h2 id="legal-modal-title" class="text-base sm:text-lg font-display font-bold tracking-tight">Termos de Uso, Privacidade e Disclaimers: Trincabotz UFCI-MG</h2>
        </div>
        <div class="flex items-center gap-2 shrink-0">
          <button type="button" aria-label="Imprimir ou salvar Termos e Privacidade em PDF" onclick="printLegalDocument()" class="px-3 py-1.5 rounded-lg border border-surface-border bg-surface-raised text-xs font-mono text-titanium-200 hover:text-white transition-colors inline-flex items-center gap-1.5" style="min-height: 36px;">
            <svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><polyline points="6 9 6 2 18 2 18 9"/><path d="M6 18H4a2 2 0 0 1-2-2v-5a2 2 0 0 1 2-2h16a2 2 0 0 1 2 2v5a2 2 0 0 1-2 2h-2"/><rect width="12" height="8" x="6" y="14"/></svg>
            <span class="hidden sm:inline" data-i18n="legal_print_btn">Imprimir / PDF</span>
          </button>
          <button id="legal-modal-close" type="button" onclick="closeLegalModal()" class="p-2 rounded-lg border border-surface-border bg-surface-raised text-titanium-300 hover:text-white transition-colors" style="min-height: 36px; min-width: 36px;" aria-label="Fechar Termos e Privacidade">
            {SVG_CLOSE}
          </button>
        </div>
      </div>

      <!-- Mobile Quick TOC -->
      <div class="legal-no-print lg:hidden px-4 py-2 border-b border-white/10 flex gap-2 overflow-x-auto shrink-0">
        <a href="#legal-c1" onclick="scrollLegalClause(event, 'legal-c1')" class="shrink-0 px-2.5 py-1 rounded-full bg-white/[0.05] text-[11px] font-mono text-titanium-300 hover:text-white" style="min-height:auto;">1. Serviço</a>
        <a href="#legal-c2" onclick="scrollLegalClause(event, 'legal-c2')" class="shrink-0 px-2.5 py-1 rounded-full bg-white/[0.05] text-[11px] font-mono text-titanium-300 hover:text-white" style="min-height:auto;">2. Não-Oficialidade</a>
        <a href="#legal-c3" onclick="scrollLegalClause(event, 'legal-c3')" class="shrink-0 px-2.5 py-1 rounded-full bg-white/[0.05] text-[11px] font-mono text-titanium-300 hover:text-white" style="min-height:auto;">3. Dados Públicos</a>
        <a href="#legal-c4" onclick="scrollLegalClause(event, 'legal-c4')" class="shrink-0 px-2.5 py-1 rounded-full bg-white/[0.05] text-[11px] font-mono text-titanium-300 hover:text-white" style="min-height:auto;">4. LGPD</a>
        <a href="#legal-c5" onclick="scrollLegalClause(event, 'legal-c5')" class="shrink-0 px-2.5 py-1 rounded-full bg-white/[0.05] text-[11px] font-mono text-titanium-300 hover:text-white" style="min-height:auto;">5. Conteúdo (UGC)</a>
        <a href="#legal-c6" onclick="scrollLegalClause(event, 'legal-c6')" class="shrink-0 px-2.5 py-1 rounded-full bg-white/[0.05] text-[11px] font-mono text-titanium-300 hover:text-white" style="min-height:auto;">6. Direitos Autorais</a>
        <a href="#legal-c7" onclick="scrollLegalClause(event, 'legal-c7')" class="shrink-0 px-2.5 py-1 rounded-full bg-white/[0.05] text-[11px] font-mono text-titanium-300 hover:text-white" style="min-height:auto;">7. Limitação</a>
        <a href="#legal-c8" onclick="scrollLegalClause(event, 'legal-c8')" class="shrink-0 px-2.5 py-1 rounded-full bg-white/[0.05] text-[11px] font-mono text-titanium-300 hover:text-white" style="min-height:auto;">8. Foro &amp; DPO</a>
      </div>

      <!-- Body: Sticky Sidebar + Scrollable Content -->
      <div class="flex flex-1 min-h-0">
        <aside class="legal-no-print hidden lg:block w-64 shrink-0 border-r border-white/10 p-4 overflow-y-auto" aria-label="Sumário Jurídico">
          <p class="text-[10px] font-mono uppercase tracking-widest text-titanium-400 mb-3 px-2">Sumário das Cláusulas</p>
          <nav aria-label="Sumário das cláusulas jurídicas" class="space-y-1">
            <a href="#legal-c1" onclick="scrollLegalClause(event, 'legal-c1')" class="legal-toc-link is-active" data-legal-toc="legal-c1">1. Natureza do Serviço e Segurança</a>
            <a href="#legal-c2" onclick="scrollLegalClause(event, 'legal-c2')" class="legal-toc-link" data-legal-toc="legal-c2">2. Disclaimer Institucional</a>
            <a href="#legal-c3" onclick="scrollLegalClause(event, 'legal-c3')" class="legal-toc-link" data-legal-toc="legal-c3">3. Dados Públicos (LAI)</a>
            <a href="#legal-c4" onclick="scrollLegalClause(event, 'legal-c4')" class="legal-toc-link" data-legal-toc="legal-c4">4. Privacidade &amp; LGPD</a>
            <a href="#legal-c5" onclick="scrollLegalClause(event, 'legal-c5')" class="legal-toc-link" data-legal-toc="legal-c5">5. Conteúdo &amp; Notice and Take Down</a>
            <a href="#legal-c6" onclick="scrollLegalClause(event, 'legal-c6')" class="legal-toc-link" data-legal-toc="legal-c6">6. Direitos Autorais &amp; Marcas</a>
            <a href="#legal-c7" onclick="scrollLegalClause(event, 'legal-c7')" class="legal-toc-link" data-legal-toc="legal-c7">7. Responsabilidade &amp; Disponibilidade</a>
            <a href="#legal-c8" onclick="scrollLegalClause(event, 'legal-c8')" class="legal-toc-link" data-legal-toc="legal-c8">8. Legislação, Foro e Contato DPO</a>
          </nav>
        </aside>

        <div id="legal-scroll-body" class="flex-1 overflow-y-auto p-5 sm:p-8 space-y-8 text-sm leading-relaxed text-titanium-200">
          <div class="pb-4 border-b border-white/10">
            <p class="text-xs font-mono text-titanium-400">Versão Vigente: 2026.1 · Última atualização: Novembro de 2026 · Documento regido pela legislação brasileira.</p>
            <p class="mt-2 text-titanium-300">Este documento apresenta, com transparência ativa e boa-fé objetiva (Art. 422 do Código Civil), as condições de uso do portal institucional da equipe estudantil de robótica competitiva <strong>Trincabotz UFCI-MG (antigo CEFET-MG)</strong> e suas práticas de proteção de dados pessoais em conformidade com a <strong>LGPD (Lei nº 13.709/2018)</strong>.</p>
          </div>

          <section id="legal-c1" class="legal-clause space-y-2 scroll-mt-4">
            <h3 class="text-base font-display font-bold text-white">Cláusula 1: Natureza do Serviço e Segurança da Infraestrutura</h3>
            <p>Este portal constitui uma plataforma web informativa e institucional mantida pela equipe estudantil <strong>Trincabotz</strong>, vinculada ao projeto de extensão e competição tecnológica no Campus II da UFCI-MG (antigo CEFET-MG).</p>
            <p>A infraestrutura emprega boas práticas de segurança da informação, incluindo entrega estática com criptografia em trânsito via <strong>HTTPS/TLS</strong>, minimização de scripts externos e ausência de coleta automatizada de credenciais ou dados bancários.</p>
          </section>

          <section id="legal-c2" class="legal-clause space-y-2 scroll-mt-4">
            <h3 class="text-base font-display font-bold text-white">Cláusula 2: Disclaimer de Não-Oficialidade e Isenção Institucional</h3>
            <p>Embora a equipe atue no ambiente acadêmico da UFCI-MG (antigo CEFET-MG) (NEAC / DEMAT, Campus II), este website é mantido de forma autônoma pelos membros e pela Capitania do Trincabotz. <strong>Ele não é órgão administrativo, filial, preposto ou portal oficial da autarquia UFCI-MG</strong>, nem substitui os sistemas acadêmicos oficiais (como SIGAA ou portais institucionais).</p>
            <p>Eventuais informações sobre processos seletivos, calendários ou editais devem ser confirmadas nos comunicados oficiais publicados pela equipe e nos canais formais da instituição, prevalecendo sempre os documentos oficiais com fé pública em caso de divergência.</p>
          </section>

          <section id="legal-c3" class="legal-clause space-y-2 scroll-mt-4">
            <h3 class="text-base font-display font-bold text-white">Cláusula 3: Uso de Dados Públicos (Lei nº 12.527/2011)</h3>
            <p>Dados institucionais de acesso público: como endereço do campus, departamentos acadêmicos (NEAC/DEMAT), resultados históricos de torneios públicos (RoboCore Experience, Winter Challenge, Technoxian) e categorias oficiais de competição: são exibidos em consonância com a <strong>Lei de Acesso à Informação (Lei nº 12.527/2011)</strong> e o princípio constitucional da publicidade (Art. 37 da CF/88).</p>
          </section>

          <section id="legal-c4" class="legal-clause space-y-3 scroll-mt-4">
            <h3 class="text-base font-display font-bold text-white">Cláusula 4: Proteção de Dados Pessoais (LGPD) e Ciclo de Vida</h3>
            <p>Adotamos o princípio da <strong>minimização de dados</strong> e prioridade de armazenamento local (<em>Local-First Priority</em>):</p>
            <div class="overflow-x-auto">
              <table class="legal-table">
                <thead>
                  <tr>
                    <th>Dado / Recurso</th>
                    <th>Finalidade</th>
                    <th>Base Legal (LGPD)</th>
                    <th>Retenção e Descarte</th>
                  </tr>
                </thead>
                <tbody>
                  <tr>
                    <td>Preferências de interface e acessibilidade (<code>tb_theme</code>, <code>tb_lang</code>, <code>tb_a11y_prefs</code>)</td>
                    <td>Manter tema visual, idioma e ajustes assistivos escolhidos no navegador</td>
                    <td>Legítimo interesse / Consentimento (Art. 7º, I e IX)</td>
                    <td>Armazenamento estritamente local (<code>localStorage</code>); nunca trafega para servidores; removível ao limpar dados do navegador.</td>
                  </tr>
                  <tr>
                    <td>Contato voluntário (E-mail / WhatsApp)</td>
                    <td>Atendimento a propostas de patrocínio, visitas técnicas e dúvidas do Processo Seletivo</td>
                    <td>Consentimento e procedimentos preliminares (Art. 7º, I e V)</td>
                    <td>Mantido apenas pelo tempo necessário ao atendimento ou excluído mediante solicitação do titular (Art. 18 da LGPD).</td>
                  </tr>
                  <tr>
                    <td>Minimapa incorporado (Google Maps)</td>
                    <td>Exibir localização do Campus II no rodapé</td>
                    <td>Execução funcional sob demanda (<code>loading="lazy"</code>)</td>
                    <td>Sujeito às políticas de privacidade do provedor Google quando carregado pelo navegador.</td>
                  </tr>
                </tbody>
              </table>
            </div>
          </section>

          <section id="legal-c5" class="legal-clause space-y-2 scroll-mt-4">
            <h3 class="text-base font-display font-bold text-white">Cláusula 5: Conteúdo de Terceiros e Notice and Take Down (Lei nº 12.965/2014)</h3>
            <p>Em conformidade com o <strong>Marco Civil da Internet (Lei nº 12.965/2014, Art. 19)</strong>, caso qualquer usuário, patrocinador ou terceiro identifique conteúdo, imagem ou menção que entenda inadequada ou em desacordo com autorização prévia, disponibilizamos canal célere de notificação e retirada (<em>Notice and Take Down</em>) através do e-mail <strong>equipe@trincabotz.com.br</strong>.</p>
          </section>

          <section id="legal-c6" class="legal-clause space-y-2 scroll-mt-4">
            <h3 class="text-base font-display font-bold text-white">Cláusula 6: Direitos Autorais e Propriedade Intelectual (Lei nº 9.610/1998)</h3>
            <p>Os textos originais, especificações técnicas dos robôs do Trincabotz, fotografias de oficina/arena e identidade visual da equipe são protegidos pela <strong>Lei de Direitos Autorais (Lei nº 9.610/1998)</strong>. Logotipos de parceiros, patrocinadores e instituições exibidos neste portal pertencem aos seus respectivos titulares e são utilizados estritamente para reconhecimento institucional e divulgação de apoio técnico-científico.</p>
          </section>

          <section id="legal-c7" class="legal-clause space-y-2 scroll-mt-4">
            <h3 class="text-base font-display font-bold text-white">Cláusula 7: Limitação de Responsabilidade e Disponibilidade</h3>
            <p>Este portal é fornecido no estado em que se encontra (<em>as is</em>), sem garantia de disponibilidade ininterrupta. Fichas técnicas de robôs (massas, ligas, armamentos) e métricas históricas têm caráter informativo e podem ser atualizadas continuamente conforme a evolução dos projetos de engenharia da equipe.</p>
          </section>

          <section id="legal-c8" class="legal-clause space-y-2 scroll-mt-4 pb-4">
            <h3 class="text-base font-display font-bold text-white">Cláusula 8: Legislação Aplicável, Eleição de Foro e Canal DPO</h3>
            <p>Estes Termos são regidos exclusivamente pelas leis da <strong>República Federativa do Brasil</strong>. Fica eleito o foro da Comarca de <strong>Belo Horizonte: Minas Gerais</strong> para dirimir eventuais controvérsias.</p>
            <p><strong>Canal direto com a Capitania / Encarregado pelo Tratamento de Dados (DPO):</strong> <a href="mailto:equipe@trincabotz.com.br" class="text-primary underline">equipe@trincabotz.com.br</a> · WhatsApp oficial: +55 (31) 97264-2554.</p>
          </section>
        </div>
      </div>
    </div>
  </div>

  <!-- DECLARAÇÃO DE ACESSIBILIDADE & CONFORMIDADE WCAG 2.2 NÍVEL AA + PREFERÊNCIAS ASSISTIVAS -->
  <div id="a11y-modal" class="fixed inset-0 z-50 hidden items-center justify-center p-2 sm:p-6 bg-black/75 backdrop-blur-md" role="dialog" aria-modal="true" aria-labelledby="a11y-modal-title">
    <div id="a11y-modal-dialog" class="modal-animate-in w-full max-w-5xl rounded-2xl flex flex-col overflow-hidden shadow-2xl" style="max-height: 88dvh;">
      <!-- Header -->
      <div class="a11y-no-print flex items-center justify-between gap-3 px-5 py-4 border-b border-surface-border shrink-0">
        <div>
          <span class="text-[10px] font-mono uppercase tracking-widest text-primary block">Inclusão Digital · W3C WCAG 2.2 Nível AA · LBI &amp; eMAG</span>
          <h2 id="a11y-modal-title" class="text-base sm:text-lg font-display font-bold tracking-tight text-white">Acessibilidade Digital &amp; Conformidade WCAG 2.2 AA: Trincabotz UFCI-MG</h2>
        </div>
        <div class="flex items-center gap-2 shrink-0">
          <button type="button" aria-label="Imprimir ou salvar Declaração de Acessibilidade em PDF" onclick="printA11yDocument()" class="px-3 py-1.5 rounded-lg border border-surface-border bg-surface-raised text-xs font-mono text-titanium-200 hover:text-white transition-colors inline-flex items-center gap-1.5" style="min-height: 36px;">
            <svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><polyline points="6 9 6 2 18 2 18 9"/><path d="M6 18H4a2 2 0 0 1-2-2v-5a2 2 0 0 1 2-2h16a2 2 0 0 1 2 2v5a2 2 0 0 1-2 2h-2"/><rect width="12" height="8" x="6" y="14"/></svg>
            <span class="hidden sm:inline" data-i18n="legal_print_btn">Imprimir / PDF</span>
          </button>
          <button id="a11y-modal-close" type="button" onclick="closeA11yModal()" class="p-2 rounded-lg border border-surface-border bg-surface-raised text-titanium-300 hover:text-white transition-colors" style="min-height: 36px; min-width: 36px;" aria-label="Fechar painel de acessibilidade">
            {SVG_CLOSE}
          </button>
        </div>
      </div>

      <!-- Body: Sticky Sidebar + Scrollable Content -->
      <div class="flex flex-1 min-h-0">
        <aside class="a11y-no-print hidden lg:block w-64 shrink-0 border-r border-surface-border p-4 overflow-y-auto" aria-label="Navegação da Declaração de Acessibilidade">
          <p class="text-[10px] font-mono uppercase tracking-widest text-titanium-400 mb-3 px-2">Sumário de Acessibilidade</p>
          <nav aria-label="Sumário de acessibilidade" class="space-y-1">
            <a href="#a11y-s1" onclick="scrollA11ySection(event, 'a11y-s1')" class="legal-toc-link is-active" data-a11y-toc="a11y-s1">1. Preferências Assistivas</a>
            <a href="#a11y-s2" onclick="scrollA11ySection(event, 'a11y-s2')" class="legal-toc-link" data-a11y-toc="a11y-s2">2. Status de Conformidade WCAG</a>
            <a href="#a11y-s3" onclick="scrollA11ySection(event, 'a11y-s3')" class="legal-toc-link" data-a11y-toc="a11y-s3">3. Matriz Técnica (POUR)</a>
            <a href="#a11y-s4" onclick="scrollA11ySection(event, 'a11y-s4')" class="legal-toc-link" data-a11y-toc="a11y-s4">4. Atalhos de Teclado</a>
            <a href="#a11y-s5" onclick="scrollA11ySection(event, 'a11y-s5')" class="legal-toc-link" data-a11y-toc="a11y-s5">5. Auditoria &amp; Testes</a>
            <a href="#a11y-s6" onclick="scrollA11ySection(event, 'a11y-s6')" class="legal-toc-link" data-a11y-toc="a11y-s6">6. Canal de Suporte &amp; Feedback</a>
          </nav>
        </aside>

        <div id="a11y-scroll-body" class="flex-1 overflow-y-auto p-5 sm:p-8 space-y-8 text-sm leading-relaxed text-titanium-200">
          <!-- Intro & Normative Badge -->
          <div class="pb-5 border-b border-surface-border">
            <div class="flex flex-wrap items-center justify-between gap-3 mb-2">
              <span class="text-xs font-mono text-titanium-400">Padrão Técnico: W3C WCAG 2.2 Nível AA · LBI (Lei nº 13.146/2015, Art. 63) · eMAG 3.1</span>
              <span class="text-xs font-mono font-bold text-emerald-400 uppercase tracking-wider">Conformidade Verificada: AA (0 Violações)</span>
            </div>
            <p class="text-titanium-300">
              O <strong>Trincabotz UFCI-MG (antigo CEFET-MG)</strong> adota acessibilidade digital como requisito de engenharia. Este portal foi projetado e auditado para garantir autonomia de navegação por leitores de tela, teclado exclusivo, ampliação tipográfica, redução de movimento vestibular e contraste cromático aferido nos três temas visuais (<em>Noite</em>, <em>Meia-noite OLED</em> e <em>Claro</em>).
            </p>
          </div>

          <!-- Section 1: Interactive Assistive Preferences (Clean rows, zero nested cards) -->
          <section id="a11y-s1" class="a11y-section a11y-no-print space-y-4 scroll-mt-4">
            <div class="flex items-center justify-between gap-4">
              <h3 class="text-base font-display font-bold text-white">1. Preferências Assistivas deste Dispositivo</h3>
              <button type="button" onclick="resetA11yPrefs()" class="footer-inline-btn text-xs font-mono text-titanium-400 hover:text-white underline underline-offset-4" style="min-height:auto;">
                Restaurar padrão
              </button>
            </div>
            <p class="text-xs text-titanium-400">
              Os ajustes abaixo são aplicados instantaneamente e armazenados apenas localmente no seu navegador (<code>localStorage</code>), sem rastreamento externo.
            </p>

            <div class="divide-y divide-surface-border border-t border-b border-surface-border">
              <div class="flex items-center justify-between" style="padding: 1.1rem 0; gap: 1.5rem;">
                <div>
                  <div id="lbl-a11y-motion" class="font-display font-bold text-sm text-white" style="margin-bottom: 0.25rem;">Reduzir Animações e Movimento</div>
                  <p class="text-xs text-titanium-400">Pausa a malha reativa de fundo, efeitos de texto rotativo, esteira de apoiadores, vídeo automático e rotação 3D contínua (WCAG 2.2.2 / 2.3.3).</p>
                </div>
                <button type="button" id="a11y-switch-motion" role="switch" aria-checked="false" aria-labelledby="lbl-a11y-motion" onclick="toggleA11yPref('reducedMotion')" class="a11y-pref-switch">
                  <span class="a11y-pref-switch-thumb"></span>
                </button>
              </div>

              <div class="flex items-center justify-between" style="padding: 1.1rem 0; gap: 1.5rem;">
                <div>
                  <div id="lbl-a11y-contrast" class="font-display font-bold text-sm text-white" style="margin-bottom: 0.25rem;">Alto Contraste Reforçado (Nível AAA)</div>
                  <p class="text-xs text-titanium-400">Eleva o contraste entre textos, controles e divisores acima de 7:1 em qualquer tema selecionado (WCAG 1.4.6 / 1.4.11).</p>
                </div>
                <button type="button" id="a11y-switch-contrast" role="switch" aria-checked="false" aria-labelledby="lbl-a11y-contrast" onclick="toggleA11yPref('highContrast')" class="a11y-pref-switch">
                  <span class="a11y-pref-switch-thumb"></span>
                </button>
              </div>

              <div class="flex items-center justify-between" style="padding: 1.1rem 0; gap: 1.5rem;">
                <div>
                  <div id="lbl-a11y-text" class="font-display font-bold text-sm text-white" style="margin-bottom: 0.25rem;">Tipografia Ampliada (112,5%)</div>
                  <p class="text-xs text-titanium-400">Amplia proporcionalmente toda a escala tipográfica e áreas de leitura mantendo refluxo responsivo sem corte horizontal (WCAG 1.4.4 / 1.4.10).</p>
                </div>
                <button type="button" id="a11y-switch-text" role="switch" aria-checked="false" aria-labelledby="lbl-a11y-text" onclick="toggleA11yPref('largeText')" class="a11y-pref-switch">
                  <span class="a11y-pref-switch-thumb"></span>
                </button>
              </div>
            </div>
          </section>

          <!-- Section 2: Conformance Status -->
          <section id="a11y-s2" class="a11y-section space-y-2 scroll-mt-4">
            <h3 class="text-base font-display font-bold text-white">2. Declaração de Conformidade Normativa</h3>
            <p>
              Este portal encontra-se em <strong>plena conformidade com as Diretrizes de Acessibilidade para Conteúdo Web (WCAG) 2.2 em Nível AA</strong> do W3C/WAI (contemplando integralmente os critérios Nível A e AA das versões 2.0, 2.1 e 2.2), bem como com o <strong>Art. 63 da Lei Brasileira de Inclusão (Lei nº 13.146/2015)</strong>, a norma técnica <strong>ABNT NBR 17060</strong> e as recomendações do <strong>eMAG 3.1</strong>.
            </p>
          </section>

          <!-- Section 3: POUR Matrix -->
          <section id="a11y-s3" class="a11y-section space-y-3 scroll-mt-4">
            <h3 class="text-base font-display font-bold text-white">3. Matriz Técnica pelos Quatro Princípios da WCAG 2.2</h3>
            <div class="overflow-x-auto">
              <table class="legal-table">
                <thead>
                  <tr>
                    <th>Princípio WCAG</th>
                    <th>Critérios Atendidos</th>
                    <th>Implementações no Portal Trincabotz</th>
                  </tr>
                </thead>
                <tbody>
                  <tr>
                    <td><strong>1. Perceptível</strong></td>
                    <td>1.1.1, 1.3.1, 1.4.3, 1.4.4, 1.4.10, 1.4.11, 1.4.12</td>
                    <td>Textos alternativos sem redundância; landmarks semânticos (<code>header</code>, <code>nav</code>, <code>main</code>, <code>aside</code>, <code>footer</code>); hierarquia estrita <code>h1-h4</code> por vista; contraste mínimo aferido <code>≥ 4,5:1</code> nos temas Noite, OLED e Claro (e modo opcional AAA <code>≥ 7:1</code>); refluxo responsivo até 320px.</td>
                  </tr>
                  <tr>
                    <td><strong>2. Operável</strong></td>
                    <td>2.1.1, 2.1.2, 2.2.2, 2.3.1, 2.4.1, 2.4.3, 2.4.7, 2.5.8</td>
                    <td>Link de salto rápido (<em>Pular para o conteúdo principal</em>); operação 100% via teclado em cards de robôs, gráfico evolutivo SVG, visualizador 3D e modais (com retenção cíclica de foco e restauração ao fechar); alvos de toque mínimos de <code>44×44 px</code>; suporte nativo a <code>prefers-reduced-motion</code>.</td>
                  </tr>
                  <tr>
                    <td><strong>3. Compreensível</strong></td>
                    <td>3.1.1, 3.2.1, 3.2.2, 3.3.1, 3.3.2</td>
                    <td>Atributo <code>lang</code> atualizado dinamicamente (<code>pt-BR</code>, <code>en</code>, <code>es</code>); rótulos programáticos explícitos (<code>&lt;label for&gt;</code>) em 100% dos campos de busca e formulários; confirmação de envio anunciada em tempo real.</td>
                  </tr>
                  <tr>
                    <td><strong>4. Robusto</strong></td>
                    <td>4.1.2, 4.1.3</td>
                    <td>Semântica WAI-ARIA 1.2 validada (<code>role="dialog"</code>, <code>aria-modal="true"</code>, <code>aria-current="page"</code>, <code>role="switch"</code>, <code>aria-selected</code>, <code>aria-expanded</code>) e anunciador global <code>aria-live="polite"</code> para transições SPA e filtros.</td>
                  </tr>
                </tbody>
              </table>
            </div>
          </section>

          <!-- Section 4: Keyboard Shortcuts -->
          <section id="a11y-s4" class="a11y-section space-y-3 scroll-mt-4">
            <h3 class="text-base font-display font-bold text-white">4. Atalhos Globais de Teclado</h3>
            <div class="overflow-x-auto">
              <table class="legal-table">
                <thead>
                  <tr>
                    <th>Atalho</th>
                    <th>Ação Executada</th>
                  </tr>
                </thead>
                <tbody>
                  <tr>
                    <td><code>Tab</code> / <code>Shift + Tab</code></td>
                    <td>Navega sequencialmente entre links, botões, cards de robôs, pontos anuais do gráfico SVG e controles de formulário (exibe o salto para <code>#main-content</code> no primeiro <code>Tab</code>).</td>
                  </tr>
                  <tr>
                    <td><code>Ctrl + K</code> / <code>⌘K</code> ou <code>/</code></td>
                    <td>Abre a Busca Global e Centro de Comandos para saltar instantaneamente a qualquer seção, robô ou ação.</td>
                  </tr>
                  <tr>
                    <td><code>Alt + A</code></td>
                    <td>Abre diretamente este painel de Acessibilidade &amp; Conformidade WCAG 2.2 AA a partir de qualquer página.</td>
                  </tr>
                  <tr>
                    <td><code>Enter</code> ou <code>Espaço</code></td>
                    <td>Aciona botões, alterna chaves assistivas, seleciona temporadas no gráfico de troféus e abre fichas técnicas de robôs.</td>
                  </tr>
                  <tr>
                    <td><code>←</code> / <code>→</code> e <code>Esc</code></td>
                    <td>Navega entre fotos na galeria técnica do robô e fecha qualquer janela modal restaurando o foco original.</td>
                  </tr>
                </tbody>
              </table>
            </div>
          </section>

          <!-- Section 5: Audit Methodology -->
          <section id="a11y-s5" class="a11y-section space-y-2 scroll-mt-4">
            <h3 class="text-base font-display font-bold text-white">5. Metodologia de Auditoria e Testes</h3>
            <p>
              A conformidade técnica deste portal é verificada por bateria automatizada de <strong>60 varreduras completas com axe-core 4.10.2</strong> (pacotes normativos <code>wcag2a</code>, <code>wcag2aa</code>, <code>wcag21a</code>, <code>wcag21aa</code>, <code>wcag22aa</code> e <code>best-practice</code>: 60 regras aprovadas e <strong>0 violações</strong>) combinada a <strong>8 testes funcionais comportamentais</strong> sobre motor Chromium real (Playwright) em viewports Desktop (<code>1400×920</code>), Mobile (<code>390×844</code>) e Refluxo Extremo (<code>320×640</code>), cobrindo todas as 7 rotas SPA, o Visualizador 3D WebGL, os 4 diálogos modais e os modos assistivos nos temas Noite, Meia-noite (OLED) e Claro.
            </p>
            <p class="text-xs font-mono text-titanium-400">
              Nota sobre conteúdo de terceiros: mapas interativos incorporados sob demanda via Google Maps (<code>&lt;iframe title="..."&gt;</code>) possuem rotulagem acessível no contêiner, mas seus controles internos dependem do provedor externo; por isso disponibilizamos sempre o endereço completo em texto puro e link direto alternativo.
            </p>
          </section>

          <!-- Section 6: Feedback & Contact -->
          <section id="a11y-s6" class="a11y-section space-y-2 scroll-mt-4 pb-4">
            <h3 class="text-base font-display font-bold text-white">6. Canal de Atendimento e Relato de Barreiras</h3>
            <p>
              Caso encontre qualquer barreira de acesso, incompatibilidade com tecnologia assistiva ou necessite de documentos técnicos e propostas de parceria em formato acessível alternativo, entre em contato diretamente com a Capitania do Trincabotz:
            </p>
            <p>
              <strong>E-mail institucional:</strong> <a href="mailto:equipe@trincabotz.com.br?subject=%5BAcessibilidade%20Digital%5D%20Portal%20Trincabotz%20UFCI-MG" class="text-primary underline">equipe@trincabotz.com.br</a> · <strong>WhatsApp oficial:</strong> +55 (31) 97264-2554.
            </p>
          </section>
        </div>
      </div>
    </div>
  </div>

  <script>
    // ROBOT MODAL & FILTERING DATA
    {robot_data_js_str}
    {event_data_js_str}
    {evolution_series_js_str}

    (function initTrincaEvolutionChart() {{
      const svgEl = document.getElementById('trinca-evolution-svg');
      const inspectorEl = document.getElementById('trinca-evo-year-inspector');
      const progressFill = document.getElementById('trinca-evo-progress-fill');
      const mainTitle = document.getElementById('trinca-evo-main-title');
      const subtitle = document.getElementById('trinca-evo-subtitle');
      if (!svgEl || !inspectorEl || typeof TRINCA_EVOLUTION_SERIES === 'undefined') return;

      const ns = 'http://www.w3.org/2000/svg';
      let currentMetric = 'cumTrophies';
      let selectedYear = 2025;

      const METRIC_CONFIG = {{
        cumTrophies: {{
          title: 'EVOLUÇÃO NO NÚMERO DE TROFÉUS',
          sub: 'Trajetória acumulada de 94 troféus oficiais documentados (RoboCore, CoRA UFMG, FINIT, Summit SC, Copa Turing, Salão de Robótica, IWCA, RoboGames EUA, Techfest e TechnoXian Índia).',
          ticks: [0, 25, 50, 75, 100],
          maxVal: 100,
          formatAxis: v => String(v),
          formatPoint: p => p.intlPodiumsYear > 0 ? `${{p.cumTrophies}} ★` : String(p.cumTrophies),
          filter: () => true
        }},
        trophiesYear: {{
          title: 'TROFÉUS CONQUISTADOS POR TEMPORADA',
          sub: 'Quantidade de troféus oficiais conquistados em cada ano em todas as competições (recordes: 18 em 2017, 17 em 2018, 14 em 2022 e 12 em 2023).',
          ticks: [0, 5, 10, 15, 20],
          maxVal: 20,
          formatAxis: v => String(v),
          formatPoint: p => p.intlPodiumsYear > 0 ? `${{p.trophiesYear}} ★` : String(p.trophiesYear),
          filter: () => true
        }},
        rcScoreTotal: {{
          title: 'EVOLUÇÃO DA PONTUAÇÃO GERAL ROBOCORE',
          sub: 'Soma oficial de pontos Elo dos robôs ranqueados da equipe no RoboCore History Ranking (iniciado em 2014, atingindo 59.913 pts).',
          ticks: [0, 15000, 30000, 45000, 62000],
          maxVal: 62000,
          formatAxis: v => v === 0 ? '0' : `${{Math.round(v / 1000)}}k`,
          formatPoint: p => `${{(p.rcScoreTotal / 1000).toFixed(1).replace('.', ',')}}k`,
          filter: p => p.year >= 2014
        }},
        eventsCount: {{
          title: 'COMPETIÇÕES DISPUTADAS POR ANO',
          sub: 'Número de torneios oficiais em que o Trincabotz competiu por temporada (62 participações documentadas no Brasil, EUA e Índia).',
          ticks: [0, 2, 4, 6, 8, 10],
          maxVal: 10,
          formatAxis: v => String(v),
          formatPoint: p => p.hasIntlEvent ? `${{p.eventsCount}} ★` : String(p.eventsCount),
          filter: () => true
        }}
      }};

      function createSvgNode(tag, attrs, text) {{
        const el = document.createElementNS(ns, tag);
        for (const [k, v] of Object.entries(attrs)) el.setAttribute(k, String(v));
        if (text != null) el.textContent = text;
        return el;
      }}

      function renderInspector(point, idx, totalPoints) {{
        selectedYear = point.year;
        if (progressFill && totalPoints > 0) {{
          const pct = Math.max(8, Math.round(((idx + 1) / totalPoints) * 100));
          progressFill.style.width = `${{pct}}%`;
        }}

        document.querySelectorAll('.trinca-evo-point').forEach(el => {{
          const isSel = Number(el.getAttribute('data-year')) === point.year;
          if (isSel) el.classList.add('is-selected');
          else el.classList.remove('is-selected');
        }});

        const rcScoreStr = point.rcScoreTotal > 0
          ? `${{point.rcScoreTotal.toLocaleString('pt-BR', {{ minimumFractionDigits: 1, maximumFractionDigits: 1 }})}} pts`
          : 'Pré-Ranking Elo (2014)';
        const rcSubStr = point.rcRankedRobots > 0
          ? `${{point.rcRankedRobots}} robôs ranqueados · Pico: ${{point.rcScoreTop.toLocaleString('pt-BR', {{ minimumFractionDigits: 1, maximumFractionDigits: 1 }})}} pts`
          : 'Registro histórico de pódios RoboCore';
        const fightsStr = point.rcFightsYear > 0
          ? `${{point.rcFightsYear}} lutas ranqueadas (${{point.rcWinsYear}}V / ${{point.rcLossesYear}}D)`
          : `${{point.eventsCount}} ${{point.eventsCount === 1 ? 'torneio oficial' : 'torneios oficiais'}} no ano`;

        const intlBadge = point.intlPodiumsYear > 0
          ? `<span class="text-[10px] font-mono font-bold text-primary uppercase tracking-wider">★ ${{point.intlPodiumsYear}} ${{point.intlPodiumsYear === 1 ? 'Pódio Internacional' : 'Pódios Internacionais'}}</span>`
          : (point.hasIntlEvent ? `<span class="text-[10px] font-mono text-titanium-300 uppercase tracking-wider">★ Participação Internacional</span>` : '');

        const podiumsHtml = point.podiums && point.podiums.length > 0
          ? `
            <div class="mt-6 pt-5 border-t border-surface-border">
              <div class="text-[10px] font-mono font-bold uppercase tracking-[0.18em] text-titanium-400 mb-3">
                TROFÉUS CONQUISTADOS EM ${{point.year}} (${{point.podiums.length}})
              </div>
              <div class="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-3 text-xs" style="column-gap: 2.25rem; row-gap: 1rem;">
                ${{point.podiums.map(pod => {{
                  const medalLabel = pod.pos === 1 ? '1º Ouro' : pod.pos === 2 ? '2º Prata' : pod.pos === 3 ? '3º Bronze' : 'Prêmio Especial';
                  const medalColor = pod.pos === 1 ? 'text-amber-300' : pod.pos === 2 ? 'text-titanium-200' : pod.pos === 3 ? 'text-amber-500' : 'text-primary';
                  const intlTag = pod.intl ? '<span class="ml-1.5 text-[9px] font-mono font-bold text-primary uppercase">★ INTL</span>' : '';
                  return `
                    <div class="flex items-baseline justify-between gap-2 pb-1">
                      <div class="min-w-0">
                        <span class="font-mono font-bold ${{medalColor}} mr-1.5">${{medalLabel}}</span>
                        <strong class="text-white font-semibold">${{pod.robot}}</strong>${{intlTag}}
                        <span class="block text-[11px] font-sans text-titanium-400 truncate mt-0.5">${{pod.cat}}</span>
                      </div>
                      <span class="text-[10px] font-mono text-titanium-400 shrink-0">${{pod.event}}</span>
                    </div>
                  `;
                }}).join('')}}
              </div>
            </div>
          `
          : `
            <div class="mt-5 pt-4 border-t border-surface-border text-xs font-sans text-titanium-400">
              Temporada de desenvolvimento e disputa em <strong class="text-white font-semibold">${{point.events.join(', ')}}</strong> (${{point.cumTrophies}} troféus acumulados até ${{point.year}}).
            </div>
          `;

        inspectorEl.innerHTML = `
          <div class="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4" style="column-gap: 2.25rem; row-gap: 1.5rem;">
            <div>
              <div class="flex flex-wrap items-center mb-1.5" style="gap: 0.75rem;">
                <span class="text-[10px] font-mono uppercase tracking-widest text-titanium-400">Temporada Selecionada</span>
                ${{intlBadge}}
              </div>
              <div class="font-display font-black text-3xl text-white tracking-tight">${{point.year}}</div>
              <div class="text-xs font-sans text-titanium-300 mt-1 leading-relaxed">
                <strong class="text-white font-semibold">${{point.eventsCount}} ${{point.eventsCount === 1 ? 'competição' : 'competições'}}:</strong> ${{point.events.join(' · ')}}
              </div>
            </div>

            <div>
              <span class="text-[10px] font-mono uppercase tracking-widest text-titanium-400 block mb-1">Troféus no Ano &amp; Acumulado</span>
              <div class="font-display font-black text-2xl text-white tracking-tight">
                +${{point.trophiesYear}} ${{point.trophiesYear === 1 ? 'Troféu' : 'Troféus'}} <span class="text-sm font-mono font-normal text-titanium-400">(${{point.cumTrophies}} acum.)</span>
              </div>
              <div class="text-xs font-mono text-titanium-300 mt-1">
                Ano: <strong class="text-white">${{point.goldYear}}O · ${{point.silverYear}}P · ${{point.bronzeYear}}B${{point.specialYear ? ` · ${{point.specialYear}} Esp.` : ''}}</strong> · Total: ${{point.cumGold}}O · ${{point.cumSilver}}P · ${{point.cumBronze}}B${{point.cumSpecial ? ` · ${{point.cumSpecial}} Esp.` : ''}}
              </div>
            </div>

            <div>
              <span class="text-[10px] font-mono uppercase tracking-widest text-titanium-400 block mb-1">Pontuação Geral RoboCore</span>
              <div class="font-display font-black text-2xl text-white tracking-tight">${{rcScoreStr}}</div>
              <div class="text-xs font-sans text-titanium-400 mt-1">${{rcSubStr}}</div>
            </div>

            <div>
              <span class="text-[10px] font-mono uppercase tracking-widest text-titanium-400 block mb-1">Atividade &amp; Retrospecto</span>
              <div class="font-display font-black text-2xl text-white tracking-tight">${{point.cumEvents}} Eventos <span class="text-sm font-mono font-normal text-titanium-400">acum.</span></div>
              <div class="text-xs font-sans text-titanium-300 mt-1">${{fightsStr}} · <strong class="text-white">${{point.cumIntlPodiums}} pódios internacionais</strong> acum.</div>
            </div>
          </div>
          ${{podiumsHtml}}
        `;
      }}

      function renderChart() {{
        const cfg = METRIC_CONFIG[currentMetric] || METRIC_CONFIG.cumTrophies;
        if (mainTitle) mainTitle.textContent = cfg.title;
        if (subtitle) subtitle.textContent = cfg.sub;

        const data = TRINCA_EVOLUTION_SERIES.filter(cfg.filter);
        if (!data.length) return;

        const step = data.length > 14 ? 62 : 76;
        const left = 54;
        const right = 36;
        const top = 42;
        const bottom = 272;
        const width = Math.max(920, left + Math.max(0, data.length - 1) * step + right);
        const usableSpan = width - left - right;
        const x = i => data.length === 1 ? left + usableSpan / 2 : Math.round(left + (i / (data.length - 1)) * usableSpan);
        const y = val => Math.round(bottom - (Math.min(val, cfg.maxVal) / cfg.maxVal) * (bottom - top));

        svgEl.replaceChildren();
        svgEl.setAttribute('viewBox', `0 0 ${{width}} 328`);
        svgEl.style.minWidth = `${{width}}px`;

        // Defs for subtle area gradient under line
        const defs = createSvgNode('defs', {{}});
        const grad = createSvgNode('linearGradient', {{ id: 'trinca-evo-area-grad', x1: '0', y1: '0', x2: '0', y2: '1' }});
        grad.appendChild(createSvgNode('stop', {{ offset: '0%', 'stop-color': '#EC3136', 'stop-opacity': '0.22' }}));
        grad.appendChild(createSvgNode('stop', {{ offset: '100%', 'stop-color': '#EC3136', 'stop-opacity': '0.0' }}));
        defs.appendChild(grad);
        svgEl.appendChild(defs);

        // Horizontal dotted grid lines & Y axis labels
        cfg.ticks.forEach(tick => {{
          const yPos = y(tick);
          svgEl.appendChild(createSvgNode('line', {{
            x1: left - 10,
            x2: width - 18,
            y1: yPos,
            y2: yPos,
            class: 'trinca-evo-grid-line'
          }}));
          svgEl.appendChild(createSvgNode('text', {{
            x: 0,
            y: yPos + 4,
            class: 'trinca-evo-axis-label'
          }}, cfg.formatAxis(tick)));
        }});

        // Area polygon + polyline
        const coords = data.map((p, i) => [x(i), y(p[currentMetric] || 0)]);
        if (coords.length > 1) {{
          const areaPts = [
            `${{coords[0][0]}},${{bottom}}`,
            ...coords.map(c => `${{c[0]}},${{c[1]}}`),
            `${{coords[coords.length - 1][0]}},${{bottom}}`
          ].join(' ');
          svgEl.appendChild(createSvgNode('polygon', {{ points: areaPts, class: 'trinca-evo-area' }}));
          svgEl.appendChild(createSvgNode('polyline', {{
            points: coords.map(c => `${{c[0]}},${{c[1]}}`).join(' '),
            class: 'trinca-evo-line'
          }}));
        }}

        // Interactive points
        data.forEach((point, i) => {{
          const [cx, cy] = coords[i];
          const valStr = cfg.formatPoint(point);
          const g = createSvgNode('g', {{
            class: `trinca-evo-point ${{point.year === selectedYear ? 'is-selected' : ''}}`,
            tabindex: '0',
            role: 'button',
            'data-year': point.year,
            'aria-label': `${{point.year}}: ${{valStr}}`
          }});
          g.appendChild(createSvgNode('circle', {{ cx, cy, r: 23, class: 'trinca-evo-point-hit' }}));
          g.appendChild(createSvgNode('circle', {{ cx, cy, r: 5.5, class: 'trinca-evo-point-dot' }}));
          g.appendChild(createSvgNode('text', {{
            x: cx,
            y: cy - 14,
            'text-anchor': 'middle',
            class: 'trinca-evo-val-label'
          }}, valStr));
          g.appendChild(createSvgNode('text', {{
            x: cx,
            y: 308,
            'text-anchor': 'middle',
            class: 'trinca-evo-year-label'
          }}, String(point.year)));

          const activate = () => renderInspector(point, i, data.length);
          g.addEventListener('click', activate);
          g.addEventListener('mouseenter', activate);
          g.addEventListener('focus', activate);
          g.addEventListener('keydown', e => {{
            if (e.key === 'Enter' || e.key === ' ') {{
              e.preventDefault();
              activate();
            }}
          }});
          svgEl.appendChild(g);
        }});

        // Mobile quick-jump season chips (>=44px touch targets)
        const chipsHost = document.getElementById('trinca-evo-mobile-chips');
        if (chipsHost) {{
          chipsHost.replaceChildren();
          [...data].reverse().forEach((pt) => {{
            const chip = document.createElement('button');
            chip.type = 'button';
            const isSel = pt.year === selectedYear;
            chip.className = `touch-target shrink-0 px-3.5 py-2 rounded-lg font-mono text-xs border transition-all ${{isSel ? 'bg-primary border-primary text-white font-bold' : 'bg-surface-raised border-surface-border text-titanium-300'}}`;
            chip.style.minHeight = '44px';
            chip.textContent = pt.intl ? `${{pt.year}} ★` : String(pt.year);
            chip.onclick = () => {{
              const idx = data.findIndex(d => d.year === pt.year);
              renderInspector(pt, idx, data.length);
              renderChart();
            }};
            chipsHost.appendChild(chip);
          }});
        }}

        const activeIdx = Math.max(0, data.findIndex(p => p.year === selectedYear));
        renderInspector(data[activeIdx], activeIdx, data.length);

        // Auto-scroll chart to selected recent season on mobile (<768px)
        const scrollWrap = document.getElementById('trinca-evo-scroll-wrap');
        if (scrollWrap && window.innerWidth < 768) {{
          requestAnimationFrame(() => {{
            scrollWrap.scrollLeft = Math.max(0, scrollWrap.scrollWidth - scrollWrap.clientWidth);
          }});
        }}
      }}

      window.setTrincaEvoMetric = function setTrincaEvoMetric(metric) {{
        currentMetric = metric;
        document.querySelectorAll('.trinca-evo-metric-btn').forEach(btn => {{
          const isMatch = btn.getAttribute('data-evo-metric') === metric;
          if (isMatch) {{
            btn.classList.add('bg-primary', 'text-white', 'border-primary', 'font-semibold');
            btn.classList.remove('text-titanium-300', 'border-surface-border');
          }} else {{
            btn.classList.remove('bg-primary', 'text-white', 'border-primary', 'font-semibold');
            btn.classList.add('text-titanium-300', 'border-surface-border');
          }}
        }});
        renderChart();
      }};

      renderChart();
    }})();

    let currentFilterGroup = 'all';
    let currentSearchQuery = '';
    let prevRobotModalFocus = null;

    window.isReducedMotionActive = function isReducedMotionActive() {{
      return document.documentElement.classList.contains('a11y-reduced-motion') ||
             Boolean(window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches);
    }};

    window.announceA11yStatus = function announceA11yStatus(msg) {{
      const liveEl = document.getElementById('a11y-live-announcer');
      if (!liveEl || !msg) return;
      liveEl.textContent = '';
      setTimeout(() => {{ liveEl.textContent = msg; }}, 35);
    }};

    window.trapModalTabFocus = function trapModalTabFocus(e, containerEl) {{
      if (e.key !== 'Tab' || !containerEl) return;
      const selector = 'a[href], button:not(:disabled), input:not(:disabled), select:not(:disabled), textarea:not(:disabled), [tabindex]:not([tabindex="-1"])';
      const focusables = Array.from(containerEl.querySelectorAll(selector)).filter(el => el.offsetParent !== null);
      if (!focusables.length) return;
      const first = focusables[0];
      const last = focusables[focusables.length - 1];
      if (e.shiftKey && document.activeElement === first) {{
        e.preventDefault();
        last.focus();
      }} else if (!e.shiftKey && document.activeElement === last) {{
        e.preventDefault();
        first.focus();
      }}
    }};

    function normalizeStr(str) {{
      return (str || '')
        .toLowerCase()
        .normalize('NFD')
        .replace(/[\u0300-\u036f]/g, '')
        .trim();
    }}

    function updateProjectVisibility(announce) {{
      const grid = document.getElementById('projects-grid');
      const cards = Array.from(document.querySelectorAll('.project-card'));
      // Guarantee active cards always render before retired cards (preserving relative order) across every filter
      if (grid && cards.length > 0) {{
        const activeCards = [];
        const retiredCards = [];
        cards.forEach(card => {{
          if (card.getAttribute('data-retired') === 'true') retiredCards.push(card);
          else activeCards.push(card);
        }});
        const orderedCards = activeCards.concat(retiredCards);
        let needsReorder = false;
        for (let i = 0; i < orderedCards.length; i++) {{
          if (cards[i] !== orderedCards[i]) {{
            needsReorder = true;
            break;
          }}
        }}
        if (needsReorder) {{
          orderedCards.forEach(c => grid.appendChild(c));
        }}
      }}
      const ordered = Array.from(document.querySelectorAll('.project-card'));
      const q = normalizeStr(currentSearchQuery);
      let visibleCount = 0;

      const isMobilePagination = window.innerWidth < 768 && currentFilterGroup === 'all' && !q && !window.__trincaShowAllMobile;
      let matchingTotal = 0;

      ordered.forEach(card => {{
        const cardGroup = card.getAttribute('data-group');
        const text = normalizeStr((card.getAttribute('data-search') || '') + ' ' + card.textContent);
        const matchesGroup = (currentFilterGroup === 'all' || cardGroup === currentFilterGroup);
        const matchesQuery = !q || text.includes(q);

        if (matchesGroup && matchesQuery) {{
          matchingTotal++;
          if (isMobilePagination && matchingTotal > 6) {{
            card.style.setProperty('display', 'none', 'important');
            card.style.opacity = '0';
          }} else {{
            card.style.removeProperty('display');
            card.style.display = 'flex';
            card.style.opacity = '1';
            visibleCount++;
          }}
        }} else {{
          card.style.setProperty('display', 'none', 'important');
          card.style.opacity = '0';
        }}
      }});

      const expandWrap = document.getElementById('mobile-projects-expand-wrap');
      const expandBtn = document.getElementById('mobile-show-all-projects-btn');
      if (expandWrap && expandBtn) {{
        if (window.innerWidth < 768 && currentFilterGroup === 'all' && !q && matchingTotal > 6 && !window.__trincaShowAllMobile) {{
          expandWrap.classList.remove('hidden');
          expandBtn.textContent = `Ver todos os ${{matchingTotal}} projetos (+${{matchingTotal - 6}})`;
        }} else {{
          expandWrap.classList.add('hidden');
        }}
      }}

      const featured = document.getElementById('featured-celeritas-blueprint');
      if (featured) {{
        const featText = normalizeStr(featured.textContent);
        if (currentFilterGroup === 'autonomos' && (!q || featText.includes(q))) {{
          featured.style.display = 'block';
        }} else {{
          featured.style.display = 'none';
        }}
      }}

      const emptyEl = document.getElementById('projects-empty-state');
      if (emptyEl) {{
        if (visibleCount === 0) {{
          emptyEl.classList.remove('hidden');
          emptyEl.style.display = 'block';
        }} else {{
          emptyEl.classList.add('hidden');
          emptyEl.style.display = 'none';
        }}
      }}

      if (announce) {{
        window.announceA11yStatus(visibleCount === 1 ? '1 projeto exibido no catálogo.' : `${{visibleCount}} projetos exibidos no catálogo.`);
      }}
    }}

    window.toggleMobileAllProjects = function toggleMobileAllProjects() {{
      window.__trincaShowAllMobile = true;
      updateProjectVisibility(true);
    }};

    function filterProjects(group) {{
      currentFilterGroup = group;
      const pills = document.querySelectorAll('#projects-catalog-view .filter-pill');
      
      pills.forEach(p => {{
        p.classList.remove('bg-primary', 'text-white', 'active');
        p.classList.add('text-titanium-400');
      }});

      const activeBtn = document.getElementById(`filter-btn-${{group}}`);
      if (activeBtn) {{
        activeBtn.classList.remove('text-titanium-400');
        activeBtn.classList.add('bg-primary', 'text-white', 'active');
      }}

      updateProjectVisibility(true);
    }}

    // ==========================================
    // EVENTS, COMPETITIONS & SOCIAL ACTIONS ENGINE
    // ==========================================
    let currentEventGroup = 'all';
    let currentEventQuery = '';

    function updateEventVisibility(announce) {{
      const cards = Array.from(document.querySelectorAll('.event-card'));
      const q = normalizeStr(currentEventQuery);
      let visibleCount = 0;
      const isMobilePagination = window.innerWidth < 768 && currentEventGroup === 'all' && !q && !window.__trincaShowAllEventsMobile;
      let matchingTotal = 0;

      cards.forEach(card => {{
        const grp = card.getAttribute('data-event-group');
        const text = normalizeStr((card.getAttribute('data-event-search') || '') + ' ' + card.textContent);
        const matchesGroup = (currentEventGroup === 'all' || grp === currentEventGroup);
        const matchesQuery = !q || text.includes(q);

        if (matchesGroup && matchesQuery) {{
          matchingTotal++;
          if (isMobilePagination && matchingTotal > 6) {{
            card.style.display = 'none';
          }} else {{
            card.style.display = 'flex';
            visibleCount++;
          }}
        }} else {{
          card.style.display = 'none';
        }}
      }});

      const expandWrap = document.getElementById('mobile-events-expand-wrap');
      const expandBtn = document.getElementById('mobile-show-all-events-btn');
      if (expandWrap && expandBtn) {{
        if (isMobilePagination && matchingTotal > 6) {{
          expandWrap.classList.remove('hidden');
          expandBtn.textContent = `Ver todos os ${{matchingTotal}} registros (+${{matchingTotal - 6}})`;
        }} else {{
          expandWrap.classList.add('hidden');
        }}
      }}

      const emptyEl = document.getElementById('events-empty-state');
      if (emptyEl) {{
        if (visibleCount === 0) {{
          emptyEl.classList.remove('hidden');
          emptyEl.style.display = 'block';
        }} else {{
          emptyEl.classList.add('hidden');
          emptyEl.style.display = 'none';
        }}
      }}

      if (announce && typeof window.announceA11yStatus === 'function') {{
        window.announceA11yStatus(visibleCount === 1 ? '1 evento exibido.' : `${{visibleCount}} eventos exibidos.`);
      }}
    }}

    window.toggleMobileAllEvents = function toggleMobileAllEvents() {{
      window.__trincaShowAllEventsMobile = true;
      updateEventVisibility(true);
    }};

    function filterEvents(group) {{
      currentEventGroup = group;
      const pills = document.querySelectorAll('#acoes .filter-pill');
      pills.forEach(p => {{
        p.classList.remove('bg-primary', 'text-white', 'active');
        p.classList.add('text-titanium-400');
      }});
      const activeBtn = document.getElementById(`ev-filter-btn-${{group}}`);
      if (activeBtn) {{
        activeBtn.classList.remove('text-titanium-400');
        activeBtn.classList.add('bg-primary', 'text-white', 'active');
      }}
      updateEventVisibility(true);
    }}

    function handleEventSearch(query) {{
      currentEventQuery = query;
      const clearBtn = document.getElementById('event-search-clear');
      if (clearBtn) {{
        if (query.length > 0) clearBtn.classList.remove('hidden');
        else clearBtn.classList.add('hidden');
      }}
      updateEventVisibility(true);
    }}

    function clearEventSearch() {{
      const input = document.getElementById('event-search-input');
      if (input) {{
        input.value = '';
        input.focus();
      }}
      handleEventSearch('');
    }}

    function openEventModal(id) {{
      const ev = eventData[id];
      if (!ev) return;
      prevRobotModalFocus = document.activeElement;
      currentModalImages = (ev.gallery && ev.gallery.length > 0) ? ev.gallery : (ev.image ? [ev.image] : []);
      currentModalImageIndex = 0;

      const t = MODAL_I18N[currentAppLang] || MODAL_I18N.pt;
      const detailsList = Array.isArray(ev.details) ? ev.details : [];
      const sourcesList = Array.isArray(ev.sources) ? ev.sources : [];

      const detailsHtml = detailsList.length > 0 ? `
        <div class="pt-6 pb-6 border-t border-surface-border" style="margin-bottom: 1.5rem;">
          <h3 class="text-xs font-mono uppercase tracking-widest text-titanium-400 mb-4">${{currentAppLang === 'en' ? 'Official Details & Results' : (currentAppLang === 'es' ? 'Detalles y Resultados Oficiales' : 'Informações & Resultados Oficiais')}}</h3>
          <div class="grid grid-cols-1 sm:grid-cols-2 font-mono text-xs" style="row-gap: 1.25rem; column-gap: 2rem;">
            ${{detailsList.map(d => `
              <div>
                <span class="text-[10px] text-titanium-400 uppercase block mb-1 tracking-wider">${{d.label}}</span>
                <span class="text-white font-medium leading-relaxed">${{d.value}}</span>
              </div>
            `).join('')}}
          </div>
        </div>
      ` : '';

      const sourcesHtml = sourcesList.length > 0 ? `
        <div class="pt-6 border-t border-surface-border">
          <div class="flex flex-wrap items-center gap-4 text-[11px] font-mono text-titanium-400">
            <span class="text-titanium-500">${{t.sources_label}}</span>
            ${{sourcesList.map(src => `<a href="${{src.url}}" target="_blank" rel="noopener noreferrer" class="text-titanium-200 hover:text-white underline underline-offset-4 transition-colors">${{src.label}} ↗</a>`).join('')}}
          </div>
        </div>
      ` : '';

      const content = document.getElementById('robot-modal-content');
      content.innerHTML = `
        <div class="flex flex-col sm:flex-row sm:items-center justify-between gap-3 mb-6 pr-12">
          <div class="flex flex-wrap items-center gap-2">
            <span class="inline-flex px-3 py-1 rounded bg-surface-raised text-titanium-300 border border-surface-border font-mono text-xs uppercase tracking-wider">
              ${{ev.category}}
            </span>
            ${{ev.year ? `<span class="inline-flex px-2.5 py-1 rounded bg-primary/15 text-primary border border-primary/40 font-mono text-[11px] font-bold uppercase tracking-wider">${{ev.year}}</span>` : ''}}
          </div>
          ${{ev.dateLabel ? `<span class="text-xs font-mono text-titanium-400">${{ev.dateLabel}}</span>` : ''}}
        </div>

        <div class="grid grid-cols-1 lg:grid-cols-12 gap-8 items-start" style="column-gap: 2.5rem; row-gap: 2rem;">
          <div class="lg:col-span-7">
            <h2 id="robot-modal-title" class="font-display font-black text-2xl sm:text-3xl text-white uppercase tracking-tight mb-3 leading-tight">${{ev.title}}</h2>
            <p class="text-sm text-titanium-300 font-sans leading-relaxed" style="margin-bottom: 1.75rem;">${{ev.desc}}</p>
            ${{detailsHtml}}
            ${{sourcesHtml}}
          </div>

          <div class="lg:col-span-5 min-w-0">
            <div class="relative h-60 sm:h-72 lg:h-80 w-full rounded-xl overflow-hidden bg-surface-raised mb-3 border border-surface-border group">
              ${{currentModalImages.length > 0 ? `
              <img id="modal-showcase-img" src="${{currentModalImages[0]}}" alt="${{ev.title}}" style="object-position: ${{ev.imagePosition || '50% 50%'}};" class="w-full h-full object-cover transition-opacity duration-200">
              <div class="absolute inset-0 bg-gradient-to-t from-surface/80 via-transparent to-transparent pointer-events-none"></div>

              <div class="absolute top-3 right-3 px-2.5 py-1 rounded-full bg-surface/90 border border-surface-border text-[11px] font-mono text-titanium-300 backdrop-blur-md z-10 pointer-events-none">
                <span id="modal-gallery-counter">1 / ${{currentModalImages.length}}</span>
              </div>

              ${{currentModalImages.length > 1 ? `
              <button type="button" onclick="prevModalImage(event)" aria-label="Foto anterior" class="touch-target absolute left-3 top-1/2 -translate-y-1/2 w-10 h-10 rounded-full bg-surface/90 hover:bg-primary border border-surface-border hover:border-primary text-white flex items-center justify-center backdrop-blur-md transition-all shadow-xl active:scale-95 z-10">
                {SVG_ARROW_LEFT}
              </button>
              <button type="button" onclick="nextModalImage(event)" aria-label="Próxima foto" class="touch-target absolute right-3 top-1/2 -translate-y-1/2 w-10 h-10 rounded-full bg-surface/90 hover:bg-primary border border-surface-border hover:border-primary text-white flex items-center justify-center backdrop-blur-md transition-all shadow-xl active:scale-95 z-10">
                {SVG_ARROW_RIGHT}
              </button>
              ` : ''}}
              ` : `
              <div class="w-full h-full flex flex-col items-center justify-center gap-3 p-6 text-center select-none" style="background: radial-gradient(circle at 50% 42%, rgba(227, 27, 35, 0.16), transparent 65%), repeating-linear-gradient(135deg, rgba(148, 163, 184, 0.07) 0 1px, transparent 1px 16px);">
                <img src="assets/logos/favicon.png" alt="Trincabotz" class="w-12 h-12 object-contain opacity-70">
                <span class="text-[11px] font-mono uppercase tracking-[0.2em] text-titanium-400">Registro Oficial · Sem Foto no Acervo</span>
              </div>
              `}}
            </div>

            ${{currentModalImages.length > 1 ? `
            <div id="modal-thumbs-grid" class="grid grid-cols-3 sm:grid-cols-4 gap-2 mb-4">
              ${{currentModalImages.map((img, idx) => `
                <button type="button" onclick="selectModalImage(${{idx}})" class="modal-thumb-btn relative aspect-[3/2] w-full rounded-lg overflow-hidden border-2 transition-all cursor-pointer ${{idx === 0 ? 'border-primary ring-2 ring-primary/40 opacity-100 scale-[1.02]' : 'border-surface-border opacity-60 hover:opacity-100'}}">
                  <img src="${{img}}" alt="Miniatura ${{idx + 1}}" class="w-full h-full object-cover">
                </button>
              `).join('')}}
            </div>
            ` : '<div class="mb-3"></div>'}}

            ${{ev.location ? `
            <a href="https://www.google.com/maps/search/?api=1&query=${{encodeURIComponent(String(ev.location).replace(/\s*·\s*/g, ', '))}}" target="_blank" rel="noopener noreferrer" class="p-3.5 rounded-xl bg-surface-raised border border-surface-border hover:border-primary/60 flex items-center justify-between gap-2.5 text-xs font-mono text-titanium-300 hover:text-white transition-colors group">
              <span class="flex items-center gap-2.5 min-w-0">
                <span class="text-primary shrink-0">{SVG_LOCATION}</span>
                <span class="truncate">${{ev.location}}</span>
              </span>
              <span class="text-titanium-400 group-hover:text-primary shrink-0 transition-colors" aria-hidden="true">{SVG_ARROW_UP_RIGHT}</span>
            </a>
            ` : ''}}
          </div>
        </div>
      `;

      const modal = document.getElementById('robot-modal');
      modal.classList.remove('hidden');
      modal.classList.add('flex');
      document.documentElement.style.overflow = 'hidden';
      document.body.style.overflow = 'hidden';
      const closeBtn = document.getElementById('robot-modal-close');
      if (closeBtn) {{
        closeBtn.focus();
        requestAnimationFrame(() => closeBtn.focus());
      }}
    }}

    function handleProjectSearch(query) {{
      currentSearchQuery = query;
      const clearBtn = document.getElementById('project-search-clear');
      if (clearBtn) {{
        if (query.length > 0) {{
          clearBtn.classList.remove('hidden');
        }} else {{
          clearBtn.classList.add('hidden');
        }}
      }}
      updateProjectVisibility(true);
    }}

    function clearProjectSearch() {{
      const input = document.getElementById('project-search-input');
      if (input) {{
        input.value = '';
        input.focus();
      }}
      handleProjectSearch('');
    }}

    // Global keyboard shortcuts (Ctrl+K, ⌘K, /, Escape) are handled by Command Palette & Modal Controller below.

    let currentModalImages = [];
    let currentModalImageIndex = 0;

    function updateModalGallery() {{
      const img = document.getElementById('modal-showcase-img');
      const counter = document.getElementById('modal-gallery-counter');
      const thumbs = document.querySelectorAll('.modal-thumb-btn');

      if (img && currentModalImages[currentModalImageIndex]) {{
        img.style.opacity = '0.3';
        setTimeout(() => {{
          img.src = currentModalImages[currentModalImageIndex];
          img.style.opacity = '1';
        }}, 60);
      }}

      if (counter) {{
        counter.textContent = `${{currentModalImageIndex + 1}} / ${{currentModalImages.length}}`;
      }}

      thumbs.forEach((thumb, idx) => {{
        if (idx === currentModalImageIndex) {{
          thumb.classList.remove('border-surface-border', 'opacity-60');
          thumb.classList.add('border-primary', 'ring-2', 'ring-primary/40', 'opacity-100');
        }} else {{
          thumb.classList.add('border-surface-border', 'opacity-60');
          thumb.classList.remove('border-primary', 'ring-2', 'ring-primary/40', 'opacity-100');
        }}
      }});
    }}

    function selectModalImage(idx) {{
      currentModalImageIndex = idx;
      updateModalGallery();
    }}

    function prevModalImage(e) {{
      if (e) e.stopPropagation();
      currentModalImageIndex = (currentModalImageIndex - 1 + currentModalImages.length) % currentModalImages.length;
      updateModalGallery();
    }}

    function nextModalImage(e) {{
      if (e) e.stopPropagation();
      currentModalImageIndex = (currentModalImageIndex + 1) % currentModalImages.length;
      updateModalGallery();
    }}

    function openRobotModal(id) {{
      const r = robotData[id];
      if (!r) return;
      prevRobotModalFocus = document.activeElement;
      currentModalImages = (r.gallery && r.gallery.length > 0) ? r.gallery : (r.image ? [r.image] : []);
      currentModalImageIndex = 0;

      const t = MODAL_I18N[currentAppLang] || MODAL_I18N.pt;
      const specsList = Array.isArray(r.officialSpecs) ? r.officialSpecs : [];
      const statsObj = r.officialStats || {{}};
      const statEntries = [
        {{ key: 'record', label: t.stat_record }},
        {{ key: 'ko', label: t.stat_ko }},
        {{ key: 'podiums', label: t.stat_podiums }},
        {{ key: 'fights', label: t.stat_fights }},
        {{ key: 'events', label: t.stat_events }},
        {{ key: 'bestResult', label: t.stat_best }},
        {{ key: 'rankRobocore', label: t.stat_rank_rc }},
        {{ key: 'rankTapout', label: t.stat_rank_tapout }},
        {{ key: 'elo', label: t.stat_elo }}
      ].filter(item => statsObj[item.key]);

      const sourcesList = Array.isArray(r.sources) && r.sources.length > 0
        ? r.sources
        : [{{ label: 'RoboCore Event Manager (#13)', url: 'https://events.robocore.net/teams/13' }}];

      const specsHtml = specsList.length > 0 ? `
        <div class="pt-6 pb-6 border-t border-surface-border" style="margin-bottom: 1.5rem;">
          <h3 class="text-xs font-mono uppercase tracking-widest text-titanium-400 mb-4">${{t.specs}}</h3>
          <div class="grid grid-cols-1 sm:grid-cols-2 font-mono text-xs" style="row-gap: 1.25rem; column-gap: 2rem;">
            ${{specsList.map(s => `
              <div>
                <span class="text-[10px] text-titanium-400 uppercase block mb-1 tracking-wider">${{s.label}}</span>
                <span class="text-white font-medium leading-relaxed">${{s.value}}</span>
              </div>
            `).join('')}}
          </div>
        </div>
      ` : '';

      const statsHtml = statEntries.length > 0 ? `
        <div class="pt-6 border-t border-surface-border">
          <h3 class="text-xs font-mono uppercase tracking-widest text-titanium-400 mb-4">${{t.stats_title}}</h3>
          <div class="grid grid-cols-1 sm:grid-cols-2 text-xs font-mono" style="row-gap: 1.25rem; column-gap: 2rem; margin-bottom: 1.5rem;">
            ${{statEntries.map(item => `
              <div>
                <span class="text-[10px] text-titanium-400 uppercase block mb-1 tracking-wider">${{item.label}}</span>
                <span class="text-white font-medium leading-relaxed">${{statsObj[item.key]}}</span>
              </div>
            `).join('')}}
          </div>
          <div class="flex flex-wrap items-center gap-4 text-[11px] font-mono text-titanium-400 pt-1">
            <span class="text-titanium-500">${{t.sources_label}}</span>
            ${{sourcesList.map(src => `<a href="${{src.url}}" target="_blank" rel="noopener noreferrer" class="text-titanium-200 hover:text-white underline underline-offset-4 transition-colors">${{src.label}} ↗</a>`).join('')}}
          </div>
        </div>
      ` : `
        <div class="pt-6 border-t border-surface-border">
          <div class="flex flex-wrap items-center gap-4 text-[11px] font-mono text-titanium-400">
            <span class="text-titanium-500">${{t.sources_label}}</span>
            ${{sourcesList.map(src => `<a href="${{src.url}}" target="_blank" rel="noopener noreferrer" class="text-titanium-200 hover:text-white underline underline-offset-4 transition-colors">${{src.label}} ↗</a>`).join('')}}
          </div>
        </div>
      `;

      const content = document.getElementById('robot-modal-content');
      content.innerHTML = `
        <div class="flex flex-col sm:flex-row sm:items-center justify-between gap-3 mb-6 pr-12">
          <div class="flex flex-wrap items-center gap-2">
            <span class="inline-flex px-3 py-1 rounded bg-surface-raised text-titanium-300 border border-surface-border font-mono text-xs uppercase tracking-wider">
              ${{r.category}}
            </span>
            ${{r.retired ? `<span class="retired-badge inline-flex items-center px-2.5 py-1 rounded font-mono text-[11px] font-bold uppercase tracking-wider">${{t.badge_retired || 'Aposentado'}}</span>` : ''}}
          </div>
          ${{r.status ? `<span class="text-xs font-mono text-titanium-400">${{r.status}}</span>` : ''}}
        </div>

        <div class="grid grid-cols-1 lg:grid-cols-12 gap-8 items-start" style="column-gap: 2.5rem; row-gap: 2rem;">
          <div class="lg:col-span-7">
            <h2 id="robot-modal-title" class="font-display font-black text-3xl sm:text-4xl text-white uppercase tracking-tight mb-3">${{r.name}}</h2>
            <p class="text-sm text-titanium-300 font-sans leading-relaxed" style="margin-bottom: 1.75rem;">${{r.desc}}</p>
            ${{specsHtml}}
            ${{statsHtml}}
          </div>

          <div class="lg:col-span-5 min-w-0">
            <!-- GALERIA INTERATIVA DE FOTOS (COMPETIÇÕES & EQUIPE) -->
            <div class="relative h-60 sm:h-72 lg:h-80 w-full rounded-xl overflow-hidden bg-surface-raised mb-3 border border-surface-border group">
              ${{currentModalImages.length > 0 ? `
              <img id="modal-showcase-img" src="${{currentModalImages[0]}}" alt="${{r.name}}" style="object-position: ${{r.imagePosition || '50% 50%'}};" class="w-full h-full object-cover transition-opacity duration-200">
              <div class="absolute inset-0 bg-gradient-to-t from-surface/80 via-transparent to-transparent pointer-events-none"></div>

              <!-- CONTADOR DE FOTOS -->
              <div class="absolute top-3 right-3 px-2.5 py-1 rounded-full bg-surface/90 border border-surface-border text-[11px] font-mono text-titanium-300 backdrop-blur-md z-10 pointer-events-none">
                <span id="modal-gallery-counter">1 / ${{currentModalImages.length}}</span>
              </div>

              <!-- NAVEGAÇÃO ANTERIOR / PRÓXIMO -->
              ${{currentModalImages.length > 1 ? `
              <button type="button" onclick="prevModalImage(event)" aria-label="Foto anterior" class="touch-target absolute left-3 top-1/2 -translate-y-1/2 w-10 h-10 rounded-full bg-surface/90 hover:bg-primary border border-surface-border hover:border-primary text-white flex items-center justify-center backdrop-blur-md transition-all shadow-xl active:scale-95 z-10">
                {SVG_ARROW_LEFT}
              </button>
              <button type="button" onclick="nextModalImage(event)" aria-label="Próxima foto" class="touch-target absolute right-3 top-1/2 -translate-y-1/2 w-10 h-10 rounded-full bg-surface/90 hover:bg-primary border border-surface-border hover:border-primary text-white flex items-center justify-center backdrop-blur-md transition-all shadow-xl active:scale-95 z-10">
                {SVG_ARROW_RIGHT}
              </button>
              ` : ''}}
              ` : `
              <div class="w-full h-full flex flex-col items-center justify-center gap-3 p-6 text-center select-none" style="background: radial-gradient(circle at 50% 42%, rgba(227, 27, 35, 0.16), transparent 65%), repeating-linear-gradient(135deg, rgba(148, 163, 184, 0.07) 0 1px, transparent 1px 16px);">
                <img src="assets/logos/favicon.png" alt="Trincabotz" class="w-12 h-12 object-contain opacity-70">
                <span class="text-[11px] font-mono uppercase tracking-[0.2em] text-titanium-400">Registro Oficial · Sem Foto no Acervo</span>
              </div>
              `}}
            </div>

            <!-- GRADE DE MINIATURAS (THUMBNAILS) -->
            ${{currentModalImages.length > 1 ? `
            <div id="modal-thumbs-grid" class="grid grid-cols-3 sm:grid-cols-4 gap-2 mb-4">
              ${{currentModalImages.map((img, idx) => `
                <button type="button" onclick="selectModalImage(${{idx}})" class="modal-thumb-btn relative aspect-[3/2] w-full rounded-lg overflow-hidden border-2 transition-all cursor-pointer ${{idx === 0 ? 'border-primary ring-2 ring-primary/40 opacity-100 scale-[1.02]' : 'border-surface-border opacity-60 hover:opacity-100'}}">
                  <img src="${{img}}" alt="Miniatura ${{idx + 1}}" class="w-full h-full object-cover">
                </button>
              `).join('')}}
            </div>
            ` : '<div class="mb-3"></div>'}}

            <!-- CTA VER EM 3D (HABILITADO APENAS QUANDO O ROBÔ POSSUI MODELO 3D) -->
            ${{r.model3d ? `
            <button
              type="button"
              id="modal-cta-view-3d"
              onclick="openRobotIn3DViewer('${{id}}')"
              class="agency-btn touch-target w-full inline-flex items-center justify-center rounded-xl bg-primary hover:bg-primary-hover text-white font-mono text-xs font-semibold uppercase tracking-wider transition-all shadow-lg cursor-pointer"
              style="padding: 0.875rem 1.25rem; gap: 0.625rem;"
            >
              {SVG_CUBE_3D}
              <span>${{t.btn_view_3d}}</span>
              <span aria-hidden="true">↗</span>
            </button>
            ` : `
            <button
              type="button"
              id="modal-cta-view-3d"
              disabled
              aria-disabled="true"
              title="${{t.btn_view_3d_disabled_hint}}"
              class="agency-btn touch-target w-full inline-flex items-center justify-center rounded-xl bg-surface-raised border border-surface-border text-titanium-500 font-mono text-xs uppercase tracking-wider opacity-45 cursor-not-allowed"
              style="padding: 0.875rem 1.25rem; gap: 0.625rem;"
            >
              {SVG_CUBE_3D}
              <span>${{t.btn_view_3d_soon}}</span>
            </button>
            `}}
          </div>
        </div>
      `;
      const modal = document.getElementById('robot-modal');
      modal.classList.remove('hidden');
      modal.classList.add('flex');
      document.documentElement.style.overflow = 'hidden';
      document.body.style.overflow = 'hidden';
      const closeBtn = document.getElementById('robot-modal-close');
      if (closeBtn) {{
        closeBtn.focus();
        requestAnimationFrame(() => closeBtn.focus());
      }}
    }}

    function switchProjectsMainTab(tab) {{
      const catalogView = document.getElementById('projects-catalog-view');
      const viewerView = document.getElementById('projects-3d-view');
      const btnCatalog = document.getElementById('proj-view-tab-catalog');
      const btn3d = document.getElementById('proj-view-tab-3d');
      if (!catalogView || !viewerView) return;

      if (tab === '3d') {{
        catalogView.classList.add('hidden');
        viewerView.classList.remove('hidden');
        if (btn3d) {{
          btn3d.setAttribute('aria-selected', 'true');
          btn3d.classList.add('bg-primary', 'text-white', 'font-semibold');
          btn3d.classList.remove('text-titanium-300');
        }}
        if (btnCatalog) {{
          btnCatalog.setAttribute('aria-selected', 'false');
          btnCatalog.classList.remove('bg-primary', 'text-white', 'font-semibold');
          btnCatalog.classList.add('text-titanium-300');
        }}
        window.dispatchEvent(new CustomEvent('trinca:viewer3d-visible'));
      }} else {{
        viewerView.classList.add('hidden');
        catalogView.classList.remove('hidden');
        if (btnCatalog) {{
          btnCatalog.setAttribute('aria-selected', 'true');
          btnCatalog.classList.add('bg-primary', 'text-white', 'font-semibold');
          btnCatalog.classList.remove('text-titanium-300');
        }}
        if (btn3d) {{
          btn3d.setAttribute('aria-selected', 'false');
          btn3d.classList.remove('bg-primary', 'text-white', 'font-semibold');
          btn3d.classList.add('text-titanium-300');
        }}
      }}
    }}

    function openRobotIn3DViewer(id) {{
      const r = robotData[id];
      if (!r || !r.model3d) return;
      closeRobotModal();
      if (typeof navigateToSection === 'function') {{
        navigateToSection('projetos');
      }} else {{
        window.location.hash = '#projetos';
      }}
      switchProjectsMainTab('3d');
      if (typeof window.selectTrinca3DRobot === 'function') {{
        window.selectTrinca3DRobot(id);
      }}
      window.scrollTo({{ top: 0, behavior: 'instant' }});
    }}

    function closeRobotModal() {{
      const modal = document.getElementById('robot-modal');
      modal.classList.add('hidden');
      modal.classList.remove('flex');
      document.documentElement.style.overflow = '';
      document.body.style.overflow = '';
      if (prevRobotModalFocus && typeof prevRobotModalFocus.focus === 'function') {{
        prevRobotModalFocus.focus();
      }}
    }}

    // Beyond Happy-Path: Keyboard ESC, Focus Trap, Arrow navigation, and Backdrop dismissal
    document.addEventListener('keydown', (e) => {{
      const modal = document.getElementById('robot-modal');
      if (modal && !modal.classList.contains('hidden')) {{
        if (e.key === 'Escape') {{ e.preventDefault(); closeRobotModal(); return; }}
        if (e.key === 'ArrowLeft') prevModalImage();
        if (e.key === 'ArrowRight') nextModalImage();
        if (e.key === 'Tab') window.trapModalTabFocus(e, document.getElementById('robot-modal-dialog') || modal);
      }}
    }});

    const modalBackdrop = document.getElementById('robot-modal');
    if (modalBackdrop) {{
      modalBackdrop.addEventListener('click', (e) => {{
        if (e.target === modalBackdrop) closeRobotModal();
      }});
    }}

    
    function selectContactTopic(topic) {{
      const select = document.getElementById('contact-subject-select');
      const formCard = document.getElementById('contato-form-card');
      if (select) {{
        select.value = topic;
        select.focus();
      }}
      if (formCard) {{
        formCard.scrollIntoView({{ behavior: 'smooth', block: 'start' }});
      }}
    }}

    const TRINCA_FAQ_ITEMS = [
      {{
        tag: 'Processo Seletivo',
        title: 'Como entrar para o Trincabotz?',
        body: 'Realizamos Processos Seletivos periódicos para estudantes dos cursos técnicos e superiores da UFCI-MG (antigo CEFET-MG), com vagas para Mecânica, Eletrônica, Computação e Gestão. Acompanhe o Instagram @trincabotz e a aba PS aqui do portal para as datas de abertura.',
        ctaLabel: 'Ver página do PS',
        ctaHref: '#equipe'
      }},
      {{
        tag: 'Patrocínio & Apoio',
        title: 'Como patrocinar ou doar materiais?',
        body: 'Empresas e instituições podem apoiar com recursos financeiros, usinagem CNC, corte de metais, componentes eletrônicos, baterias ou insumos de fabricação, recebendo exposição de marca nos robôs, uniformes, redes sociais e eventos nacionais. Confira nossa Proposta de Parceria 2025.',
        ctaLabel: 'Ver Parcerias',
        ctaHref: '#parcerias'
      }},
      {{
        tag: 'Extensão & Comunidade',
        title: 'A equipe aceita visitas e palestras?',
        body: 'Sim! Agendamos visitas técnicas à oficina do NEAC no Campus II para parceiros e escolas, além de levarmos oficinas de robótica, demonstrações de combate e palestras vocacionais para instituições de ensino e eventos científicos.',
        ctaLabel: 'Ver Ações Sociais',
        ctaHref: '#acoes'
      }},
      {{
        tag: 'Capacitação Interna',
        title: 'Preciso saber robótica antes de entrar?',
        body: 'Não! Nossos ingressantes passam por um programa estruturado de capacitação (trainee) em SolidWorks, usinagem, projeto de PCBs, programação embarcada e gestão de projetos desde o primeiro dia dentro da equipe.',
        ctaLabel: 'Conhecer Projetos',
        ctaHref: '#projetos'
      }},
      {{
        tag: 'Competições Oficiais',
        title: 'Como acompanhar competições e resultados?',
        body: 'Publicamos a cobertura completa das arenas no Instagram @trincabotz, além de atualizarmos nossa aba de Eventos e os rankings oficiais no RoboCore Event Manager (#13) e no Tapout.gg.',
        ctaLabel: 'Explorar Eventos',
        ctaHref: '#acoes'
      }}
    ];

    function selectFaqTopic(index) {{
      const item = TRINCA_FAQ_ITEMS[index];
      if (!item) return;
      const btns = document.querySelectorAll('.faq-topic-btn');
      btns.forEach((btn, idx) => {{
        const active = idx === index;
        btn.setAttribute('aria-selected', active ? 'true' : 'false');
        btn.classList.toggle('active', active);
        btn.classList.toggle('border-primary/60', active);
        btn.classList.toggle('bg-primary/15', active);
        btn.classList.toggle('text-white', active);
        btn.classList.toggle('border-surface-border', !active);
        btn.classList.toggle('bg-surface-raised/60', !active);
        btn.classList.toggle('text-titanium-300', !active);
      }});
      const tagEl = document.getElementById('faq-answer-tag');
      const titleEl = document.getElementById('faq-answer-title');
      const bodyEl = document.getElementById('faq-answer-body');
      const ctaEl = document.getElementById('faq-answer-cta');
      if (tagEl) tagEl.textContent = item.tag;
      if (titleEl) titleEl.textContent = item.title;
      if (bodyEl) bodyEl.textContent = item.body;
      if (ctaEl) {{
        ctaEl.setAttribute('href', item.ctaHref);
        const span = ctaEl.querySelector('span');
        if (span) span.textContent = item.ctaLabel;
      }}
    }}

    function handleContactPageSubmit(e) {{
      e.preventDefault();
      const form = e.target;
      const successEl = document.getElementById('contact-page-success');
      const submitBtn = form.querySelector('button[type="submit"]');
      if (submitBtn) {{
        submitBtn.disabled = true;
        submitBtn.classList.add('opacity-75');
      }}
      setTimeout(() => {{
        form.reset();
        if (successEl) {{
          successEl.classList.remove('hidden');
          successEl.scrollIntoView({{ behavior: 'smooth', block: 'nearest' }});
        }}
        if (submitBtn) {{
          submitBtn.disabled = false;
          submitBtn.classList.remove('opacity-75');
        }}
      }}, 500);
    }}

    function handlePartnershipSubmit(e) {{
      e.preventDefault();
      document.getElementById('partnership-success').classList.remove('hidden');
      e.target.reset();
    }}

    const SVG_PAUSE_RAW = '{SVG_PAUSE}';
    const SVG_PLAY_RAW = '{SVG_PLAY}';
    const SVG_VOLUME_2_RAW = '{SVG_VOLUME_2}';
    const SVG_VOLUME_X_RAW = '{SVG_VOLUME_X}';

    function toggleHeroReelPlay() {{
      const v = document.getElementById('hero-reel-player');
      const icon = document.getElementById('hero-reel-play-icon');
      if (!v) return;
      if (v.paused) {{
        v.play();
        if (icon) icon.innerHTML = SVG_PAUSE_RAW;
      }} else {{
        v.pause();
        if (icon) icon.innerHTML = SVG_PLAY_RAW;
      }}
    }}

    function pauseHeroReel() {{
      const v = document.getElementById('hero-reel-player');
      const icon = document.getElementById('hero-reel-play-icon');
      if (v && !v.paused) {{
        v.pause();
        if (icon) icon.innerHTML = SVG_PLAY_RAW;
      }}
    }}

    document.addEventListener('visibilitychange', () => {{
      if (document.hidden) pauseHeroReel();
    }});

    (function initHeroReelVisibilityObserver() {{
      const v = document.getElementById('hero-reel-player');
      if (!v || typeof IntersectionObserver === 'undefined') return;
      const obs = new IntersectionObserver((entries) => {{
        entries.forEach((entry) => {{
          if (!entry.isIntersecting) pauseHeroReel();
        }});
      }}, {{ threshold: 0.15 }});
      obs.observe(v);
    }})();

    function updateHeroReelAudioUI(isMuted) {{
      const btn = document.getElementById('hero-reel-mute-btn');
      const icon = document.getElementById('hero-reel-mute-icon');
      const label = document.getElementById('hero-reel-mute-label');
      const lang = (typeof window !== 'undefined' && window.currentAppLang) ? window.currentAppLang : 'pt';
      const dict = (typeof window !== 'undefined' && window.I18N && window.I18N[lang]) ? window.I18N[lang] : {{}};

      const onText = dict.hero_reel_sound_on || 'Desativar Som';
      const offText = dict.hero_reel_sound_off || 'Ativar Som';

      if (isMuted) {{
        if (icon) icon.innerHTML = SVG_VOLUME_X_RAW;
        if (label) label.textContent = offText;
        if (btn) {{
          btn.className = "touch-target px-3.5 py-1.5 rounded-full bg-black/60 backdrop-blur-md border border-white/15 text-white/90 hover:bg-white/10 hover:border-white/30 transition-all active:scale-95 flex items-center gap-2 text-[10px] font-mono font-medium";
          btn.setAttribute('aria-label', offText);
        }}
      }} else {{
        if (icon) icon.innerHTML = SVG_VOLUME_2_RAW;
        if (label) label.textContent = onText;
        if (btn) {{
          btn.className = "touch-target px-3.5 py-1.5 rounded-full bg-primary/90 text-white border border-primary hover:bg-primary-hover shadow-[0_0_15px_rgba(230,57,70,0.4)] transition-all active:scale-95 flex items-center gap-2 text-[10px] font-mono font-medium";
          btn.setAttribute('aria-label', onText);
        }}
      }}
    }}

    function toggleHeroReelMute() {{
      const v = document.getElementById('hero-reel-player');
      if (!v) return;
      v.muted = !v.muted;
      updateHeroReelAudioUI(v.muted);
    }}

    function seekHeroReel(e) {{
      const v = document.getElementById('hero-reel-player');
      if (!v || !v.duration) return;
      const rect = e.currentTarget.getBoundingClientRect();
      const pos = (e.clientX - rect.left) / rect.width;
      v.currentTime = pos * v.duration;
    }}

    (function initReelListener() {{
      const v = document.getElementById('hero-reel-player');
      const bar = document.getElementById('hero-reel-progress');
      if (!v) return;
      if (bar) {{
        v.addEventListener('timeupdate', () => {{
          if (v.duration) {{
            const pct = (v.currentTime / v.duration) * 100;
            bar.style.width = pct.toFixed(1) + '%';
          }}
        }});
      }}

      // Start muted so autoplay works reliably; respect reduced motion preference
      v.muted = true;
      updateHeroReelAudioUI(true);
      if (!window.isReducedMotionActive()) {{
        v.play().catch(() => {{}});
      }} else {{
        pauseHeroReel();
      }}
      window.addEventListener('trinca:a11y-prefs-changed', () => {{
        if (window.isReducedMotionActive()) pauseHeroReel();
      }});
    }})();

    // ==========================================
    // HERO METRICS COUNT-UP ANIMATION (0 -> TARGET)
    // ==========================================
    (function initHeroMetricsCountUp() {{
      const counters = document.querySelectorAll('[data-count-target]');
      if (!counters.length) return;

      function animateCounters() {{
        if (window.isReducedMotionActive()) return;
        const duration = 1100;
        const start = performance.now();

        function step(now) {{
          const elapsed = now - start;
          const progress = Math.min(elapsed / duration, 1);
          // easeOutExpo for fast, snappy count-up
          const ease = progress === 1 ? 1 : 1 - Math.pow(2, -10 * progress);

          counters.forEach(el => {{
            const target = parseInt(el.getAttribute('data-count-target'), 10);
            const prefix = el.getAttribute('data-count-prefix') || '';
            const suffix = el.getAttribute('data-count-suffix') || '';
            const useSep = el.getAttribute('data-count-sep') === 'true';
            const current = Math.round(target * ease);
            const formatted = useSep ? current.toLocaleString('pt-BR') : String(current);
            el.textContent = prefix + formatted + suffix;
          }});

          if (progress < 1) {{
            requestAnimationFrame(step);
          }} else {{
            // Ensure exact i18n final string is restored if language is EN/ES
            if (typeof currentAppLang !== 'undefined' && typeof applyAppLang === 'function') {{
              applyAppLang(currentAppLang, false);
            }}
          }}
        }}

        requestAnimationFrame(step);
      }}

      // Start right as the preloader begins fading out
      setTimeout(animateCounters, 900);
    }})();

    // ==========================================
    // HERO GLITCH MOTTO ENGINE (BEWARE OF THE DOG / ROTATING)
    // Sequences: DOG (red) -> ROAR (red) -> BRs (Brasil) -> TRINCA (red)
    // Note: HEAVY was removed per user request
    // ==========================================
    function isGlitchOnScreen(el) {{
      if (!el || document.hidden) return false;
      if (el.offsetParent === null) return false;
      const rect = el.getBoundingClientRect();
      const vh = window.innerHeight || document.documentElement.clientHeight;
      return rect.width > 0 && rect.height > 0 && rect.bottom > 0 && rect.top < vh;
    }}

    (function initHeroGlitchEngine() {{
      const el = document.getElementById('hero-glitch-word');
      if (!el) return;

      const WORDS = [
        {{ text: 'DOG', type: 'red' }},
        {{ text: 'ROAR', type: 'red' }},
        {{ text: 'BRs', type: 'brasil' }},
        {{ text: 'TRINCA', type: 'red' }}
      ];

      const GLYPHS = '#!?/X90%&@DOG8317<>*[]_';
      let wordIdx = 0;
      let isBusy = false;

      function glitchTransition() {{
        if (isBusy || !isGlitchOnScreen(el) || window.isReducedMotionActive()) return;
        isBusy = true;

        const nextIdx = (wordIdx + 1) % WORDS.length;
        const target = WORDS[nextIdx];
        const prevText = WORDS[wordIdx].text;
        
        el.classList.add('is-glitching');
        el.classList.remove('word-red', 'word-brasil');
        el.classList.add(target.type === 'brasil' ? 'word-brasil' : 'word-red');

        // Scramble animation phase (300ms)
        const duration = 300;
        const startTime = Date.now();
        const maxLen = Math.max(prevText.length, target.text.length);

        const scrambleTimer = setInterval(() => {{
          const elapsed = Date.now() - startTime;
          const progress = Math.min(elapsed / duration, 1);

          if (progress < 1) {{
            let scrambleStr = '';
            for (let i = 0; i < maxLen; i++) {{
              if (Math.random() < progress) {{
                scrambleStr += target.text[i] || '';
              }} else {{
                scrambleStr += GLYPHS[Math.floor(Math.random() * GLYPHS.length)];
              }}
            }}
            el.textContent = scrambleStr;
            el.setAttribute('data-text', scrambleStr);
          }} else {{
            clearInterval(scrambleTimer);
            wordIdx = nextIdx;
            
            // Set final word and styling
            el.classList.remove('word-red', 'word-brasil');
            if (target.type === 'brasil') {{
              el.classList.add('word-brasil');
              el.innerHTML = '<span class="text-brasil">BRs</span>';
            }} else {{
              el.classList.add('word-red');
              el.textContent = target.text;
            }}
            el.setAttribute('data-text', target.text);

            setTimeout(() => {{
              el.classList.remove('is-glitching');
              isBusy = false;
            }}, 60);
          }}
        }}, 30);
      }}

      // Micro-twitch glitch occasionally while sitting on a word
      function microGlitch() {{
        if (isBusy || !isGlitchOnScreen(el) || window.isReducedMotionActive()) return;
        el.classList.add('is-glitching');
        setTimeout(() => {{
          el.classList.remove('is-glitching');
        }}, 100);
      }}

      // Rotate words every 3.5 seconds
      setInterval(glitchTransition, 3500);

      // Subtle tactile micro-glitch every 7.5 seconds
      setInterval(microGlitch, 7500);
    }})();

    // ==========================================
    // MULTI-SECTION ROTATING GLITCH TITLES ENGINE
    // ==========================================
    (function initGlitchTitlesEngine() {{
      const GLYPHS = '#!?/X90%&@8317<>*[]_';

      function createGlitchRotator(containerId, entries, intervalMs, microIntervalMs) {{
        const container = document.getElementById(containerId);
        if (!container) return;

        let currentIndex = 0;
        let isBusy = false;

        function lockMinHeight() {{
          const targetEl = container.parentElement || container;
          targetEl.style.minHeight = '';
          const prevHtml = container.innerHTML;
          let maxH = 0;
          entries.forEach((entry) => {{
            applyEntry(entry);
            const h = targetEl.getBoundingClientRect().height;
            if (h > maxH) maxH = h;
          }});
          container.innerHTML = prevHtml;
          if (maxH > 0) targetEl.style.minHeight = `${{Math.ceil(maxH)}}px`;
        }}

        lockMinHeight();
        window.addEventListener('resize', lockMinHeight);

        function applyEntry(entry) {{
          let html = '';
          entry.parts.forEach((p, idx) => {{
            const classes = ['hero-glitch-word'];
            if (p.type === 'red') classes.push('word-red');
            else if (p.type === 'brasil') classes.push('word-brasil');
            else classes.push('word-white');
            if (p.lowercase) classes.push('normal-case');
            if (p.italic) classes.push('italic');
            const cleanText = p.text.trim();
            if (idx > 0) html += ' ';
            html += `<span class="${{classes.join(' ')}}" data-part-index="${{idx}}" data-text="${{cleanText}}">${{cleanText}}</span>`;
          }});
          container.innerHTML = html;
        }}

        function transition() {{
          if (isBusy || !isGlitchOnScreen(container) || window.isReducedMotionActive()) return;
          isBusy = true;

          const nextIndex = (currentIndex + 1) % entries.length;
          const currentEntry = entries[currentIndex];
          const targetEntry = entries[nextIndex];

          const currentWords = Array.from(container.querySelectorAll('.hero-glitch-word'));
          currentWords.forEach(w => w.classList.add('is-glitching'));

          const duration = 320;
          const startTime = Date.now();

          const timer = setInterval(() => {{
            const elapsed = Date.now() - startTime;
            const progress = Math.min(elapsed / duration, 1);

            if (progress < 1) {{
              currentWords.forEach((wordEl, i) => {{
                const targetText = (targetEntry.parts[i] && targetEntry.parts[i].text) || (targetEntry.parts[0] && targetEntry.parts[0].text) || 'TRINCA';
                const curText = wordEl.getAttribute('data-text') || '';
                const maxLen = Math.max(curText.length, targetText.length);
                let scrambleStr = '';
                for (let k = 0; k < maxLen; k++) {{
                  if (Math.random() < progress) {{
                    scrambleStr += targetText[k] || '';
                  }} else {{
                    scrambleStr += GLYPHS[Math.floor(Math.random() * GLYPHS.length)];
                  }}
                }}
                wordEl.textContent = scrambleStr;
                wordEl.setAttribute('data-text', scrambleStr);
              }});
            }} else {{
              clearInterval(timer);
              currentIndex = nextIndex;
              applyEntry(targetEntry);

              setTimeout(() => {{
                const newWords = Array.from(container.querySelectorAll('.hero-glitch-word'));
                newWords.forEach(w => w.classList.remove('is-glitching'));
                isBusy = false;
              }}, 60);
            }}
          }}, 30);
        }}

        function microGlitch() {{
          if (isBusy || !isGlitchOnScreen(container) || window.isReducedMotionActive()) return;
          const words = Array.from(container.querySelectorAll('.hero-glitch-word'));
          if (words.length === 0) return;
          // pick one word or all for a micro glitch twitch
          words.forEach(w => w.classList.add('is-glitching'));
          setTimeout(() => {{
            words.forEach(w => w.classList.remove('is-glitching'));
          }}, 110);
        }}

        setInterval(transition, intervalMs);
        if (microIntervalMs) {{
          setInterval(microGlitch, microIntervalMs);
        }}
      }}

      // Section 2: Sobre
      createGlitchRotator('title-glitch-sobre', [
        {{ parts: [{{ text: 'DUAS DÉCADAS DE', type: 'white' }}, {{ text: 'ENGENHARIA APLICADA', type: 'red' }}] }},
        {{ parts: [{{ text: 'PESQUISA E', type: 'white' }}, {{ text: 'INOVAÇÃO', type: 'red' }}] }},
        {{ parts: [{{ text: 'USINAGEM', type: 'red' }}, {{ text: 'DE PRECISÃO', type: 'white' }}] }},
        {{ parts: [{{ text: 'PROTÓTIPOS', type: 'red' }}, {{ text: 'E PROJETOS', type: 'white' }}] }},
        {{ parts: [{{ text: 'AÇÕES', type: 'white' }}, {{ text: 'SOCIAIS', type: 'red' }}] }},
        {{ parts: [{{ text: 'DIVULGAÇÃO', type: 'white' }}, {{ text: 'CIENTÍFICA', type: 'red' }}] }},
        {{ parts: [{{ text: 'COMBATE DE', type: 'white' }}, {{ text: 'ROBÔS', type: 'red' }}] }}
      ], 3800, 7800);

      // Section 3: Projetos (frases enxutas para ocupar sempre 1 linha sem layout shift)
      createGlitchRotator('title-glitch-projetos', [
        {{ parts: [{{ text: 'COMBATE E AUTÔNOMOS', type: 'white' }}] }},
        {{ parts: [{{ text: 'PROIBIDO', type: 'red' }}, {{ text: 'RAMPAS', type: 'white' }}] }},
        {{ parts: [{{ text: 'ENGENHARIA', type: 'red' }}, {{ text: 'DE VERDADE', type: 'white' }}] }},
        {{ parts: [{{ text: 'PROJETOS', type: 'white' }}, {{ text: 'COMPETITIVOS', type: 'red' }}] }},
        {{ parts: [{{ text: 'EU OUVI LIGAR O', type: 'white' }}, {{ text: 'ASTÉRION?', type: 'red' }}] }}
      ], 4000, 8000);

      // Section 4: Ações & Eventos
      createGlitchRotator('title-glitch-acoes', [
        {{ parts: [{{ text: 'EVENTOS', type: 'white' }}] }},
        {{ parts: [{{ text: 'PALESTRAS EM', type: 'white' }}, {{ text: 'ESCOLAS', type: 'red' }}] }},
        {{ parts: [{{ text: 'COMPETIÇÕES', type: 'red' }}] }},
        {{ parts: [{{ text: 'VISITAS', type: 'white' }}, {{ text: 'TÉCNICAS', type: 'red' }}] }},
        {{ parts: [{{ text: 'MOSTRAS DE', type: 'white' }}, {{ text: 'TECNOLOGIA', type: 'red' }}] }}
      ], 3900, 8200);

      // Section 5: Parcerias
      createGlitchRotator('title-glitch-parcerias', [
        {{ parts: [{{ text: 'APOIE O DESENVOLVIMENTO E O ACESSO À ROBÓTICA!', type: 'white' }}] }},
        {{ parts: [{{ text: 'APOIE A ROBÓTICA NO', type: 'white' }}, {{ text: 'BRASIL', type: 'brasil' }}] }},
        {{ parts: [{{ text: 'APOIE A', type: 'white' }}, {{ text: 'CIÊNCIA', type: 'red' }}, {{ text: 'E A INOVAÇÃO', type: 'white' }}] }},
        {{ parts: [{{ text: 'FOMENTE O CENÁRIO DA', type: 'white' }}, {{ text: 'ROBÓTICA', type: 'red' }}] }},
        {{ parts: [{{ text: 'AJUDE A EQUIPE A', type: 'white' }}, {{ text: 'CRESCER!', type: 'red' }}] }},
        {{ parts: [{{ text: 'SEJA UM', type: 'white' }}, {{ text: 'APOIADOR!', type: 'red' }}] }}
      ], 4100, 8500);

      // Section 6: Equipe & PS
      
      // Section 7: Contato (frases enxutas para ocupar sempre 1 linha)
      createGlitchRotator('title-glitch-contato', [
        {{ parts: [{{ text: 'FALE COM O', type: 'white' }}, {{ text: 'TRINCABOTZ', type: 'red' }}] }},
        {{ parts: [{{ text: 'FALE COM A', type: 'white' }}, {{ text: 'CAPITANIA', type: 'red' }}] }},
        {{ parts: [{{ text: 'AGENDE UMA', type: 'white' }}, {{ text: 'VISITA', type: 'red' }}] }},
        {{ parts: [{{ text: 'SEJA UM', type: 'white' }}, {{ text: 'PARCEIRO', type: 'red' }}] }}
      ], 3900, 8100);
      createGlitchRotator('title-glitch-equipe', [
        {{ parts: [{{ text: 'PROCESSO SELETIVO & TRAINEE', type: 'white' }}] }},
        {{ parts: [{{ text: 'VEM SER', type: 'white' }}, {{ text: 'TRINCA!', type: 'red' }}] }},
        {{ parts: [{{ text: 'SE INSCREVA NO', type: 'white' }}, {{ text: 'PS', type: 'red' }}] }}
      ], 3700, 7900);
    }})();

    // Mobile dock active state is synchronized via window.ativarPagina(pagina, origem) in initSpaRouter.

    // ==========================================
    // THEME ENGINE (THEME_ENGINE_SPEC)
    // Tri-modal: 'dark' (Noite/Padrão), 'midnight' (OLED/True Black), 'light' (Claro)
    // ==========================================
    const THEMES = ['dark', 'midnight', 'light'];
    const THEME_NAMES = {{
      dark: 'Noite',
      midnight: 'OLED',
      light: 'Claro'
    }};
    const THEME_ICONS = {{
      dark: '{SVG_MOON}',
      midnight: '{SVG_ECLIPSE}',
      light: '{SVG_SUN}'
    }};
    const THEME_BAR_COLORS = {{
      dark: '#0E1221',
      midnight: '#000000',
      light: '#F6F8FA'
    }};

    let currentAppTheme = 'dark';

    function applyAppTheme(theme, save) {{
      if (!THEMES.includes(theme)) theme = 'dark';
      currentAppTheme = theme;
      const b = document.body;
      const d = document.documentElement;

      b.classList.remove('theme-dark', 'theme-midnight', 'theme-light', 'dark');
      d.classList.remove('theme-dark', 'theme-midnight', 'theme-light', 'dark');

      if (theme === 'midnight') {{
        b.classList.add('dark', 'theme-dark', 'theme-midnight');
        d.classList.add('dark', 'theme-dark', 'theme-midnight');
      }} else if (theme === 'light') {{
        b.classList.add('theme-light');
        d.classList.add('theme-light');
      }} else {{
        b.classList.add('dark', 'theme-dark');
        d.classList.add('dark', 'theme-dark');
      }}

      const icon = document.getElementById('theme-toggle-icon');
      const label = document.getElementById('theme-toggle-label');
      const btn = document.getElementById('theme-toggle-btn');
      if (icon) icon.innerHTML = THEME_ICONS[theme];
      if (label) label.textContent = THEME_NAMES[theme];
      if (btn) btn.setAttribute('title', 'Tema atual: ' + THEME_NAMES[theme] + ' (Clique para alternar)');

      const meta = document.getElementById('meta-theme-color');
      if (meta) meta.setAttribute('content', THEME_BAR_COLORS[theme]);

      const footerThemeEl = document.getElementById('footer-active-theme');
      if (footerThemeEl) {{
        const themeLabel = theme === 'midnight' ? 'Meia-noite (OLED)' : THEME_NAMES[theme];
        footerThemeEl.textContent = 'Tema ativo: ' + themeLabel;
      }}

      if (save) {{
        try {{
          localStorage.setItem('tb_theme', theme);
        }} catch(e) {{}}
        if (typeof window.announceA11yStatus === 'function') {{
          window.announceA11yStatus('Tema alterado para ' + THEME_NAMES[theme] + '.');
        }}
      }}
      window.dispatchEvent(new CustomEvent('trinca:theme-changed'));
    }}

    function cycleAppTheme() {{
      const idx = THEMES.indexOf(currentAppTheme);
      const nextTheme = THEMES[(idx + 1) % THEMES.length];
      applyAppTheme(nextTheme, true);
    }}

    (function initThemeEngine() {{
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
    const LANG_CODES = {{ pt: 'BR', en: 'EN', es: 'ES' }};
    const LANG_HTML = {{ pt: 'pt-BR', en: 'en', es: 'es' }};
    const LANG_TITLES = {{
      pt: 'Idioma: Português BR (Clique para alternar)',
      en: 'Language: English (Click to toggle)',
      es: 'Idioma: Español (Haga clic para cambiar)'
    }};

    let currentAppLang = 'pt';

    const MODAL_I18N = {{
      pt: {{
        specs: 'Informações Técnicas Oficiais',
        stats_title: 'Estatísticas Oficiais · Tapout & RoboCore',
        sources_label: 'Fontes Oficiais:',
        stat_record: 'Retrospecto',
        stat_ko: 'Nocautes (KO/TKO)',
        stat_podiums: 'Pódios & Medalhas',
        stat_fights: 'Lutas Oficiais',
        stat_events: 'Eventos / Provas',
        stat_best: 'Destaque Registrado',
        stat_rank_rc: 'Ranking RoboCore',
        stat_rank_tapout: 'Ranking Elo Tapout',
        stat_elo: 'Elo Tapout',
        btn_view_3d: 'Ver em 3D',
        btn_view_3d_soon: 'Ver em 3D · Em Breve',
        btn_view_3d_disabled_hint: 'Modelo 3D deste robô ainda não disponível',
        badge_retired: 'Aposentado'
      }},
      en: {{
        specs: 'Official Technical Specifications',
        stats_title: 'Official Stats · Tapout & RoboCore',
        sources_label: 'Official Sources:',
        stat_record: 'Record',
        stat_ko: 'Knockouts (KO/TKO)',
        stat_podiums: 'Podiums & Medals',
        stat_fights: 'Official Fights',
        stat_events: 'Events / Trials',
        stat_best: 'Recorded Highlight',
        stat_rank_rc: 'RoboCore Ranking',
        stat_rank_tapout: 'Tapout Elo Ranking',
        stat_elo: 'Tapout Elo',
        btn_view_3d: 'View in 3D',
        btn_view_3d_soon: 'View in 3D · Coming Soon',
        btn_view_3d_disabled_hint: '3D model for this robot is not yet available',
        badge_retired: 'Retired'
      }},
      es: {{
        specs: 'Especificaciones Técnicas Oficiales',
        stats_title: 'Estadísticas Oficiales · Tapout & RoboCore',
        sources_label: 'Fuentes Oficiales:',
        stat_record: 'Historial',
        stat_ko: 'Nocauts (KO/TKO)',
        stat_podiums: 'Podios y Medallas',
        stat_fights: 'Combates Oficiales',
        stat_events: 'Eventos / Pruebas',
        stat_best: 'Destaque Registrado',
        stat_rank_rc: 'Ranking RoboCore',
        stat_rank_tapout: 'Ranking Elo Tapout',
        stat_elo: 'Elo Tapout',
        btn_view_3d: 'Ver en 3D',
        btn_view_3d_soon: 'Ver en 3D · Próximamente',
        btn_view_3d_disabled_hint: 'El modelo 3D de este robot aún no está disponible',
        badge_retired: 'Retirado'
      }}
    }};

    const I18N = {{
      pt: {{
        nav_home: 'Início',
        nav_about: 'Sobre',
        nav_projects: 'Projetos',
        nav_actions: 'Eventos',
        nav_contact: 'Contato',
        hero_btn_contact: 'Contato',
        contact_eyebrow: '06 · CANAIS DE COMUNICAÇÃO',
        dock_contact: 'Contato',
        nav_partnerships: 'Parcerias',
        nav_team: 'PS',
        dock_team: 'PS',
        about_areas_eyebrow: 'ESTRUTURA TÉCNICA · TRÊS FRENTES DE ATUAÇÃO',
        about_areas_title: 'Como nos Organizamos: Nossas Três Áreas',
        hero_principles_eyebrow: 'DIRETRIZES FUNDAMENTAIS · DESDE 2004',
        hero_principles_title: 'NOSSOS PRINCÍPIOS',
        principle_tab_mission: 'Missão',
        principle_tab_vision: 'Visão',
        principle_tab_values: 'Valores',
        mission_subtitle: 'Propósito Central',
        mission_title: 'Nossa Missão',
        mission_desc: 'Projetar, construir e pilotar robôs de alto desempenho para competições nacionais e internacionais, aplicando na prática os conhecimentos de engenharia e gestão. Fomentamos a capacitação técnica contínua e a formação humana de excelência para os estudantes da UFCI-MG (antigo CEFET-MG).',
        vision_subtitle: 'Direção e Futuro',
        vision_title: 'Nossa Visão',
        vision_desc: 'Consolidar o Trincabotz como uma das principais referências mundiais em robótica de combate e modalidades autônomas, levando o nome da universidade e da engenharia brasileira aos mais prestigiados pódios globais.',
        values_subtitle: 'Cultura Operacional',
        values_title: 'Nossos Valores',
        val_1_title: 'Engenharia Prática',
        value_1: 'Aprender na prática desde o primeiro dia, transformando teoria de sala de aula em protótipos de arena.',
        val_2_title: 'Trabalho em Equipe',
        value_2: 'Sinergia e colaboração integral entre Mecânica, Eletrônica e Gestão para superar desafios complexos.',
        val_3_title: 'Capacitação Contínua',
        value_3: 'Treinamento constante e transmissão de conhecimento entre gerações de membros da equipe.',
        val_4_title: 'Segurança Inegociável',
        value_4: 'Rigor absoluto em bancada e arena, operando com baterias de alta potência, armas e usinagem pesada.',
        hero_divisions_eyebrow: 'ESTRUTURA OPERACIONAL · ESPECIALIZAÇÃO TÉCNICA',
        hero_divisions_title: 'NOSSAS DIVISÕES',
        hero_divisions_desc: 'Nossa equipe é organizada em áreas especializadas e sinérgicas, cada uma focada em etapas críticas para o projeto, manufatura e vitória dos protótipos em arena:',
        div_mec_title: 'Mecânica',
        div_mec_sub: 'CAD, FEA & Manufatura Mecânica',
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
        hero_journey_btn_sponsors: 'Seja um Apoiador',
        hero_journey_btn_contact: 'Fale Conosco',
                about_areas_desc: 'O Trincabotz é dividido em três frentes principais integradas e complementares. Cada membro atua diretamente em projetos multidisciplinares com equipamentos de precisão, simuladores de ponta e metodologias profissionais da indústria:',
        nav_partner_cta: 'Nos Apoie',
        nav_member_cta: 'Seja Membro',
        hero_badge: 'UFCI-MG · NÚCLEO DE ENGENHARIA APLICADA A COMPETIÇÕES · DESDE 2004',
        hero_eyebrow: '#GoTrinca',
        hero_title_1: 'ENGENHARIA',
        hero_title_2: 'DE COMBATE & AUTONOMIA',
        hero_desc: 'Equipe de robótica aplicada à competição da UFCI-MG (antigo CEFET-MG). Projetamos e construímos robôs de diversas categorias unindo pesquisa, manufatura avançada, formação técnica e muito amor pelo esporte!',
        hero_btn_projects: 'Ver Projetos',
        hero_btn_partnership: 'Proposta de Parceria',
        hero_btn_youtube: 'Canal no YouTube',
        hero_reel_badge: 'COMBATE',
        hero_reel_mute: 'Mudo',
        hero_reel_sound_on: 'Desativar Som',
        hero_reel_sound_off: 'Ativar Som',
        metric_1_label: 'Desde',
        metric_1_val: '2004',
        metric_1_sub: 'Fomentando o cenário em Minas e no mundo!',
        metric_2_label: 'Premiações',
        metric_2_val: '+100 Pódios',
        metric_2_sub: 'Competições nacionais e internacionais',
        metric_3_label: 'Em 20 anos',
        metric_3_val: '+40 robôs',
        metric_3_sub: 'Combate, autônomos e RC',
        metric_4_label: 'Alcance Digital',
        metric_4_val: '+23.500',
        metric_4_sub: 'Visualizações / Mês',
        about_eyebrow: '01 · HISTÓRIA & ESTRUTURA',
        about_title_1: 'DUAS DÉCADAS DE',
        about_title_2: 'ENGENHARIA APLICADA',
        about_desc: 'Fundado em 2004 na UFCI-MG (antigo CEFET-MG), o Trincabotz consolida conhecimentos acadêmicos em projetos mecânicos, firmware embarcado e gestão industrial.',
        about_card1_tag: 'Infraestrutura',
        about_card1_title: 'Usinagem, Materiais e Simulação',
        about_card1_p1: 'No combate de robôs e em pistas de alta velocidade, forças mecânicas e acelerações extremas exigem rigor de projeto. Cada peça é modelada em SolidWorks, simulada por análise de elementos finitos (FEA) e usinada em ligas de alta tenacidade como Hardox 450/500, Titânio Ti-6Al-4V e Alumínio aeronáutico 7075-T6.',
        about_card1_p2: 'Vinculada ao Departamento de Engenharia de Materiais (DEMAT) e ao Núcleo de Engenharia Aplicada a Competições (NEAC) da UFCI-MG (antigo CEFET-MG), a equipe integra estudantes de graduação e ensino técnico que desenvolvem competências práticas voltadas para a indústria de ponta.',
        about_card2_tag: 'Capitania Geral',
        about_card2_role: 'Engenharia Elétrica · UFCI-MG',
        about_card2_quote: '"Integramos as frentes de Mecânica, Eletrônica e Gestão com foco em transferência de conhecimento entre gerações de membros e desempenho da equipe."',
        about_card2_since: 'Membro desde 2024',
        about_card2_term: 'Gestão 2024-2026',
        proj_eyebrow: '02 · PROJETOS TÉCNICOS',
        proj_title_1: 'CATÁLOGO DE ENGENHARIA',
        proj_title_combate: 'COMBATE',
        proj_title_2: ', AUTÔNOMOS, RC E HARDWARE',
        proj_desc: 'Alguns dos projetos desenvolvidos pela equipe ao longo de mais de 20 anos de aprendizado.',
        search_ph: 'Buscar robô, categoria, modalidade... (/)',
        filter_all: 'Todos ({count_all})',
        filter_combat: 'Combate ({count_combate})',
        filter_autonomous: 'Autônomos ({count_autonomos})',
        filter_sumo: 'Sumô ({count_sumo})',
        filter_hockeys: 'Hockeys ({count_hockeys})',
        filter_hardware: 'Hardware ({count_hardware})',
        feat_badge: 'Projeto em Destaque',
        feat_sub: 'Odometria, Fusão Sensorial & Mapeamento',
        feat_desc: 'Seguidor de Linha Pro · Microcontrolador STM32G473VET6 (ARM Cortex-M4, 170 MHz)',
        feat_btn_details: 'Detalhes Técnicos',
        feat_bento_1_title: '01 · Sensores de Pista',
        feat_bento_1_desc: '15 sensores de reflectância frontais para leitura da pista e sensores laterais esquerdo e direito para marcações de curva, início e fim.',
        feat_bento_2_title: '02 · Odometria & Fusão Sensorial',
        feat_bento_2_desc: 'Encoders magnéticos MA702 acoplados ao eixo dos motores combinados à IMU LSM6DSRX para cálculo contínuo de posição, orientação e velocidade.',
        feat_bento_3_title: '03 · Mapeamento & Modo Corrida',
        feat_bento_3_desc: 'Grava os pontos de trajetória na memória Flash interna durante o mapeamento para calcular velocidades por seção e correr sem leitura direta da linha.',
        feat_bento_4_title: '04 · Telemetria & Evolução',
        feat_bento_4_desc: 'Comunicação e captura de dados via módulo Bluetooth integrado por UART, com arquitetura preparada para futura integração de sistema de sucção.',
        card_class_limit: 'Limite da Categoria',
        card_modality: 'Modalidade',
        card_history: 'Histórico Oficial',
        badge_retired: 'Aposentado',
        empty_projects_text: 'Nenhum projeto registrado nesta categoria',
        empty_projects_btn: 'Exibir catálogo completo ({count_all})',
        ev_filter_all: 'Todos ({ev_count_all})',
        ev_filter_competicoes: 'Competições ({ev_count_competicoes})',
        ev_filter_acoes: 'Ações Sociais ({ev_count_acoes})',
        ev_filter_eventos: 'Eventos ({ev_count_eventos})',
        ev_search_ph: 'Buscar competição, ação social, ano ou local...',
        ev_card_date: 'Data · Edição',
        ev_card_highlight: 'Destaque',
        ev_empty_text: 'Nenhum evento encontrado para este filtro',
        ev_empty_btn: 'Exibir todos os registros ({ev_count_all})',
        actions_eyebrow: '03 · EXTENSÃO & EVENTOS',
        actions_title_1: 'AÇÕES SOCIAIS',
        actions_title_2: '& EVENTOS',
        actions_desc: 'Palestras em escola, aulas temáticas, eventos, competições, visitas técnicas e outras ações voltadas pro viés social e educacional da robótica no Brasil e no mundo!',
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
        action_3_cat: 'Divulgação Científica · Semana de C&T UFCI-MG',
        action_3_title: 'Mostras Técnicas e Oficinas Abertas',
        action_3_desc: 'Abertura das oficinas e laboratórios para a comunidade acadêmica e visitantes, com demonstrações de controle de motores brushless, sensores e conformação de materiais.',
        action_3_m1: '+2.000 Visitantes',
        action_3_m2: '32 Horas de Oficinas',
        part_eyebrow: '04 · PARCERIAS INSTITUCIONAIS',
        part_title_1: 'APOIE O DESENVOLVIMENTO',
        part_title_2: 'E O ACESSO À ROBÓTICA!',
        part_desc: 'Não atuamos com orçamentos comerciais; construímos parcerias com empresas que buscam visibilidade técnica em competições e acesso direto aos estudantes de engenharia da UFCI-MG (antigo CEFET-MG).',
        part_callout_title: 'Documentação Oficial de Parceria',
        part_callout_desc: 'Acesse a proposta completa com detalhamento de contrapartidas, alcance nas redes (+23.500 visualizações) e cotas.',
        part_btn_prop: 'Proposta 2025 (PDF)',
        part_btn_media: 'Mídia Kit (PDF)',
        impact_eyebrow: 'CONQUISTAS & IMPACTO · RETORNO GARANTIDO',
        impact_main_title: 'Por que Apoiar o Trincabotz?',
        impact_subtitle: 'Histórico comprovado de pódios nacionais e internacionais, ampla visibilidade técnica e acesso direto aos melhores talentos da engenharia.',
        impact_c1_title: 'Visibilidade Nacional e Internacional',
        impact_c1_desc: 'Sua marca será vista em competições nacionais e internacionais, alcançando milhares de pessoas do meio acadêmico, industrial e profissional.',
        impact_c2_title: 'Networking Qualificado',
        impact_c2_desc: 'Acesso direto a estudantes talentosos de engenharia e futuros profissionais das áreas mecânica, elétrica, computação e materiais da UFCI-MG.',
        impact_c3_title: 'Retorno de Investimento',
        impact_c3_desc: 'Associação com inovação de alto nível, manufatura avançada e excelência acadêmica que agrega valor imediato à reputação da sua empresa.',
        impact_c4_title: 'Associação com o Sucesso',
        impact_c4_desc: 'Seja parte de uma equipe campeã nacional com mais de 53 pódios na RoboCore, dobradinha histórica na Campus Party e bronze mundial na RoboGames (EUA).',
        cota_select_btn: 'Apoiar',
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
        cota_4_desc: 'Logomarca adesivada diretamente nos robôs de combate em arena (Astérion, Cáragor, F-18).',
        cota_4_b1: 'Benefícios Prata',
        cota_4_b2: 'Logo nas armaduras',
        cota_4_b3: 'Posição na camisa',
        cota_5_tag: '05 · Diamante Master',
        cota_5_val: 'A partir R$ 16k',
        cota_5_name: 'Naming Rights',
        cota_5_desc: 'Parceria estratégica máxima com naming rights de projetos e recrutamento prioritário na UFCI-MG.',
        cota_5_b1: 'Benefícios Ouro',
        cota_5_b2: 'Naming rights de robô',
        cota_5_b3: 'Acesso a talentos',
        contact_corp_tag: 'Contato Corporativo',
        contact_corp_title: 'Fale com a Capitania',
        contact_corp_desc: 'Agende uma visita técnica à equipe na UFCI-MG (antigo CEFET-MG) ou uma reunião com a capitania para alinhar formas de apoio, ações sociais, visitas técnicas e outros assuntos.',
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
        form_success_msg: 'Proposta enviada com sucesso. A capitania do Trincabotz entrará em contato em breve.',
        team_eyebrow: '05 · PROCESSO SELETIVO',
        team_title_1: 'PROCESSO SELETIVO',
        team_title_2: '& PROGRAMA TRAINEE',
        team_desc: 'Capacitação semestral intensiva para discentes dos cursos técnicos e de graduação da UFCI-MG (antigo CEFET-MG). Venha projetar robôs campeões!',
        div_1_tag: 'Núcleo 01',
        softwares_taught_label: 'Softwares Ensinados',
        div_1_title: 'Mecânica',
        div_1_sub: 'CAD, FEA, Usinagem & Resistência',
        div_1_desc: "Modelagem 3D em SolidWorks, análise por elementos finitos, dimensionamento de eixos e mancais, cortes CNC a jato d'água e soldagem TIG em aços de alta resistência, ligas especiais e polímeros industriais, com direito a certificações profissionais CSWA e CSWP da Dassault Systèmes.",
        div_2_tag: 'Núcleo 02',
        div_2_title: 'Eletrônica',
        div_2_sub: 'PCBs, Firmware & Potência',
        div_2_desc: 'Projeto de placas de circuito impresso multicamadas, firmware em C/C++ para STM32, dimensionamento de pontes H de alta corrente e segurança em baterias LiPo.',
        div_3_tag: 'Núcleo 03',
        div_3_title: 'Gestão & Mídia',
        div_3_sub: 'Parcerias & Operações',
        div_3_desc: 'Captação de apoios industriais, prestação de contas, produção audiovisual dos combates, gestão de logística e cronograma de torneios.',
        ps_eyebrow: 'Processo Seletivo Semestral · UFCI-MG',
        ps_title: 'Ingresse na Equipe de Competição',
        ps_desc: 'Processo voltado a discentes dos cursos técnicos e de graduação da UFCI-MG (antigo CEFET-MG). O programa capacita o trainee nos fundamentos da engenharia mecânica, eletrônica e de projetos antes da atuação nas arenas.',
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
        footer_desc: 'Equipe de Robótica de Competição do UFCI-MG (antigo CEFET-MG). Vinculada ao NEAC e ao DEMAT. Fundada em 2004.',
        footer_nav_title: 'Navegação',
        footer_contact_title: 'Contato & Localização',
        footer_rights: '© 2026 Equipe Trincabotz UFCI-MG. Todos os direitos reservados.',
        footer_back_top: 'Voltar ao Topo',
        dock_home: 'Início',
        dock_about: 'Sobre',
        dock_robots: 'Robôs',
        dock_actions: 'Ações',
        dock_support: 'Apoio',
        dock_team: 'Equipe',
        cmd_btn_label: 'Buscar',
        cmd_placeholder: 'Buscar seções, robôs, ações ou termos... (Ctrl+K)',
        cmd_hint_nav: '↑↓ Navegar · ↵ Executar · ESC Fechar',
        footer_legal: 'Termos de Uso & Privacidade (LGPD)',
        footer_a11y: 'Acessibilidade & Conformidade WCAG 2.2 AA',
        footer_a11y_short: 'Acessibilidade (WCAG)',
        skip_to_main: 'Pular para o conteúdo principal',
        lbl_search_projects: 'Buscar robô, categoria ou modalidade',
        lbl_tier_select: 'Selecionar Cota de Parceria',
        legal_print_btn: 'Imprimir / PDF'
      }},
      en: {{
        nav_home: 'Home',
        nav_about: 'About',
        nav_projects: 'Projects',
        nav_actions: 'Events',
        nav_contact: 'Contact',
        hero_btn_contact: 'Contact',
        contact_eyebrow: '06 · CONTACT & CHANNELS',
        dock_contact: 'Contact',
        nav_partnerships: 'Partnerships',
        nav_team: 'Recruitment',
        nav_partner_cta: 'Support Us',
        nav_member_cta: 'Join Team',
        hero_badge: 'UFCI-MG · COMPETITIVE APPLIED ENGINEERING CENTER · SINCE 2004',
        hero_eyebrow: '#GoTrinca',
        hero_title_1: 'COMBAT & AUTONOMOUS',
        hero_title_2: 'ROBOTIC ENGINEERING',
        hero_desc: 'UFCI-MG (formerly CEFET-MG) competitive robotics team. We design and build combat robots with high-strength alloys and millimeter-precision autonomous vehicles, uniting applied research, advanced manufacturing, and technical training.',
        hero_btn_projects: 'Explore Projects',
        hero_btn_partnership: 'Partnership Proposal',
        hero_btn_youtube: 'YouTube Channel',
        hero_reel_badge: 'COMBAT',
        hero_reel_mute: 'Mute',
        hero_reel_sound_on: 'Mute Audio',
        hero_reel_sound_off: 'Unmute Audio',
        metric_1_label: 'Since',
        metric_1_val: '2004',
        metric_1_sub: 'Fostering robotics in Minas Gerais and worldwide!',
        metric_2_label: 'Awards',
        metric_2_val: '100+ Podiums',
        metric_2_sub: 'Competições nacionais e internacionais',
        metric_3_label: 'Over 20 years',
        metric_3_val: '+40 robots',
        metric_3_sub: 'Combat, autonomous & RC',
        metric_4_label: 'Digital Reach',
        metric_4_val: '23,500+',
        metric_4_sub: 'Views / Month',
        about_eyebrow: '01 · HISTORY & STRUCTURE',
        about_title_1: 'TWO DECADES OF',
        about_title_2: 'APPLIED ENGINEERING',
        about_desc: 'Founded in 2004 at UFCI-MG (formerly CEFET-MG), Trincabotz consolidates academic knowledge into mechanical projects, embedded firmware, and industrial management.',
        about_card1_tag: 'Infrastructure',
        about_card1_title: 'Machining, Materials & Simulation',
        about_card1_p1: 'In robot combat and high-speed tracks, extreme mechanical forces and accelerations demand design rigor. Every part is modeled in SolidWorks, simulated via finite element analysis (FEA), and machined in high-toughness alloys such as Hardox 450/500, Titanium Ti-6Al-4V, and aerospace Aluminum 7075-T6.',
        about_card1_p2: 'Affiliated with the Department of Materials Engineering (DEMAT) and the Competitive Applied Engineering Center (NEAC) of UFCI-MG (formerly CEFET-MG), the team integrates undergraduate and technical students developing hands-on skills for advanced industry.',
        about_card2_tag: 'Team Captaincy',
        about_card2_role: 'Electrical Engineering · UFCI-MG',
        about_card2_quote: '"We integrate Mechanical, Electronic, and Management fronts with a focus on knowledge transfer across member generations and bench performance."',
        about_card2_since: 'Member since 2024',
        about_card2_term: 'Term 2024-2026',
        proj_eyebrow: '02 · TECHNICAL PROJECTS',
        proj_title_1: 'ENGINEERING CATALOG',
        proj_title_combate: 'COMBAT',
        proj_title_2: ', AUTONOMY & HARDWARE',
        proj_desc: 'Projects engineered at Trincabotz workbench, classified by weight limits, impact requirements, and control algorithms.',
        search_ph: 'Search robot, category, class... (/)',
        filter_all: 'All ({count_all})',
        filter_combat: 'Combat ({count_combate})',
        filter_autonomous: 'Autonomous ({count_autonomos})',
        filter_sumo: 'Sumo ({count_sumo})',
        filter_hockeys: 'Hockeys ({count_hockeys})',
        filter_hardware: 'Hardware ({count_hardware})',
        feat_badge: 'Featured Project',
        feat_sub: 'Odometry, Sensor Fusion & Mapping',
        feat_desc: 'Line Follower Pro · STM32G473VET6 Microcontroller (ARM Cortex-M4, 170 MHz)',
        feat_btn_details: 'Technical Specs',
        feat_bento_1_title: '01 · Track Sensors',
        feat_bento_1_desc: '15 front reflectance sensors for line reading plus left and right side sensors for curve, start, and finish markers.',
        feat_bento_2_title: '02 · Odometry & Sensor Fusion',
        feat_bento_2_desc: 'MA702 magnetic encoders on motor shafts combined with an LSM6DSRX IMU for continuous position, orientation, and velocity computation.',
        feat_bento_3_title: '03 · Mapping & Race Mode',
        feat_bento_3_desc: 'Stores trajectory points in internal Flash memory during mapping to compute section speeds and run without directly reading the line.',
        feat_bento_4_title: '04 · Telemetry & Evolution',
        feat_bento_4_desc: 'Integrated Bluetooth module via UART for communication and data logging, prepared for future suction system integration.',
        card_class_limit: 'Class Limit',
        card_modality: 'Category',
        card_history: 'Official Record',
        badge_retired: 'Retired',
        empty_projects_text: 'No projects found in this category',
        empty_projects_btn: 'Show complete catalog ({count_all})',
        ev_filter_all: 'All ({ev_count_all})',
        ev_filter_competicoes: 'Competitions ({ev_count_competicoes})',
        ev_filter_acoes: 'Social Outreach ({ev_count_acoes})',
        ev_filter_eventos: 'Events ({ev_count_eventos})',
        ev_search_ph: 'Search competition, outreach, year or venue...',
        ev_card_date: 'Date · Edition',
        ev_card_highlight: 'Highlight',
        ev_empty_text: 'No events found for this filter',
        ev_empty_btn: 'Show all records ({ev_count_all})',
        actions_eyebrow: '03 · OUTREACH & EVENTS',
        actions_title_1: 'SOCIAL ACTIONS',
        actions_title_2: '& EVENTS',
        actions_desc: 'School lectures, themed classes, events, competitions, technical visits, and other initiatives focused on the social and educational outreach of robotics in Brazil and worldwide!',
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
        action_3_cat: 'Science Outreach · UFCI-MG S&T Week',
        action_3_title: 'Technical Exhibitions & Open Workbench',
        action_3_desc: 'Opening the laboratory workbench to students and visitors, with live demos of brushless motor control, sensor telemetry, and materials testing.',
        action_3_m1: '2,000+ Visitors',
        action_3_m2: '32 Workshop Hours',
        part_eyebrow: '04 · INSTITUTIONAL PARTNERSHIPS',
        part_title_1: 'SUPPORT THE DEVELOPMENT',
        part_title_2: 'AND ACCESS TO ROBOTICS!',
        part_desc: 'We do not operate with commercial markups; we build partnerships with organizations seeking technical brand visibility and direct recruiting access to UFCI-MG (formerly CEFET-MG) engineering talent.',
        part_callout_title: 'Official Partnership Documentation',
        part_callout_desc: 'Access the comprehensive proposal with deliverable breakdowns, digital audience reach (23,500+ views), and tier allocations.',
        part_btn_prop: '2025 Proposal (PDF)',
        part_btn_media: 'Media Kit (PDF)',
        impact_eyebrow: 'ACHIEVEMENTS & IMPACT · GUARANTEED RETURN',
        impact_main_title: 'Why Support Trincabotz?',
        impact_subtitle: 'Proven track record of national and international podiums, wide technical visibility, and direct access to top engineering talents.',
        impact_c1_title: 'National & International Visibility',
        impact_c1_desc: 'Your brand will be featured in national and world-class competitions, reaching thousands of students, researchers, and industry professionals.',
        impact_c2_title: 'Qualified Networking',
        impact_c2_desc: 'Direct pipeline to gifted engineering students and future professionals in mechanical, electrical, computer, and materials disciplines at UFCI-MG.',
        impact_c3_title: 'Return on Investment',
        impact_c3_desc: "Association with cutting-edge innovation, advanced machining, and academic excellence that elevates your organization's brand reputation.",
        impact_c4_title: 'Association with Success',
        impact_c4_desc: 'Join a nationally decorated team with 53+ RoboCore podiums, historic 1st-2nd Campus Party finish, and world bronze at RoboGames (USA).',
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
        cota_4_desc: 'Direct logo placement on combat robot armor inside battle arenas (Astérion, Cáragor, F-18).',
        cota_4_b1: 'Silver perks',
        cota_4_b2: 'Logo on robot armor',
        cota_4_b3: 'Jersey prominence',
        cota_5_tag: '05 · Diamond Master',
        cota_5_val: 'From R$ 16k',
        cota_5_name: 'Naming Rights',
        cota_5_desc: 'Ultimate strategic support with robot naming rights and priority talent recruiting at UFCI-MG.',
        cota_5_b1: 'Gold perks',
        cota_5_b2: 'Robot naming rights',
        cota_5_b3: 'Priority hiring access',
        contact_corp_tag: 'Corporate Contact',
        contact_corp_title: 'Contact the Captaincy',
        contact_corp_desc: 'Schedule a technical visit to our UFCI-MG (formerly CEFET-MG) workshop or a meeting with our captaincy to explore financial or in-kind support.',
        form_title: 'Submit a Partnership Proposal',
        form_sub: 'Fill in the form to receive our full dossier and arrange a technical meeting.',
        form_ph_company: 'Company Name *',
        form_ph_rep: 'Contact Name or Title *',
        form_ph_email: 'Corporate Email *',
        form_ph_msg: "Briefly describe your company's support interest...",
        opt_cota_dia: 'Diamond Tier (From R$ 16k)',
        opt_cota_gold: 'Gold Tier (R$ 8k to 16k)',
        opt_cota_silver: 'Silver Tier (R$ 4k to 8k)',
        opt_cota_bronze: 'Bronze Tier (R$ 1.5k to 4k)',
        opt_cota_supp: 'Supporter Tier (Up to R$ 1.5k)',
        opt_cota_mat: 'Barter: Hardox Steel, Titanium or Aluminum',
        opt_cota_cnc: 'Barter: CNC Machining or Waterjet Cutting',
        opt_cota_elec: 'Barter: Electronics, PCBs & Batteries',
        form_submit_btn: 'Submit Request',
        form_success_msg: 'Proposal submitted successfully. Trincabotz captaincy will reach out shortly.',
        team_eyebrow: '05 · RECRUITMENT',
        team_title_1: 'RECRUITMENT PROCESS',
        team_title_2: '& TRAINEE PROGRAM',
        team_desc: 'Semester-based intensive training program for technical and undergraduate students at UFCI-MG (formerly CEFET-MG). Join us to build champion combat robots!',
        div_1_tag: 'Division 01',
        softwares_taught_label: 'Taught Software',
        div_1_title: 'Mechanics',
        div_1_sub: 'CAD, FEA, Machining & Toughness',
        div_1_desc: '3D modeling in SolidWorks, finite element simulation, shaft and bearing sizing, CNC waterjet cutting, and TIG welding on armor steels, including access to Dassault Systèmes CSWA and CSWP professional certifications.',
        div_2_tag: 'Division 02',
        div_2_title: 'Electronics',
        div_2_sub: 'PCBs, Firmware & Power Systems',
        div_2_desc: 'Multi-layer PCB design, C/C++ firmware on STM32 microcontrollers, high-current H-bridge sizing, and LiPo battery safety engineering.',
        div_3_tag: 'Division 03',
        div_3_title: 'Management & Media',
        div_3_sub: 'Partnerships & Operations',
        div_3_desc: 'Corporate support procurement, financial accounting, fight video production, logistics management, and tournament scheduling.',
        ps_eyebrow: 'Semester Recruitment · UFCI-MG',
        ps_title: 'Join Our Competition Workbench',
        ps_desc: 'Recruitment open to UFCI-MG (formerly CEFET-MG) technical and undergraduate students. The trainee program teaches core mechanical, electronics, and design engineering principles before arena deployment.',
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
        footer_desc: 'Competitive Robotics Team of the UFCI-MG (formerly CEFET-MG). Linked to NEAC and DEMAT. Founded in 2004.',
        footer_nav_title: 'Navigation',
        footer_contact_title: 'Contact & Location',
        footer_rights: '© 2026 Trincabotz UFCI-MG Team. All rights reserved.',
        footer_back_top: 'Back to Top',
        dock_home: 'Home',
        dock_about: 'About',
        dock_robots: 'Robots',
        dock_actions: 'Events',
        dock_support: 'Support',
        dock_team: 'PS',
        cmd_btn_label: 'Search',
        cmd_placeholder: 'Search sections, robots, actions or legal... (Ctrl+K)',
        cmd_hint_nav: '↑↓ Navigate · ↵ Run · ESC Close',
        footer_legal: 'Terms of Use & Privacy (LGPD)',
        footer_a11y: 'Accessibility & WCAG 2.2 AA Conformance',
        footer_a11y_short: 'Accessibility (WCAG)',
        skip_to_main: 'Skip to main content',
        lbl_search_projects: 'Search robot, category or class',
        lbl_tier_select: 'Select Partnership Tier',
        legal_print_btn: 'Print / PDF'
      }},
      es: {{
        nav_home: 'Inicio',
        nav_about: 'Acerca',
        nav_projects: 'Proyectos',
        nav_actions: 'Eventos',
        nav_contact: 'Contacto',
        hero_btn_contact: 'Contacto',
        contact_eyebrow: '06 · CANALES DE CONTACTO',
        dock_contact: 'Contacto',
        nav_partnerships: 'Alianzas',
        nav_team: 'PS',
        nav_partner_cta: 'Apóyanos',
        nav_member_cta: 'Únete',
        hero_badge: 'UFCI-MG · NÚCLEO DE INGENIERÍA APLICADA A COMPETENCIAS · DESDE 2004',
        hero_eyebrow: '#GoTrinca',
        hero_title_1: 'INGENIERÍA',
        hero_title_2: 'DE COMBATE & AUTONOMÍA',
        hero_desc: 'Equipo de robótica de competencia de la UFCI-MG (antes CEFET-MG). Diseñamos y construimos robots de combate en aleaciones avanzadas y diversos materiales, además de vehículos autónomos de precisión milimétrica, uniendo investigación aplicada, manufactura avanzada y formación técnica.',
        hero_btn_projects: 'Ver Proyectos',
        hero_btn_partnership: 'Propuesta de Alianza',
        hero_btn_youtube: 'Canal de YouTube',
        hero_reel_badge: 'COMBATE',
        hero_reel_mute: 'Silenciar',
        hero_reel_sound_on: 'Desactivar Sonido',
        hero_reel_sound_off: 'Activar Sonido',
        metric_1_label: 'Desde',
        metric_1_val: '2004',
        metric_1_sub: '¡Impulsando la robótica en Minas Gerais y el mundo!',
        metric_2_label: 'Premios',
        metric_2_val: '+100 Podios',
        metric_2_sub: 'Competições nacionais e internacionais',
        metric_3_label: 'En 20 años',
        metric_3_val: '+40 robots',
        metric_3_sub: 'Combate, autónomos y RC',
        metric_4_label: 'Alcance Digital',
        metric_4_val: '+23.500',
        metric_4_sub: 'Vistas / Mes',
        about_eyebrow: '01 · HISTORIA Y ESTRUCTURA',
        about_title_1: 'DOS DÉCADAS DE',
        about_title_2: 'INGENIERÍA APLICADA',
        about_desc: 'Fundada en 2004 en la UFCI-MG (antes CEFET-MG), Trincabotz consolida conocimientos académicos en proyectos mecánicos, firmware embebido y gestión industrial.',
        about_card1_tag: 'Infraestructura',
        about_card1_title: 'Mecanizado, Materiales y Simulación',
        about_card1_p1: 'En el combate de robots y pistas de alta velocidad, las fuerzas mecánicas y aceleraciones extremas exigen rigor de diseño. Cada pieza es modelada en SolidWorks, simulada por análisis de elementos finitos (FEA) y mecanizada en aleaciones de alta tenacidad como Hardox 450/500, Titanio Ti-6Al-4V y Aluminio aeroespacial 7075-T6.',
        about_card1_p2: 'Vinculada al Departamento de Ingeniería de Materiales (DEMAT) y al Núcleo de Ingeniería Aplicada a Competencias (NEAC) de la UFCI-MG (antes CEFET-MG), el equipo integra estudiantes universitarios y técnicos que desarrollan competencias prácticas para la industria avanzada.',
        about_card2_tag: 'Capitanía General',
        about_card2_role: 'Ingeniería Eléctrica · UFCI-MG',
        about_card2_quote: '"Integramos las áreas de Mecánica, Electrónica y Gestión con enfoque en la transferencia de conocimiento intergeneracional y desempeño en banco de pruebas."',
        about_card2_since: 'Miembro desde 2024',
        about_card2_term: 'Gestión 2024-2026',
        proj_eyebrow: '02 · PROYECTOS TÉCNICOS',
        proj_title_1: 'CATÁLOGO DE INGENIERÍA',
        proj_title_combate: 'COMBATE',
        proj_title_2: ', AUTONOMÍA & HARDWARE',
        proj_desc: 'Proyectos desarrollados en el banco de pruebas de Trincabotz, clasificados por límites de peso, requisitos de impacto y algoritmos de control.',
        search_ph: 'Buscar robot, categoría, modalidad... (/)',
        filter_all: 'Todos ({count_all})',
        filter_combat: 'Combate ({count_combate})',
        filter_autonomous: 'Autónomos ({count_autonomos})',
        filter_sumo: 'Sumo ({count_sumo})',
        filter_hockeys: 'Hockeys ({count_hockeys})',
        filter_hardware: 'Hardware ({count_hardware})',
        feat_badge: 'Proyecto Destacado',
        feat_sub: 'Odometría, Fusión Sensorial y Mapeo',
        feat_desc: 'Seguidor de Línea Pro · Microcontrolador STM32G473VET6 (ARM Cortex-M4, 170 MHz)',
        feat_btn_details: 'Detalles Técnicos',
        feat_bento_1_title: '01 · Sensores de Pista',
        feat_bento_1_desc: '15 sensores frontales de reflectancia para lectura de pista y sensores laterales izquierdo y derecho para marcas de curva, inicio y fin.',
        feat_bento_2_title: '02 · Odometría y Fusión Sensorial',
        feat_bento_2_desc: 'Encoders magnéticos MA702 acoplados a los ejes de los motores combinados con la IMU LSM6DSRX para cálculo continuo de posición, orientación y velocidad.',
        feat_bento_3_title: '03 · Mapeo y Modo Carrera',
        feat_bento_3_desc: 'Guarda los puntos de trayectoria en la memoria Flash interna durante el mapeo para calcular velocidades por tramo y recorrer sin leer la línea.',
        feat_bento_4_title: '04 · Telemetría y Evolución',
        feat_bento_4_desc: 'Comunicación y captura de datos mediante módulo Bluetooth integrado por UART, preparado para futura integración de sistema de succión.',
        card_class_limit: 'Límite de Categoría',
        card_modality: 'Modalidad',
        card_history: 'Historial Oficial',
        badge_retired: 'Retirado',
        empty_projects_text: 'Ningún proyecto registrado en esta categoría',
        empty_projects_btn: 'Mostrar catálogo completo ({count_all})',
        ev_filter_all: 'Todos ({ev_count_all})',
        ev_filter_competicoes: 'Competencias ({ev_count_competicoes})',
        ev_filter_acoes: 'Acciones Sociales ({ev_count_acoes})',
        ev_filter_eventos: 'Eventos ({ev_count_eventos})',
        ev_search_ph: 'Buscar competencia, acción social, año o sede...',
        ev_card_date: 'Fecha · Edición',
        ev_card_highlight: 'Destacado',
        ev_empty_text: 'Ningún evento encontrado para este filtro',
        ev_empty_btn: 'Mostrar todos los registros ({ev_count_all})',
        actions_eyebrow: '03 · EXTENSIÓN Y EVENTOS',
        actions_title_1: 'ACCIONES SOCIALES',
        actions_title_2: 'Y EVENTOS',
        actions_desc: 'Charlas en escuelas, clases temáticas, eventos, competencias, visitas técnicas y otras acciones enfocadas en el impacto social y educativo de la robótica en Brasil y en el mundo.',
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
        action_3_cat: 'Divulgación Científica · Semana de C&T UFCI-MG',
        action_3_title: 'Muestras Técnicas y Banco Abierto',
        action_3_desc: 'Apertura de talleres para la comunidad académica y visitantes, con demostraciones de motores brushless, sensores y ensayo de materiales.',
        action_3_m1: '+2.000 Visitantes',
        action_3_m2: '32 Horas de Talleres',
        part_eyebrow: '04 · ALIANZAS INSTITUCIONALES',
        part_title_1: 'APOYA EL DESARROLLO',
        part_title_2: '¡Y EL ACCESO A LA ROBÓTICA!',
        part_desc: 'No operamos con fines comerciales; forjamos alianzas con empresas que buscan visibilidad técnica y acceso directo a talentos de ingeniería de UFCI-MG (antes CEFET-MG).',
        part_callout_title: 'Documentación Oficial de Alianza',
        part_callout_desc: 'Consulte la propuesta completa con desglose de contrapartidas, alcance digital (+23.500 vistas) y cuotas.',
        part_btn_prop: 'Propuesta 2025 (PDF)',
        part_btn_media: 'Kit de Medios (PDF)',
        impact_eyebrow: 'LOGROS E IMPACTO · RETORNO GARANTIZADO',
        impact_main_title: '¿Por qué apoyar a Trincabotz?',
        impact_subtitle: 'Historial comprobado de podios nacionales e internacionales, amplia visibilidad técnica y acceso directo al mejor talento de ingeniería.',
        impact_c1_title: 'Visibilidad Nacional e Internacional',
        impact_c1_desc: 'Su marca estará presente en competencias nacionales e internacionales, llegando a miles de personas del sector académico e industrial.',
        impact_c2_title: 'Networking Calificado',
        impact_c2_desc: 'Acceso directo a destacados estudiantes de ingeniería y futuros profesionales de mecánica, electrónica, computación y materiales de UFCI-MG.',
        impact_c3_title: 'Retorno de Inversión',
        impact_c3_desc: 'Asociación con innovación de vanguardia, manufactura avanzada y excelencia académica que aporta valor inmediato a su empresa.',
        impact_c4_title: 'Asociación con el Éxito',
        impact_c4_desc: 'Forme parte de un equipo multicampeón con más de 53 podios en RoboCore, doblete histórico en Campus Party y bronce mundial en RoboGames (EE.UU.).',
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
        cota_4_desc: 'Logotipo aplicado directamente en las armaduras de los robots de combate (Astérion, Cáragor, F-18).',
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
        contact_corp_title: 'Hable con la Capitanía',
        contact_corp_desc: 'Programe una visita técnica al taller en UFCI-MG (antes CEFET-MG) o una reunión con la capitanía para evaluar opciones de apoyo o permuta.',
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
        form_success_msg: 'Propuesta enviada con éxito. La capitanía de Trincabotz se pondrá en contacto pronto.',
        team_eyebrow: '05 · PROCESSO SELETIVO',
        team_title_1: 'PROCESO DE SELECCIÓN',
        team_title_2: '& PROGRAMA TRAINEE',
        team_desc: 'Programa de capacitación intensivo semestral para estudiantes de carreras técnicas y de grado de UFCI-MG (antes CEFET-MG). ¡Únete a diseñar robots campeones!',
        div_1_tag: 'Núcleo 01',
        softwares_taught_label: 'Softwares Enseñados',
        div_1_title: 'Mecánica',
        div_1_sub: 'CAD, FEA, Mecanizado & Resistencia',
        div_1_desc: 'Modelado 3D en SolidWorks, simulación por elementos finitos, dimensionado de ejes, corte por chorro de agua y soldadura TIG en aceros de alta resistencia y diversos materiales, con acceso a certificaciones profesionales CSWA y CSWP de Dassault Systèmes.',
        div_2_tag: 'Núcleo 02',
        div_2_title: 'Electrónica',
        div_2_sub: 'PCBs, Firmware & Potencia',
        div_2_desc: 'Diseño de placas multicapa (PCB), firmware en C/C++ para STM32, puentes H de alta corriente y protocolos de seguridad con baterías LiPo.',
        div_3_tag: 'Núcleo 03',
        div_3_title: 'Gestión & Medios',
        div_3_sub: 'Alianzas & Operaciones',
        div_3_desc: 'Captación de apoyos, rendición de cuentas, producción audiovisual, logística y coordinación en torneos.',
        ps_eyebrow: 'Proceso de Selección Semestral · UFCI-MG',
        ps_title: 'Únete al Equipo de Competencia',
        ps_desc: 'Proceso dirigido a estudiantes técnicos y universitarios de UFCI-MG (antes CEFET-MG). El programa capacita a los aspirantes en mecánica, electrónica y proyectos antes de la pista.',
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
        footer_desc: 'Equipo de Robótica de Competencia del UFCI-MG (antes CEFET-MG). Vinculado al NEAC y DEMAT. Fundado en 2004.',
        footer_nav_title: 'Navegación',
        footer_contact_title: 'Contacto y Ubicación',
        footer_rights: '© 2026 Equipo Trincabotz UFCI-MG. Todos os direitos reservados.',
        footer_back_top: 'Volver Arriba',
        dock_home: 'Inicio',
        dock_about: 'Acerca',
        dock_robots: 'Robots',
        dock_actions: 'Eventos',
        dock_support: 'Alianzas',
        dock_team: 'PS',
        cmd_btn_label: 'Buscar',
        cmd_placeholder: 'Buscar secciones, robots, acciones o términos... (Ctrl+K)',
        cmd_hint_nav: '↑↓ Navegar · ↵ Ejecutar · ESC Cerrar',
        footer_legal: 'Términos de Uso y Privacidad (LGPD)',
        footer_a11y: 'Accesibilidad y Conformidad WCAG 2.2 AA',
        footer_a11y_short: 'Accesibilidad (WCAG)',
        skip_to_main: 'Saltar al contenido principal',
        lbl_search_projects: 'Buscar robot, categoría o modalidad',
        lbl_tier_select: 'Seleccionar Cuota de Alianza',
        legal_print_btn: 'Imprimir / PDF'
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

      // Sync Reel Audio Button with language
      const vReel = document.getElementById('hero-reel-player');
      if (vReel && typeof updateHeroReelAudioUI === 'function') {{
        updateHeroReelAudioUI(vReel.muted);
      }}

      if (typeof updateSponsorMailtoLinks === 'function') {{
        updateSponsorMailtoLinks(lang);
      }}

      if (save) {{
        try {{
          localStorage.setItem('tb_lang', lang);
        }} catch(e) {{}}
        if (typeof window.announceA11yStatus === 'function') {{
          window.announceA11yStatus('Idioma alterado para ' + LANG_CODES[lang] + '.');
        }}
      }}
    }}

    const TEAM_EMAIL = 'equipe@trincabotz.com.br';
    const SPONSOR_EMAIL_TEMPLATES = {{
      pt: {{
        apoio: {{
          subject: '[Parceria · Cota Apoio] Interesse em Apoiar o Trincabotz UFCI-MG',
          body: 'Olá equipe Trincabotz UFCI-MG,\\n\\nTemos interesse em apoiar a equipe na Cota Apoio (Insumos & Permuta: até R$ 1.500).\\n\\n• Nome / Responsável: [Preencha seu nome]\\n• Empresa / Instituição: [Preencha o nome da empresa]\\n• Cargo / Telefone (WhatsApp): [Preencha seu telefone]\\n• Insumos, ferramentas ou serviços oferecidos: [Descreva brevemente]\\n• Disponibilidade para reunião ou visita ao NEAC/UFCI-MG: [Sugira datas/horários]\\n\\nAguardamos o retorno!'
        }},
        bronze: {{
          subject: '[Parceria · Cota Bronze] Interesse em Apoio Trincabotz UFCI-MG',
          body: 'Olá equipe Trincabotz UFCI-MG,\\n\\nTemos interesse em apoiar a equipe na Cota Bronze (Exposição Regional: R$ 1.5k a R$ 4k).\\n\\n• Nome / Responsável: [Preencha seu nome]\\n• Empresa / Instituição: [Preencha o nome da empresa]\\n• Cargo / Telefone (WhatsApp): [Preencha seu telefone]\\n• Observações sobre banners/eventos ou vídeos: [Preencha se desejar]\\n• Disponibilidade para reunião: [Sugira datas/horários]\\n\\nAguardamos o retorno!'
        }},
        prata: {{
          subject: '[Parceria · Cota Prata] Interesse em Apoio Trincabotz UFCI-MG',
          body: 'Olá equipe Trincabotz UFCI-MG,\\n\\nTemos interesse em apoiar a equipe na Cota Prata (Camisa Oficial: R$ 4k a R$ 8k).\\n\\n• Nome / Responsável: [Preencha seu nome]\\n• Empresa / Instituição: [Preencha o nome da empresa]\\n• Cargo / Telefone (WhatsApp): [Preencha seu telefone]\\n• Preferências de aplicação de marca na camisa oficial: [Preencha se desejar]\\n• Disponibilidade para reunião: [Sugira datas/horários]\\n\\nAguardamos o retorno!'
        }},
        ouro: {{
          subject: '[Parceria · Cota Ouro] Interesse em Apoio Trincabotz UFCI-MG',
          body: 'Olá equipe Trincabotz UFCI-MG,\\n\\nTemos interesse em apoiar a equipe na Cota Ouro (Logo nas Armaduras: R$ 8k a R$ 16k).\\n\\n• Nome / Responsável: [Preencha seu nome]\\n• Empresa / Instituição: [Preencha o nome da empresa]\\n• Cargo / Telefone (WhatsApp): [Preencha seu telefone]\\n• Robôs ou competições de maior interesse: [Preencha se desejar]\\n• Disponibilidade para reunião com a capitania: [Sugira datas/horários]\\n\\nAguardamos o retorno!'
        }},
        diamante: {{
          subject: '[Parceria · Cota Diamante Master] Proposta Estratégica: Trincabotz UFCI-MG',
          body: 'Olá capitania Trincabotz UFCI-MG,\\n\\nTemos interesse em estabelecer uma parceria estratégica na Cota Diamante Master (Naming Rights: a partir de R$ 16k).\\n\\n• Nome / Responsável: [Preencha seu nome]\\n• Empresa / Instituição: [Preencha o nome da empresa]\\n• Cargo / Telefone (WhatsApp): [Preencha seu telefone]\\n• Interesse em Naming Rights / Recrutamento UFCI-MG: [Detalhe suas prioridades]\\n• Disponibilidade para reunião presencial ou online: [Sugira datas/horários]\\n\\nAguardamos o retorno!'
        }},
        geral: {{
          subject: '[Contato Institucional] Parceria / Mensagem: Trincabotz UFCI-MG',
          body: 'Olá equipe Trincabotz UFCI-MG,\\n\\nGostaria de entrar em contato com a capitania sobre:\\n\\n• Nome / Responsável: [Preencha seu nome]\\n• Empresa / Instituição: [Preencha se aplicável]\\n• Telefone / WhatsApp: [Preencha seu telefone]\\n• Assunto (Apoio, Ação Social, Visita Técnica ou Imprensa): [Descreva aqui]\\n\\nAguardo retorno!'
        }}
      }},
      en: {{
        apoio: {{
          subject: '[Partnership · Supporter Tier] Interest in Supporting Trincabotz UFCI-MG',
          body: 'Hello Trincabotz UFCI-MG team,\\n\\nWe are interested in supporting the team under the Supporter Tier (Supplies & Barter: up to R$ 1,500).\\n\\n• Name / Contact Person: [Fill in your name]\\n• Company / Organization: [Fill in company name]\\n• Role / Phone (WhatsApp): [Fill in your phone]\\n• Supplies, tools, or services offered: [Describe briefly]\\n• Meeting availability: [Suggest dates/times]\\n\\nLooking forward to your reply!'
        }},
        bronze: {{
          subject: '[Partnership · Bronze Tier] Support Interest: Trincabotz UFCI-MG',
          body: 'Hello Trincabotz UFCI-MG team,\\n\\nWe are interested in supporting the team under the Bronze Tier (Regional Exposure: R$ 1.5k to 4k).\\n\\n• Name / Contact Person: [Fill in your name]\\n• Company / Organization: [Fill in company name]\\n• Role / Phone (WhatsApp): [Fill in your phone]\\n• Notes on event banners or YouTube placement: [Fill if applicable]\\n• Meeting availability: [Suggest dates/times]\\n\\nLooking forward to your reply!'
        }},
        prata: {{
          subject: '[Partnership · Silver Tier] Support Interest: Trincabotz UFCI-MG',
          body: 'Hello Trincabotz UFCI-MG team,\\n\\nWe are interested in supporting the team under the Silver Tier (Official Jersey: R$ 4k to 8k).\\n\\n• Name / Contact Person: [Fill in your name]\\n• Company / Organization: [Fill in company name]\\n• Role / Phone (WhatsApp): [Fill in your phone]\\n• Brand placement preferences: [Fill if applicable]\\n• Meeting availability: [Suggest dates/times]\\n\\nLooking forward to your reply!'
        }},
        ouro: {{
          subject: '[Partnership · Gold Tier] Support Interest: Trincabotz UFCI-MG',
          body: 'Hello Trincabotz UFCI-MG team,\\n\\nWe are interested in supporting the team under the Gold Tier (Robot Armor Logo: R$ 8k to 16k).\\n\\n• Name / Contact Person: [Fill in your name]\\n• Company / Organization: [Fill in company name]\\n• Role / Phone (WhatsApp): [Fill in your phone]\\n• Preferred robots or tournaments: [Fill if applicable]\\n• Meeting availability with the captaincy: [Suggest dates/times]\\n\\nLooking forward to your reply!'
        }},
        diamante: {{
          subject: '[Partnership · Diamond Master Tier] Strategic Proposal: Trincabotz UFCI-MG',
          body: 'Hello Trincabotz UFCI-MG captaincy,\\n\\nWe are interested in a strategic partnership under the Diamond Master Tier (Naming Rights: from R$ 16k).\\n\\n• Name / Contact Person: [Fill in your name]\\n• Company / Organization: [Fill in company name]\\n• Role / Phone (WhatsApp): [Fill in your phone]\\n• Naming Rights / Talent Recruiting goals: [Describe priorities]\\n• Meeting availability: [Suggest dates/times]\\n\\nLooking forward to your reply!'
        }},
        geral: {{
          subject: '[Institutional Contact] Partnership / Inquiry: Trincabotz UFCI-MG',
          body: 'Hello Trincabotz UFCI-MG team,\\n\\nI would like to get in touch regarding:\\n\\n• Name / Contact Person: [Fill in your name]\\n• Company / Organization: [Fill if applicable]\\n• Phone / WhatsApp: [Fill in your phone]\\n• Topic (Support, Social Action, Technical Visit, or Press): [Describe here]\\n\\nThank you!'
        }}
      }},
      es: {{
        apoio: {{
          subject: '[Alianza · Cuota Apoyo] Interés en Apoyar a Trincabotz UFCI-MG',
          body: 'Hola equipo Trincabotz UFCI-MG,\\n\\nTenemos interés en apoyar al equipo en la Cuota Apoyo (Insumos y Permuta: hasta R$ 1.500).\\n\\n• Nombre / Responsable: [Complete su nombre]\\n• Empresa / Institución: [Complete el nombre de la empresa]\\n• Cargo / Teléfono (WhatsApp): [Complete su teléfono]\\n• Insumos, herramientas o servicios ofrecidos: [Describa brevemente]\\n• Disponibilidad para reunión: [Sugiera fechas/horarios]\\n\\n¡Quedamos atentos!'
        }},
        bronze: {{
          subject: '[Alianza · Cuota Bronce] Interés de Apoyo: Trincabotz UFCI-MG',
          body: 'Hola equipo Trincabotz UFCI-MG,\\n\\nTenemos interés en apoyar al equipo en la Cuota Bronce (Exposición Regional: R$ 1.5k a 4k).\\n\\n• Nombre / Responsable: [Complete su nombre]\\n• Empresa / Institución: [Complete el nombre de la empresa]\\n• Cargo / Teléfono (WhatsApp): [Complete su teléfono]\\n• Comentarios sobre banners o videos: [Complete si lo desea]\\n• Disponibilidad para reunión: [Sugiera fechas/horarios]\\n\\n¡Quedamos atentos!'
        }},
        prata: {{
          subject: '[Alianza · Cuota Plata] Interés de Apoyo: Trincabotz UFCI-MG',
          body: 'Hola equipo Trincabotz UFCI-MG,\\n\\nTenemos interés en apoyar al equipo en la Cuota Plata (Camiseta Oficial: R$ 4k a 8k).\\n\\n• Nombre / Responsable: [Complete su nombre]\\n• Empresa / Institución: [Complete el nombre de la empresa]\\n• Cargo / Teléfono (WhatsApp): [Complete su teléfono]\\n• Preferencias de marca en camiseta: [Complete si lo desea]\\n• Disponibilidad para reunión: [Sugiera fechas/horarios]\\n\\n¡Quedamos atentos!'
        }},
        ouro: {{
          subject: '[Alianza · Cuota Oro] Interés de Apoyo: Trincabotz UFCI-MG',
          body: 'Hola equipo Trincabotz UFCI-MG,\\n\\nTenemos interés en apoyar al equipo en la Cuota Oro (Logo en Armaduras: R$ 8k a 16k).\\n\\n• Nombre / Responsable: [Complete su nombre]\\n• Empresa / Institución: [Complete el nombre de la empresa]\\n• Cargo / Teléfono (WhatsApp): [Complete su teléfono]\\n• Robots o torneos de mayor interés: [Complete si lo desea]\\n• Disponibilidad para reunión con la capitanía: [Sugiera fechas/horarios]\\n\\n¡Quedamos atentos!'
        }},
        diamante: {{
          subject: '[Alianza · Cuota Diamante Master] Propuesta Estratégica: Trincabotz UFCI-MG',
          body: 'Hola capitanía de Trincabotz UFCI-MG,\\n\\nTenemos interés en una alianza estratégica en la Cuota Diamante Master (Naming Rights: desde R$ 16k).\\n\\n• Nombre / Responsable: [Complete su nombre]\\n• Empresa / Institución: [Complete el nombre de la empresa]\\n• Cargo / Teléfono (WhatsApp): [Complete su teléfono]\\n• Objetivos de Naming Rights / Talento: [Detalle sus prioridades]\\n• Disponibilidad para reunión: [Sugiera fechas/horarios]\\n\\n¡Quedamos atentos!'
        }},
        geral: {{
          subject: '[Contacto Institucional] Alianza / Consulta: Trincabotz UFCI-MG',
          body: 'Hola equipo Trincabotz UFCI-MG,\\n\\nMe gustaría comunicarme con la capitanía respecto a:\\n\\n• Nombre / Responsable: [Complete su nombre]\\n• Empresa / Institución: [Complete si aplica]\\n• Teléfono / WhatsApp: [Complete su teléfono]\\n• Asunto (Apoyo, Acción Social, Visita Técnica o Prensa): [Describa aquí]\\n\\n¡Muchas gracias!'
        }}
      }}
    }};

    function buildSponsorMailto(tierKey, lang) {{
      const l = SPONSOR_EMAIL_TEMPLATES[lang] ? lang : 'pt';
      const tpl = SPONSOR_EMAIL_TEMPLATES[l][tierKey] || SPONSOR_EMAIL_TEMPLATES[l].geral;
      return 'mailto:' + TEAM_EMAIL + '?subject=' + encodeURIComponent(tpl.subject) + '&body=' + encodeURIComponent(tpl.body);
    }}

    const WHATSAPP_DEFAULT_MESSAGES = {{
      pt: 'Olá equipe Trincabotz UFCI-MG! Vim pelo site oficial e gostaria de conversar com vocês.',
      en: 'Hello Trincabotz UFCI-MG team! I found your official website and would like to get in touch.',
      es: '¡Hola equipo Trincabotz UFCI-MG! Los encontré en su sitio oficial y me gustaría conversar con ustedes.'
    }};

    function buildWhatsappUrl(lang) {{
      const msg = WHATSAPP_DEFAULT_MESSAGES[lang] || WHATSAPP_DEFAULT_MESSAGES.pt;
      return 'https://wa.me/5531972642554?text=' + encodeURIComponent(msg);
    }}

    function updateSponsorMailtoLinks(lang) {{
      document.querySelectorAll('[data-email-tier]').forEach((el) => {{
        const tier = el.getAttribute('data-email-tier') || 'geral';
        el.setAttribute('href', buildSponsorMailto(tier, lang || currentAppLang));
      }});
      document.querySelectorAll('[data-wpp-link]').forEach((el) => {{
        el.setAttribute('href', buildWhatsappUrl(lang || currentAppLang));
      }});
    }}

    function toggleLangDropdown(e) {{
      if (e) e.stopPropagation();
      const themeMenu = document.getElementById('theme-dropdown-menu');
      const themeBtn = document.getElementById('theme-toggle-btn');
      if (themeMenu) themeMenu.classList.add('hidden');
      if (themeBtn) themeBtn.setAttribute('aria-expanded', 'false');

      const menu = document.getElementById('lang-dropdown-menu');
      const btn = document.getElementById('lang-toggle-btn');
      if (!menu) return;
      const isHidden = menu.classList.contains('hidden');
      menu.classList.toggle('hidden');
      if (btn) btn.setAttribute('aria-expanded', isHidden ? 'true' : 'false');
    }}

    function selectAppLang(lang) {{
      applyAppLang(lang, true);
      const menu = document.getElementById('lang-dropdown-menu');
      const btn = document.getElementById('lang-toggle-btn');
      if (menu) menu.classList.add('hidden');
      if (btn) btn.setAttribute('aria-expanded', 'false');
    }}

    function toggleThemeDropdown(e) {{
      if (e) e.stopPropagation();
      const langMenu = document.getElementById('lang-dropdown-menu');
      const langBtn = document.getElementById('lang-toggle-btn');
      if (langMenu) langMenu.classList.add('hidden');
      if (langBtn) langBtn.setAttribute('aria-expanded', 'false');

      const menu = document.getElementById('theme-dropdown-menu');
      const btn = document.getElementById('theme-toggle-btn');
      if (!menu) return;
      const isHidden = menu.classList.contains('hidden');
      menu.classList.toggle('hidden');
      if (btn) btn.setAttribute('aria-expanded', isHidden ? 'true' : 'false');
    }}

    function selectAppTheme(theme) {{
      applyAppTheme(theme, true);
      const menu = document.getElementById('theme-dropdown-menu');
      const btn = document.getElementById('theme-toggle-btn');
      if (menu) menu.classList.add('hidden');
      if (btn) btn.setAttribute('aria-expanded', 'false');
    }}

    document.addEventListener('click', (e) => {{
      const wrapper = document.getElementById('lang-dropdown-wrapper');
      const menu = document.getElementById('lang-dropdown-menu');
      const btn = document.getElementById('lang-toggle-btn');
      if (wrapper && menu && !wrapper.contains(e.target)) {{
        menu.classList.add('hidden');
        if (btn) btn.setAttribute('aria-expanded', 'false');
      }}
      const tWrapper = document.getElementById('theme-dropdown-wrapper');
      const tMenu = document.getElementById('theme-dropdown-menu');
      const tBtn = document.getElementById('theme-toggle-btn');
      if (tWrapper && tMenu && !tWrapper.contains(e.target)) {{
        tMenu.classList.add('hidden');
        if (tBtn) tBtn.setAttribute('aria-expanded', 'false');
      }}
    }});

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
    }})();

    // BIOPULSE DNA: ISOMETRIC TRIANGULAR MESH ENGINE WITH REACTIVE RED ENERGY
    (function initTriMeshEngine() {{
      const canvas = document.getElementById('tri-mesh-canvas');
      if (!canvas) return;
      const ctx = canvas.getContext('2d', {{ alpha: false }});

      let width, height, dpr;
      let cols, rows;
      let S, dx, dy;
      let grid = [];
      let vertices = [];
      let edges = [];
      let faces = [];

      const mouse = {{
        x: -9999,
        y: -9999,
        targetX: -9999,
        targetY: -9999,
        radius: 200,
        speed: 0
      }};

      const ambientPulses = [];

      function buildMesh() {{
        dpr = Math.min(window.devicePixelRatio || 1, 2);
        width = window.innerWidth;
        height = window.innerHeight;
        canvas.width = Math.floor(width * dpr);
        canvas.height = Math.floor(height * dpr);
        canvas.style.width = width + 'px';
        canvas.style.height = height + 'px';
        ctx.scale(dpr, dpr);

        S = width < 640 ? 18 : 24;
        dx = S * Math.cos(Math.PI / 6);
        dy = S * 0.5;

        cols = Math.ceil(width / dx) + 3;
        rows = Math.ceil(height / S) + 3;

        grid = [];
        vertices = [];
        edges = [];
        faces = [];

        const vMap = new Map();
        function getVertex(x, y, c, r) {{
          const k = Math.round(x) + ',' + Math.round(y);
          if (vMap.has(k)) return vMap.get(k);
          const v = {{ x, y, c, r, energy: 0, connectedEdges: [] }};
          vMap.set(k, v);
          vertices.push(v);
          return v;
        }}

        for (let c = -1; c < cols; c++) {{
          grid[c] = [];
          const ox = c * dx;
          const oy = (Math.abs(c) % 2 === 1) ? dy : 0;
          for (let r = -1; r < rows; r++) {{
            grid[c][r] = getVertex(ox, r * S + oy, c, r);
          }}
        }}

        const eMap = new Set();
        function addEdge(v1, v2) {{
          if (!v1 || !v2) return null;
          const k1 = Math.round(v1.x) + ',' + Math.round(v1.y) + '-' + Math.round(v2.x) + ',' + Math.round(v2.y);
          const k2 = Math.round(v2.x) + ',' + Math.round(v2.y) + '-' + Math.round(v1.x) + ',' + Math.round(v1.y);
          if (eMap.has(k1) || eMap.has(k2)) return null;
          eMap.add(k1);
          const edge = {{
            v1, v2,
            mx: (v1.x + v2.x) * 0.5,
            my: (v1.y + v2.y) * 0.5,
            energy: 0
          }};
          edges.push(edge);
          v1.connectedEdges.push(edge);
          v2.connectedEdges.push(edge);
          return edge;
        }}

        for (let c = -1; c < cols; c++) {{
          for (let r = -1; r < rows; r++) {{
            const v = grid[c]?.[r];
            if (!v) continue;
            if (grid[c]?.[r + 1]) addEdge(v, grid[c][r + 1]);
            if (Math.abs(c) % 2 === 0) {{
              if (grid[c + 1]?.[r]) addEdge(v, grid[c + 1][r]);
              if (grid[c + 1]?.[r - 1]) addEdge(v, grid[c + 1][r - 1]);
            }} else {{
              if (grid[c + 1]?.[r]) addEdge(v, grid[c + 1][r]);
              if (grid[c + 1]?.[r + 1]) addEdge(v, grid[c + 1][r + 1]);
            }}
          }}
        }}

        // Triangular faces for subtle holographic backglow
        for (let c = -1; c < cols - 1; c++) {{
          for (let r = -1; r < rows - 1; r++) {{
            const v1 = grid[c]?.[r];
            const v2 = grid[c]?.[r + 1];
            if (!v1 || !v2) continue;
            if (Math.abs(c) % 2 === 0) {{
              const vRight = grid[c + 1]?.[r];
              if (vRight) {{
                faces.push({{
                  v1, v2, v3: vRight,
                  cx: (v1.x + v2.x + vRight.x) / 3,
                  cy: (v1.y + v2.y + vRight.y) / 3,
                  energy: 0
                }});
              }}
              const vLeft = grid[c - 1]?.[r];
              if (vLeft) {{
                faces.push({{
                  v1, v2, v3: vLeft,
                  cx: (v1.x + v2.x + vLeft.x) / 3,
                  cy: (v1.y + v2.y + vLeft.y) / 3,
                  energy: 0
                }});
              }}
            }}
          }}
        }}
      }}

      buildMesh();
      let resizeTimeout;
      window.addEventListener('resize', () => {{
        clearTimeout(resizeTimeout);
        resizeTimeout = setTimeout(buildMesh, 150);
      }});

      window.addEventListener('pointermove', (e) => {{
        mouse.targetX = e.clientX;
        mouse.targetY = e.clientY;
      }});

      window.addEventListener('pointerleave', () => {{
        mouse.targetX = -9999;
        mouse.targetY = -9999;
      }});

      // Autonomous ambient breathing pulses
      setInterval(() => {{
        if (document.hidden || window.isReducedMotionActive()) return;
        if (Math.random() > 0.35 && edges.length > 0) {{
          const randEdge = edges[Math.floor(Math.random() * edges.length)];
          ambientPulses.push({{
            x: randEdge.mx,
            y: randEdge.my,
            r: 0,
            maxR: 120 + Math.random() * 80,
            speed: 2.8 + Math.random() * 1.8,
            strength: 0.3 + Math.random() * 0.25
          }});
        }}
      }}, 1600);

      let meshRafId = 0;

      function renderStaticMeshFrame() {{
        let canvasBg = '#0E1221';
        let idleStroke = 'rgba(255, 255, 255, 0.025)';
        if (currentAppTheme === 'light') {{
          canvasBg = '#F6F8FA';
          idleStroke = 'rgba(15, 23, 42, 0.045)';
        }} else if (currentAppTheme === 'midnight') {{
          canvasBg = '#000000';
          idleStroke = 'rgba(255, 255, 255, 0.020)';
        }}
        ctx.fillStyle = canvasBg;
        ctx.fillRect(0, 0, width, height);
        ctx.strokeStyle = idleStroke;
        ctx.lineWidth = 1;
        ctx.beginPath();
        edges.forEach(e => {{
          ctx.moveTo(e.v1.x, e.v1.y);
          ctx.lineTo(e.v2.x, e.v2.y);
        }});
        ctx.stroke();
      }}

      function loop() {{
        meshRafId = 0;
        if (window.isReducedMotionActive()) {{
          renderStaticMeshFrame();
          return;
        }}
        if (document.hidden) {{
          return;
        }}

        // Smooth mouse interpolation
        if (mouse.targetX !== -9999) {{
          const dX = mouse.targetX - mouse.x;
          const dY = mouse.targetY - mouse.y;
          mouse.speed = Math.hypot(dX, dY);
          mouse.x += dX * 0.2;
          mouse.y += dY * 0.2;
        }} else {{
          mouse.x = -9999;
          mouse.y = -9999;
          mouse.speed = 0;
        }}

        // Ambient pulses update
        for (let i = ambientPulses.length - 1; i >= 0; i--) {{
          const p = ambientPulses[i];
          p.r += p.speed;
          if (p.r >= p.maxR) {{
            ambientPulses.splice(i, 1);
            continue;
          }}
          const life = 1 - (p.r / p.maxR);
          const currentR = p.r;
          edges.forEach(e => {{
            const d = Math.abs(Math.hypot(e.mx - p.x, e.my - p.y) - currentR);
            if (d < 35) {{
              const val = (1 - d / 35) * p.strength * life;
              if (val > e.energy) e.energy = val;
            }}
          }});
        }}

        // Apply mouse excitation
        if (mouse.x !== -9999) {{
          const mRad = mouse.radius;
          edges.forEach(e => {{
            const d = Math.hypot(e.mx - mouse.x, e.my - mouse.y);
            if (d < mRad) {{
              const p = 1 - (d / mRad);
              const val = Math.pow(p, 1.4);
              if (val > e.energy) e.energy = val;
            }}
          }});

          faces.forEach(f => {{
            const d = Math.hypot(f.cx - mouse.x, f.cy - mouse.y);
            if (d < mRad * 0.75) {{
              const p = 1 - (d / (mRad * 0.75));
              const val = Math.pow(p, 1.8) * 0.85;
              if (val > f.energy) f.energy = val;
            }}
          }});

          vertices.forEach(v => {{
            const d = Math.hypot(v.x - mouse.x, v.y - mouse.y);
            if (d < mRad) {{
              const p = 1 - (d / mRad);
              const val = Math.pow(p, 1.5);
              if (val > v.energy) v.energy = val;
            }}
          }});
        }}

        // Energy decay
        edges.forEach(e => {{
          e.energy *= 0.935;
          if (e.energy < 0.005) e.energy = 0;
        }});

        faces.forEach(f => {{
          f.energy *= 0.962;
          if (f.energy < 0.005) f.energy = 0;
        }});

        vertices.forEach(v => {{
          v.energy *= 0.962;
          if (v.energy < 0.005) v.energy = 0;
        }});

        let canvasBg = '#0E1221';
        let idleStroke = 'rgba(255, 255, 255, 0.025)';
        let activeFillAlpha = 0.16;
        let nodeCoreColor = 'rgba(255, 255, 255, ';

        if (currentAppTheme === 'light') {{
          canvasBg = '#F6F8FA';
          idleStroke = 'rgba(15, 23, 42, 0.045)';
          activeFillAlpha = 0.08;
          nodeCoreColor = 'rgba(15, 23, 42, ';
        }} else if (currentAppTheme === 'midnight') {{
          canvasBg = '#000000';
          idleStroke = 'rgba(255, 255, 255, 0.020)';
          activeFillAlpha = 0.20;
          nodeCoreColor = 'rgba(255, 255, 255, ';
        }}

        // RENDER
        ctx.fillStyle = canvasBg;
        ctx.fillRect(0, 0, width, height);

        // 1. Triangular energetic fills
        faces.forEach(f => {{
          if (f.energy > 0.02) {{
            ctx.fillStyle = 'rgba(236, 49, 54, ' + (f.energy * activeFillAlpha).toFixed(3) + ')';
            ctx.beginPath();
            ctx.moveTo(f.v1.x, f.v1.y);
            ctx.lineTo(f.v2.x, f.v2.y);
            ctx.lineTo(f.v3.x, f.v3.y);
            ctx.closePath();
            ctx.fill();
          }}
        }});

        // 2. Base idle edges (single batch)
        ctx.strokeStyle = idleStroke;
        ctx.lineWidth = 1;
        ctx.beginPath();
        edges.forEach(e => {{
          ctx.moveTo(e.v1.x, e.v1.y);
          ctx.lineTo(e.v2.x, e.v2.y);
        }});
        ctx.stroke();

        // 3. Active glowing edges
        // Diffuse broad outer glow
        ctx.lineWidth = 2.0;
        edges.forEach(e => {{
          if (e.energy > 0.05) {{
            ctx.strokeStyle = 'rgba(236, 49, 54, ' + (e.energy * 0.4).toFixed(3) + ')';
            ctx.beginPath();
            ctx.moveTo(e.v1.x, e.v1.y);
            ctx.lineTo(e.v2.x, e.v2.y);
            ctx.stroke();
          }}
        }});

        // Sharp vibrant red core line
        ctx.lineWidth = 1.0;
        edges.forEach(e => {{
          if (e.energy > 0.02) {{
            const r = 236 + Math.round(19 * e.energy);
            const g = 49 + Math.round(50 * e.energy);
            const b = 54 + Math.round(50 * e.energy);
            ctx.strokeStyle = 'rgba(' + r + ', ' + g + ', ' + b + ', ' + (0.12 + e.energy * 0.52).toFixed(3) + ')';
            ctx.beginPath();
            ctx.moveTo(e.v1.x, e.v1.y);
            ctx.lineTo(e.v2.x, e.v2.y);
            ctx.stroke();
          }}
        }});

        // 4. Precision node junctions
        vertices.forEach(v => {{
          if (v.energy > 0.15) {{
            ctx.fillStyle = 'rgba(236, 49, 54, ' + (v.energy * 0.8).toFixed(3) + ')';
            ctx.beginPath();
            ctx.arc(v.x, v.y, 1.8 * v.energy, 0, Math.PI * 2);
            ctx.fill();

            ctx.fillStyle = nodeCoreColor + (v.energy * 0.95).toFixed(3) + ')';
            ctx.beginPath();
            ctx.arc(v.x, v.y, 0.9 * v.energy, 0, Math.PI * 2);
            ctx.fill();
          }}
        }});

        if (!document.hidden && !window.isReducedMotionActive()) {{
          meshRafId = requestAnimationFrame(loop);
        }}
      }}

      document.addEventListener('visibilitychange', () => {{
        if (!document.hidden && !window.isReducedMotionActive() && !meshRafId) {{
          meshRafId = requestAnimationFrame(loop);
        }}
      }});

      window.addEventListener('trinca:theme-changed', () => {{
        if (window.isReducedMotionActive()) renderStaticMeshFrame();
      }});

      window.addEventListener('trinca:a11y-prefs-changed', () => {{
        if (window.isReducedMotionActive()) {{
          if (meshRafId) {{ cancelAnimationFrame(meshRafId); meshRafId = 0; }}
          ambientPulses.length = 0;
          renderStaticMeshFrame();
        }} else if (!meshRafId && !document.hidden) {{
          meshRafId = requestAnimationFrame(loop);
        }}
      }});

      window.addEventListener('resize', () => {{
        if (window.isReducedMotionActive()) setTimeout(renderStaticMeshFrame, 170);
      }});

      meshRafId = requestAnimationFrame(loop);
    }})();


    // ==========================================
    // SWITCH PRINCÍPIOS TABS (MISSÃO, VISÃO, VALORES)
    // ==========================================
    window.switchPrincipioTab = function(tabName) {{
      const tabs = ['missao', 'visao', 'valores'];
      tabs.forEach(t => {{
        const btn = document.getElementById('tab-btn-' + t);
        const panel = document.getElementById('panel-principio-' + t);
        if (btn && panel) {{
          if (t === tabName) {{
            btn.classList.add('active-principio-tab');
            btn.classList.remove('text-titanium-400');
            panel.classList.remove('hidden');
          }} else {{
            btn.classList.remove('active-principio-tab');
            btn.classList.add('text-titanium-400');
            panel.classList.add('hidden');
          }}
        }}
      }});
    }};

    // ==========================================
    // SPA VIEW ROUTER (ZERO-RELOAD MULTI-PAGE)
    // ==========================================
    (function initSpaRouter() {{
      const VIEWS = ['hero', 'sobre', 'projetos', 'acoes', 'parcerias', 'equipe', 'contato'];

      function switchView(viewId, updateHash) {{
        if (!VIEWS.includes(viewId)) viewId = 'hero';

        VIEWS.forEach(id => {{
          const el = document.getElementById(id);
          if (!el) return;
          if (id === viewId) {{
            el.classList.add('is-active');
          }} else {{
            el.classList.remove('is-active');
          }}
        }});

        // Update desktop nav active underline & aria-current
        document.querySelectorAll('header nav a[href^="#"]').forEach(link => {{
          const href = link.getAttribute('href').replace('#', '');
          if (href === viewId) {{
            link.classList.add('nav-link-active');
            link.setAttribute('aria-current', 'page');
          }} else {{
            link.classList.remove('nav-link-active');
            link.removeAttribute('aria-current');
          }}
        }});

        // Update mobile dock active state & aria-current (5 tabs: hero, sobre, projetos, parcerias, Mais ☰)
        const moreSections = ['acoes', 'equipe', 'contato'];
        document.querySelectorAll('#mobile-dock .mobile-dock-item').forEach(item => {{
          const sec = item.getAttribute('data-section');
          const isMoreActive = (sec === 'more' && moreSections.includes(viewId));
          if (sec === viewId || isMoreActive) {{
            item.classList.add('text-primary', 'mobile-dock-active');
            item.classList.remove('text-titanium-400');
            if (sec === viewId) item.setAttribute('aria-current', 'page');
            else item.removeAttribute('aria-current');
          }} else {{
            item.classList.remove('text-primary', 'mobile-dock-active');
            item.classList.add('text-titanium-400');
            item.removeAttribute('aria-current');
          }}
        }});

        if (typeof window.closeMobileMoreSheet === 'function') {{
          window.closeMobileMoreSheet();
        }}

        if (viewId === 'sobre') {{
          setTimeout(() => {{
            const w = document.getElementById('trinca-evo-scroll-wrap');
            if (w && window.innerWidth < 768) {{
              w.scrollLeft = Math.max(0, w.scrollWidth - w.clientWidth);
            }}
          }}, 60);
        }} else if (viewId === 'projetos' && typeof updateProjectVisibility === 'function') {{
          updateProjectVisibility(false);
        }} else if (viewId === 'acoes' && typeof updateEventVisibility === 'function') {{
          updateEventVisibility(false);
        }}

        if (updateHash && window.location.hash !== '#' + viewId) {{
          history.pushState(null, '', '#' + viewId);
        }}

        window.scrollTo({{ top: 0, behavior: 'instant' }});
      }}

      const VIEW_ANNOUNCEMENTS = {{
        hero: 'Página Inicial carregada.',
        sobre: 'Seção Sobre Nós e Evolução de Troféus carregada.',
        projetos: 'Seção Projetos Técnicos e Robôs carregada.',
        acoes: 'Seção Eventos e Ações carregada.',
        parcerias: 'Seção Parcerias Institucionais carregada.',
        equipe: 'Seção Processo Seletivo carregada.',
        contato: 'Seção Canais de Contato carregada.'
      }};

      // Single Source of Navigation Truth (MENU_AND_SEARCH_SYSTEM_SPEC §1.1)
      window.ativarPagina = function ativarPagina(pagina, origem) {{
        const updateHash = origem !== 'hashchange' && origem !== 'init';
        switchView(pagina, updateHash);
        if (origem !== 'init' && typeof window.announceA11yStatus === 'function') {{
          window.announceA11yStatus(VIEW_ANNOUNCEMENTS[pagina] || VIEW_ANNOUNCEMENTS.hero);
        }}
        if (origem === 'dock' && typeof navigator !== 'undefined' && typeof navigator.vibrate === 'function') {{
          navigator.vibrate(8);
        }}
      }};

      // Intercept all internal hash links
      document.addEventListener('click', (e) => {{
        const link = e.target.closest('a[href^="#"]');
        if (!link || link.hasAttribute('data-legal-toc') || link.hasAttribute('data-a11y-toc')) return;
        if (link.closest('#legal-modal') || link.closest('#a11y-modal')) return;
        const hash = link.getAttribute('href').replace('#', '');
        if (hash === 'main-content') {{
          e.preventDefault();
          const mainEl = document.getElementById('main-content');
          if (mainEl) mainEl.focus({{ preventScroll: true }});
          window.scrollTo({{ top: 0, behavior: 'instant' }});
          return;
        }}
        const origem = link.closest('#mobile-dock') ? 'dock' : 'nav';
        if (VIEWS.includes(hash)) {{
          e.preventDefault();
          window.ativarPagina(hash, origem);
        }} else if (hash === 'contato-form') {{
          e.preventDefault();
          window.ativarPagina('contato', origem);
          setTimeout(() => {{
            const formEl = document.getElementById('contato-form');
            if (formEl) formEl.scrollIntoView({{ behavior: 'smooth' }});
          }}, 60);
        }}
      }});

      window.addEventListener('hashchange', () => {{
        const hash = window.location.hash.replace('#', '');
        window.ativarPagina(VIEWS.includes(hash) ? hash : 'hero', 'hashchange');
      }});

      // Initial load
      const initialHash = window.location.hash.replace('#', '');
      window.ativarPagina(VIEWS.includes(initialHash) ? initialHash : 'hero', 'init');
    }})();

    // ==========================================
    // GLOBAL COMMAND PALETTE (MENU_AND_SEARCH_SYSTEM_SPEC §3)
    // ==========================================
    (function initCommandPalette() {{
      const modal = document.getElementById('cmd-palette-modal');
      const dialog = document.getElementById('cmd-palette-dialog');
      const input = document.getElementById('cmd-palette-input');
      const resultsEl = document.getElementById('cmd-palette-results');
      if (!modal || !dialog || !input || !resultsEl) return;

      let commandIndex = null; // Lazy-built on first open or idle
      let flatMatches = [];
      let selectedIdx = 0;
      let previousFocus = null;

      function norm(str) {{
        return (str || '')
          .toLowerCase()
          .normalize('NFD')
          .replace(/[\u0300-\u036f]/g, '');
      }}

      function escapeHtml(str) {{
        return (str || '')
          .replace(/&/g, '&amp;')
          .replace(/</g, '&lt;')
          .replace(/>/g, '&gt;');
      }}

      function highlightMatch(text, rawQuery) {{
        const safe = escapeHtml(text);
        const q = (rawQuery || '').trim();
        if (!q) return safe;
        const normText = norm(text);
        const normQ = norm(q);
        const idx = normText.indexOf(normQ);
        if (idx === -1) return safe;
        const before = escapeHtml(text.slice(0, idx));
        const match = escapeHtml(text.slice(idx, idx + q.length));
        const after = escapeHtml(text.slice(idx + q.length));
        return `${{before}}<mark class="search-hl">${{match}}</mark>${{after}}`;
      }}

      const ICONS = {{
        home: '<svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="m3 9 9-7 9 7v11a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2z"/><polyline points="9 22 9 12 15 12 15 22"/></svg>',
        info: '<svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><circle cx="12" cy="12" r="10"/><path d="M12 16v-4"/><path d="M12 8h.01"/></svg>',
        cpu: '<svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><rect width="16" height="16" x="4" y="4" rx="2"/><rect width="6" height="6" x="9" y="9"/><path d="M15 2v2"/><path d="M15 20v2"/><path d="M2 15h2"/><path d="M2 9h2"/><path d="M20 15h2"/><path d="M20 9h2"/><path d="M9 2v2"/><path d="M9 20v2"/></svg>',
        trophy: '<svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M6 9H4.5a2.5 2.5 0 0 1 0-5H6"/><path d="M18 9h1.5a2.5 2.5 0 0 0 0-5H18"/><path d="M4 22h16"/><path d="M10 14.66V17c0 .55-.47.98-.97 1.21C7.85 18.75 7 20.24 7 22"/><path d="M14 14.66V17c0 .55.47.98.97 1.21C16.15 18.75 17 20.24 17 22"/><path d="M18 2H6v7a6 6 0 0 0 12 0V2Z"/></svg>',
        handshake: '<svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="m11 17 2 2a1 1 0 0 0 1.4 0l6.6-6.6a2 2 0 0 0 0-2.8l-4.6-4.6a2 2 0 0 0-2.8 0L7 11.6"/><path d="m3.5 15.5 4 4"/><path d="m2 17 3 3"/><path d="m14 2 2 2"/></svg>',
        users: '<svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M16 21v-2a4 4 0 0 0-4-4H6a4 4 0 0 0-4 4v2"/><circle cx="9" cy="7" r="4"/><path d="M22 21v-2a4 4 0 0 0-3-3.87"/><path d="M16 3.13a4 4 0 0 1 0 7.75"/></svg>',
        theme: '<svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M12 3a6 6 0 0 0 9 9 9 9 0 1 1-9-9Z"/></svg>',
        globe: '<svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><circle cx="12" cy="12" r="10"/><path d="M12 2a14.5 14.5 0 0 0 0 20 14.5 14.5 0 0 0 0-20"/><path d="M2 12h20"/></svg>',
        shield: '<svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M20 13c0 5-3.5 7.5-7.66 8.95a1 1 0 0 1-.67-.01C7.5 20.5 4 18 4 13V6a1 1 0 0 1 1-1c2 0 4.5-1.2 6.24-2.72a1.17 1.17 0 0 1 1.52 0C14.51 3.81 17 5 19 5a1 1 0 0 1 1 1z"/></svg>',
        a11y: '<svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><circle cx="12" cy="5" r="1.5"/><path d="M5 9h14"/><path d="M12 9v5"/><path d="m9 20 3-6 3 6"/></svg>',
        mail: '<svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><rect width="20" height="16" x="2" y="4" rx="2"/><path d="m22 7-8.97 5.7a1.94 1.94 0 0 1-2.06 0L2 7"/></svg>',
        phone: '<svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M22 16.92v3a2 2 0 0 1-2.18 2 19.79 19.79 0 0 1-8.63-3.07 19.5 19.5 0 0 1-6-6 19.79 19.79 0 0 1-3.07-8.67A2 2 0 0 1 4.11 2h3a2 2 0 0 1 2 1.72c.127.96.361 1.903.7 2.81a2 2 0 0 1-.45 2.11L8.09 9.91a16 16 0 0 0 6 6l1.27-1.27a2 2 0 0 1 2.11-.45c.907.339 1.85.573 2.81.7A2 2 0 0 1 22 16.92z"/></svg>',
        bot: '<svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M12 8V4H8"/><rect width="16" height="12" x="4" y="8" rx="2"/><path d="M2 14h2"/><path d="M20 14h2"/><path d="M15 13v2"/><path d="M9 13v2"/></svg>'
      }};

      function buildCommandIndex() {{
        const items = [
          // 1. Seções do Site
          {{ cat: 'Seções', icon: ICONS.home, title: 'Início', sub: 'Hero & Métricas do Trincabotz UFCI-MG', keywords: 'inicio home hero metricas trincabotz', run: () => window.ativarPagina('hero', 'command') }},
          {{ cat: 'Seções', icon: ICONS.info, title: 'Sobre Nós', sub: 'História desde 2004 e regulamentos RCX', keywords: 'sobre historia cefet ufci robos combate autonomia', run: () => window.ativarPagina('sobre', 'command') }},
          {{ cat: 'Seções', icon: ICONS.cpu, title: 'Projetos & Robôs', sub: 'Catálogo de Combate, Autônomos e RC', keywords: 'projetos robos catalogo combate sumo seguidor hardware', run: () => window.ativarPagina('projetos', 'command') }},
          {{ cat: 'Seções', icon: ICONS.trophy, title: 'Eventos', sub: 'Technoxian, oficinas e divulgação', keywords: 'acoes eventos extensao technoxian torneios', run: () => window.ativarPagina('acoes', 'command') }},
          {{ cat: 'Seções', icon: ICONS.handshake, title: 'Parcerias & Apoio', sub: 'Cotas de patrocínio e Capitania', keywords: 'parcerias apoio patrocinio capitania contato', run: () => window.ativarPagina('parcerias', 'command') }},
          {{ cat: 'Seções', icon: ICONS.users, title: 'Processo Seletivo (PS)', sub: 'Etapas e Inscrições na Equipe', keywords: 'ps processo seletivo seja membro trainee capitania', run: () => window.ativarPagina('equipe', 'command') }},
          {{ cat: 'Seções', icon: ICONS.mail, title: 'Contato', sub: 'E-mail, WhatsApp, localização e formulário', keywords: 'contato email whatsapp telefone mapa visita capitania', run: () => window.ativarPagina('contato', 'command') }},

          // 2. Ações Executáveis
          {{ cat: 'Ações', icon: ICONS.theme, title: 'Alternar Tema', sub: 'Noite · OLED · Claro', keywords: 'tema theme dark midnight claro noite oled', run: () => {{ if (typeof cycleAppTheme === 'function') cycleAppTheme(); }} }},
          {{ cat: 'Ações', icon: ICONS.globe, title: 'Português BR', sub: 'Idioma padrão (BR)', keywords: 'idioma portugues br pt', run: () => {{ if (typeof selectAppLang === 'function') selectAppLang('pt'); }} }},
          {{ cat: 'Ações', icon: ICONS.globe, title: 'English (EN)', sub: 'Switch to English', keywords: 'idioma language english en', run: () => {{ if (typeof selectAppLang === 'function') selectAppLang('en'); }} }},
          {{ cat: 'Ações', icon: ICONS.globe, title: 'Español (ES)', sub: 'Cambiar a Español', keywords: 'idioma spanish espanol es', run: () => {{ if (typeof selectAppLang === 'function') selectAppLang('es'); }} }},
          {{ cat: 'Ações', icon: ICONS.a11y, title: 'Acessibilidade & WCAG 2.2 AA', sub: 'Alto contraste, fonte ampliada, reduzir animações (Alt+A)', keywords: 'acessibilidade wcag contraste fonte animacao teclado lbi emag', run: () => window.openA11yModal() }},
          {{ cat: 'Ações', icon: ICONS.shield, title: 'Termos & LGPD', sub: 'Privacidade, dados e PDF', keywords: 'termos privacidade lgpd juridico disclaimer dpo pdf', run: () => window.openLegalModal() }},
          {{ cat: 'Ações', icon: ICONS.mail, title: 'E-mail Capitania', sub: 'equipe@trincabotz.com.br', keywords: 'email contato capitania patrocinio', run: () => {{ window.location.href = typeof buildSponsorMailto === 'function' ? buildSponsorMailto('geral', window.currentAppLang || 'pt') : 'mailto:equipe@trincabotz.com.br'; }} }},
          {{ cat: 'Ações', icon: ICONS.phone, title: 'WhatsApp Oficial', sub: '+55 (31) 97264-2554', keywords: 'whatsapp telefone contato', run: () => {{ window.open(typeof buildWhatsappUrl === 'function' ? buildWhatsappUrl(window.currentAppLang || 'pt') : 'https://wa.me/5531972642554', '_blank', 'noopener,noreferrer'); }} }}
        ];

        // 3. Robôs & Projetos indexados dinamicamente do catálogo
        if (typeof robotData !== 'undefined' && robotData) {{
          Object.entries(robotData).forEach(([rid, r]) => {{
            const specVals = Array.isArray(r.officialSpecs) ? r.officialSpecs.map(s => s.value).filter(Boolean) : [];
            const subText = r.victories || specVals.slice(0, 2).join(' · ') || r.status || '';
            items.push({{
              cat: 'Robôs',
              icon: ICONS.bot,
              title: `${{r.name}}: ${{r.category}}`,
              sub: subText,
              keywords: `${{r.name}} ${{r.category}} ${{specVals.join(' ')}} ${{r.victories || ''}} ${{r.desc || ''}}`,
              run: () => {{
                window.ativarPagina('projetos', 'command');
                if (typeof openRobotModal === 'function') openRobotModal(rid);
              }}
            }});
          }});
        }}

        commandIndex = items.map(it => ({{
          ...it,
          _search: norm(`${{it.cat}} ${{it.title}} ${{it.sub}} ${{it.keywords}}`)
        }}));
      }}

      function ensureCommandIndex() {{
        if (!commandIndex) buildCommandIndex();
      }}

      // Lazy pre-warm during browser idle time (never blocks DOMContentLoaded)
      if (typeof requestIdleCallback === 'function') {{
        requestIdleCallback(() => ensureCommandIndex(), {{ timeout: 2500 }});
      }}

      function renderResults(rawQuery) {{
        ensureCommandIndex();
        const q = norm((rawQuery || '').trim());
        const filtered = q
          ? commandIndex.filter(it => it._search.includes(q))
          : commandIndex;

        flatMatches = filtered;
        if (selectedIdx >= flatMatches.length) selectedIdx = 0;

        if (!flatMatches.length) {{
          resultsEl.innerHTML = `
            <div class="py-10 px-4 text-center space-y-2">
              <p class="text-sm font-medium">Nenhum resultado encontrado para "<span class="text-primary">${{escapeHtml(rawQuery)}}</span>".</p>
              <p class="text-xs font-mono text-titanium-400">Experimente buscar por: <strong>Orthus</strong>, <strong>Sumô</strong>, <strong>Tema</strong>, <strong>LGPD</strong> ou <strong>Equipe</strong>.</p>
            </div>
          `;
          return;
        }}

        // Group by category preserving order (Kanban grid up to 5 columns wide)
        const groups = new Map();
        flatMatches.forEach((item, idx) => {{
          if (!groups.has(item.cat)) groups.set(item.cat, []);
          groups.get(item.cat).push({{ item, idx }});
        }});

        let html = '';
        groups.forEach((entries, cat) => {{
          html += `<div class="space-y-2.5"><div class="px-1 text-[10px] font-mono uppercase tracking-widest text-titanium-400">${{escapeHtml(cat)}}</div><div class="cmd-kanban-grid">`;
          entries.forEach(({{ item, idx }}) => {{
            const isSel = idx === selectedIdx;
            html += `
              <button type="button" role="option" aria-selected="${{isSel}}" data-cmd-idx="${{idx}}" class="cmd-item ${{isSel ? 'is-selected' : 'text-titanium-200'}}">
                <span class="cmd-icon-box">${{item.icon || ICONS.cpu}}</span>
                <div class="w-full min-w-0 space-y-1">
                  <div class="text-xs sm:text-[13px] font-semibold leading-snug">${{highlightMatch(item.title, rawQuery)}}</div>
                  <div class="text-[11px] font-mono text-titanium-400 leading-snug line-clamp-2">${{highlightMatch(item.sub, rawQuery)}}</div>
                </div>
              </button>
            `;
          }});
          html += `</div></div>`;
        }});

        resultsEl.innerHTML = html;

        // Bind click & hover selection
        resultsEl.querySelectorAll('.cmd-item').forEach(btn => {{
          btn.addEventListener('click', () => {{
            const idx = Number(btn.getAttribute('data-cmd-idx'));
            executeIndex(idx);
          }});
        }});

        const activeBtn = resultsEl.querySelector('.cmd-item.is-selected');
        if (activeBtn) activeBtn.scrollIntoView({{ block: 'nearest' }});
      }}

      function executeIndex(idx) {{
        const item = flatMatches[idx];
        if (!item) return;
        closeCommandPalette();
        item.run();
      }}

      window.openMobileMoreSheet = function openMobileMoreSheet() {{
        const sheet = document.getElementById('mobile-more-sheet');
        const btn = document.getElementById('mobile-dock-more-btn');
        if (!sheet) return;
        sheet.classList.remove('hidden');
        sheet.classList.add('flex');
        if (btn) btn.setAttribute('aria-expanded', 'true');
      }};

      window.closeMobileMoreSheet = function closeMobileMoreSheet() {{
        const sheet = document.getElementById('mobile-more-sheet');
        const btn = document.getElementById('mobile-dock-more-btn');
        if (!sheet) return;
        sheet.classList.add('hidden');
        sheet.classList.remove('flex');
        if (btn) btn.setAttribute('aria-expanded', 'false');
      }};

      window.toggleMobileMoreSheet = function toggleMobileMoreSheet() {{
        const sheet = document.getElementById('mobile-more-sheet');
        if (!sheet) return;
        if (sheet.classList.contains('hidden')) window.openMobileMoreSheet();
        else window.closeMobileMoreSheet();
      }};

      window.openCommandPalette = function openCommandPalette() {{
        previousFocus = document.activeElement;
        ensureCommandIndex();
        selectedIdx = 0;
        input.value = '';
        renderResults('');
        modal.classList.remove('hidden');
        modal.classList.add('flex');
        document.documentElement.style.overflow = 'hidden';
        document.body.style.overflow = 'hidden';
        setTimeout(() => input.focus(), 10);
      }};

      window.closeCommandPalette = function closeCommandPalette() {{
        modal.classList.add('hidden');
        modal.classList.remove('flex');
        document.documentElement.style.overflow = '';
        document.body.style.overflow = '';
        if (previousFocus && typeof previousFocus.focus === 'function') {{
          previousFocus.focus();
        }}
      }};

      // Prevent background scroll via wheel/touchmove outside #cmd-palette-results
      modal.addEventListener('wheel', (e) => {{
        if (!resultsEl.contains(e.target)) e.preventDefault();
      }}, {{ passive: false }});
      modal.addEventListener('touchmove', (e) => {{
        if (!resultsEl.contains(e.target)) e.preventDefault();
      }}, {{ passive: false }});

      input.addEventListener('input', (e) => {{
        selectedIdx = 0;
        renderResults(e.target.value);
      }});

      modal.addEventListener('click', (e) => {{
        if (e.target === modal) closeCommandPalette();
      }});

      // Focus trap & Arrow/Enter navigation inside Command Palette
      modal.addEventListener('keydown', (e) => {{
        if (e.key === 'Escape') {{
          e.preventDefault();
          closeCommandPalette();
          return;
        }}
        if (e.key === 'ArrowDown') {{
          e.preventDefault();
          if (flatMatches.length) {{
            selectedIdx = (selectedIdx + 1) % flatMatches.length;
            renderResults(input.value);
          }}
          return;
        }}
        if (e.key === 'ArrowUp') {{
          e.preventDefault();
          if (flatMatches.length) {{
            selectedIdx = (selectedIdx - 1 + flatMatches.length) % flatMatches.length;
            renderResults(input.value);
          }}
          return;
        }}
        if (e.key === 'Enter') {{
          e.preventDefault();
          executeIndex(selectedIdx);
          return;
        }}
        if (e.key === 'Tab') {{
          const focusables = Array.from(dialog.querySelectorAll('input, button'));
          if (!focusables.length) return;
          const first = focusables[0];
          const last = focusables[focusables.length - 1];
          if (e.shiftKey && document.activeElement === first) {{
            e.preventDefault();
            last.focus();
          }} else if (!e.shiftKey && document.activeElement === last) {{
            e.preventDefault();
            first.focus();
          }}
        }}
      }});

      // Global shortcuts: Ctrl+K, Cmd+K, '/'
      document.addEventListener('keydown', (e) => {{
        if ((e.ctrlKey || e.metaKey) && e.key.toLowerCase() === 'k') {{
          e.preventDefault();
          if (modal.classList.contains('hidden')) openCommandPalette();
          else closeCommandPalette();
          return;
        }}
        const tag = document.activeElement ? document.activeElement.tagName : '';
        const isTyping = tag === 'INPUT' || tag === 'TEXTAREA' || tag === 'SELECT' || (document.activeElement && document.activeElement.isContentEditable);
        if (e.key === '/' && !isTyping && modal.classList.contains('hidden')) {{
          e.preventDefault();
          openCommandPalette();
        }}
      }});
    }})();

    // ==========================================
    // LEGAL TERMS & PRIVACY CONTROLLER (LEGAL_TERMS_PRIVACY_FRAMEWORK §3)
    // ==========================================
    (function initLegalModal() {{
      const modal = document.getElementById('legal-modal');
      const scrollBody = document.getElementById('legal-scroll-body');
      const closeBtn = document.getElementById('legal-modal-close');
      if (!modal || !scrollBody) return;

      let prevFocus = null;

      window.openLegalModal = function openLegalModal(clauseId) {{
        prevFocus = document.activeElement;
        modal.classList.remove('hidden');
        modal.classList.add('flex');
        document.body.style.overflow = 'hidden';
        if (clauseId) {{
          const target = document.getElementById(clauseId);
          if (target) target.scrollIntoView({{ behavior: 'smooth', block: 'start' }});
        }} else {{
          scrollBody.scrollTop = 0;
        }}
        if (closeBtn) {{
          closeBtn.focus();
          requestAnimationFrame(() => closeBtn.focus());
        }}
      }};

      window.closeLegalModal = function closeLegalModal() {{
        modal.classList.add('hidden');
        modal.classList.remove('flex');
        document.body.style.overflow = '';
        if (prevFocus && typeof prevFocus.focus === 'function') prevFocus.focus();
      }};

      window.scrollLegalClause = function scrollLegalClause(e, clauseId) {{
        if (e) e.preventDefault();
        const target = document.getElementById(clauseId);
        if (target) target.scrollIntoView({{ behavior: 'smooth', block: 'start' }});
      }};

      window.printLegalDocument = function printLegalDocument() {{
        document.body.classList.add('printing-legal');
        window.print();
        setTimeout(() => document.body.classList.remove('printing-legal'), 300);
      }};

      // Scrollspy on legal clauses inside modal body
      if (typeof IntersectionObserver !== 'undefined') {{
        const clauses = scrollBody.querySelectorAll('.legal-clause');
        const tocLinks = modal.querySelectorAll('[data-legal-toc]');
        const observer = new IntersectionObserver((entries) => {{
          entries.forEach(entry => {{
            if (entry.isIntersecting) {{
              const id = entry.target.id;
              tocLinks.forEach(link => {{
                link.classList.toggle('is-active', link.getAttribute('data-legal-toc') === id);
              }});
            }}
          }});
        }}, {{ root: scrollBody, rootMargin: '-15% 0px -65% 0px', threshold: 0.05 }});
        clauses.forEach(c => observer.observe(c));
      }}

      modal.addEventListener('click', (e) => {{
        if (e.target === modal) closeLegalModal();
      }});

      document.addEventListener('keydown', (e) => {{
        if (!modal.classList.contains('hidden')) {{
          if (e.key === 'Escape') {{
            e.preventDefault();
            closeLegalModal();
            return;
          }}
          if (e.key === 'Tab') {{
            window.trapModalTabFocus(e, document.getElementById('legal-modal-dialog') || modal);
          }}
        }}
      }});
    }})();

    // ==========================================
    // ACCESSIBILITY & WCAG 2.2 AA CONTROLLER + ASSISTIVE PREFERENCES
    // ==========================================
    (function initA11yModal() {{
      const modal = document.getElementById('a11y-modal');
      const dialog = document.getElementById('a11y-modal-dialog');
      const scrollBody = document.getElementById('a11y-scroll-body');
      const closeBtn = document.getElementById('a11y-modal-close');
      if (!modal || !scrollBody) return;

      const STORAGE_KEY = 'tb_a11y_prefs';
      let prevFocus = null;

      function readPrefs() {{
        let saved = {{}};
        try {{
          const raw = localStorage.getItem(STORAGE_KEY);
          if (raw) saved = JSON.parse(raw) || {{}};
        }} catch(e) {{}}
        const osReduced = Boolean(window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches);
        return {{
          reducedMotion: saved.reducedMotion !== undefined ? Boolean(saved.reducedMotion) : osReduced,
          highContrast: Boolean(saved.highContrast),
          largeText: Boolean(saved.largeText)
        }};
      }}

      function syncSwitchUI(prefs) {{
        const d = document.documentElement;
        d.classList.toggle('a11y-reduced-motion', Boolean(prefs.reducedMotion));
        d.classList.toggle('a11y-high-contrast', Boolean(prefs.highContrast));
        d.classList.toggle('a11y-large-text', Boolean(prefs.largeText));
        d.style.fontSize = prefs.largeText ? '112.5%' : '';

        const swMotion = document.getElementById('a11y-switch-motion');
        const swContrast = document.getElementById('a11y-switch-contrast');
        const swText = document.getElementById('a11y-switch-text');
        if (swMotion) swMotion.setAttribute('aria-checked', String(Boolean(prefs.reducedMotion)));
        if (swContrast) swContrast.setAttribute('aria-checked', String(Boolean(prefs.highContrast)));
        if (swText) swText.setAttribute('aria-checked', String(Boolean(prefs.largeText)));
      }}

      window.toggleA11yPref = function toggleA11yPref(key) {{
        const prefs = readPrefs();
        prefs[key] = !prefs[key];
        try {{
          localStorage.setItem(STORAGE_KEY, JSON.stringify(prefs));
        }} catch(e) {{}}
        syncSwitchUI(prefs);
        window.dispatchEvent(new CustomEvent('trinca:a11y-prefs-changed', {{ detail: prefs }}));
        const labels = {{
          reducedMotion: 'Redução de animações e movimento',
          highContrast: 'Alto contraste reforçado AAA',
          largeText: 'Tipografia ampliada'
        }};
        if (typeof window.announceA11yStatus === 'function') {{
          window.announceA11yStatus(`${{labels[key] || key}} ${{prefs[key] ? 'ativada' : 'desativada'}}.`);
        }}
      }};

      window.resetA11yPrefs = function resetA11yPrefs() {{
        try {{
          localStorage.removeItem(STORAGE_KEY);
        }} catch(e) {{}}
        const prefs = readPrefs();
        syncSwitchUI(prefs);
        window.dispatchEvent(new CustomEvent('trinca:a11y-prefs-changed', {{ detail: prefs }}));
        if (typeof window.announceA11yStatus === 'function') {{
          window.announceA11yStatus('Preferências de acessibilidade restauradas para o padrão.');
        }}
      }};

      window.openA11yModal = function openA11yModal(secId) {{
        prevFocus = document.activeElement;
        syncSwitchUI(readPrefs());
        modal.classList.remove('hidden');
        modal.classList.add('flex');
        document.documentElement.style.overflow = 'hidden';
        document.body.style.overflow = 'hidden';
        if (secId) {{
          const target = document.getElementById(secId);
          if (target) target.scrollIntoView({{ behavior: window.isReducedMotionActive() ? 'auto' : 'smooth', block: 'start' }});
        }} else {{
          scrollBody.scrollTop = 0;
        }}
        if (closeBtn) {{
          closeBtn.focus();
          requestAnimationFrame(() => closeBtn.focus());
        }}
      }};

      window.closeA11yModal = function closeA11yModal() {{
        modal.classList.add('hidden');
        modal.classList.remove('flex');
        document.documentElement.style.overflow = '';
        document.body.style.overflow = '';
        if (prevFocus && typeof prevFocus.focus === 'function') prevFocus.focus();
      }};

      window.scrollA11ySection = function scrollA11ySection(e, secId) {{
        if (e) e.preventDefault();
        const target = document.getElementById(secId);
        if (target) target.scrollIntoView({{ behavior: window.isReducedMotionActive() ? 'auto' : 'smooth', block: 'start' }});
      }};

      window.printA11yDocument = function printA11yDocument() {{
        document.body.classList.add('printing-a11y');
        window.print();
        setTimeout(() => document.body.classList.remove('printing-a11y'), 300);
      }};

      if (typeof IntersectionObserver !== 'undefined') {{
        const secs = scrollBody.querySelectorAll('.a11y-section');
        const tocLinks = modal.querySelectorAll('[data-a11y-toc]');
        const observer = new IntersectionObserver((entries) => {{
          entries.forEach(entry => {{
            if (entry.isIntersecting) {{
              const id = entry.target.id;
              tocLinks.forEach(link => {{
                link.classList.toggle('is-active', link.getAttribute('data-a11y-toc') === id);
              }});
            }}
          }});
        }}, {{ root: scrollBody, rootMargin: '-15% 0px -65% 0px', threshold: 0.05 }});
        secs.forEach(s => observer.observe(s));
      }}

      modal.addEventListener('click', (e) => {{
        if (e.target === modal) closeA11yModal();
      }});

      document.addEventListener('keydown', (e) => {{
        if (e.altKey && !e.ctrlKey && !e.metaKey && e.key.toLowerCase() === 'a') {{
          e.preventDefault();
          if (modal.classList.contains('hidden')) openA11yModal();
          else closeA11yModal();
          return;
        }}
        if (!modal.classList.contains('hidden')) {{
          if (e.key === 'Escape') {{
            e.preventDefault();
            closeA11yModal();
            return;
          }}
          if (e.key === 'Tab') {{
            window.trapModalTabFocus(e, dialog || modal);
          }}
        }}
      }});

      syncSwitchUI(readPrefs());
    }})();

    // ==========================================
    // TIER CARDS CLOCKWISE BORDER WAVE (LEFT -> RIGHT)
    
    // ==========================================
    // DIVISION CARDS BORDER WAVE (MECANICA -> ELETRONICA -> GESTAO)
    // ==========================================
    (function initDivisionBorderWave() {{
      const cards = Array.from(document.querySelectorAll('.division-card'));
      if (!cards.length) return;

      const svgNS = 'http://www.w3.org/2000/svg';
      cards.forEach(card => {{
        if (card.querySelector('.division-border-trace')) return;
        const svg = document.createElementNS(svgNS, 'svg');
        svg.setAttribute('class', 'division-border-trace');
        svg.setAttribute('aria-hidden', 'true');
        const rect = document.createElementNS(svgNS, 'rect');
        rect.setAttribute('x', '1');
        rect.setAttribute('y', '1');
        rect.setAttribute('width', '99.4%');
        rect.setAttribute('height', '99.4%');
        rect.setAttribute('rx', '16');
        rect.setAttribute('ry', '16');
        rect.setAttribute('pathLength', '100');
        svg.appendChild(rect);
        card.appendChild(svg);
      }});

      let divWaveTimer = null;

      window.triggerDivisionBorderWave = function triggerDivisionBorderWave() {{
        if (window.isReducedMotionActive()) return;
        const hero = document.getElementById('hero');
        if (!hero || !hero.classList.contains('is-active')) return;

        cards.forEach((card, idx) => {{
          setTimeout(() => {{
            if (card.matches(':hover')) return;
            card.classList.remove('is-tracing');
            void card.offsetWidth; // Force reflow
            card.classList.add('is-tracing');
            setTimeout(() => card.classList.remove('is-tracing'), 1650);
          }}, idx * 320);
        }});
      }};

      // Trigger periodically on hero view
      const heroEl = document.getElementById('hero');
      if (heroEl && typeof MutationObserver !== 'undefined') {{
        const obs = new MutationObserver(() => {{
          if (heroEl.classList.contains('is-active')) {{
            clearTimeout(divWaveTimer);
            divWaveTimer = setTimeout(() => window.triggerDivisionBorderWave(), 1200);
          }}
        }});
        obs.observe(heroEl, {{ attributes: true, attributeFilter: ['class'] }});
      }}

      // Initial trigger and periodic wave every 9 seconds
      setTimeout(() => window.triggerDivisionBorderWave(), 2200);
      setInterval(() => {{
        if (!document.hidden) window.triggerDivisionBorderWave();
      }}, 9000);
    }})();

    // ==========================================
    (function initTierBorderWave() {{
      const cards = Array.from(document.querySelectorAll('#parcerias .tier-card'));
      if (!cards.length) return;

      const svgNS = 'http://www.w3.org/2000/svg';
      cards.forEach(card => {{
        if (card.querySelector('.tier-border-trace')) return;
        const svg = document.createElementNS(svgNS, 'svg');
        svg.setAttribute('class', 'tier-border-trace');
        svg.setAttribute('aria-hidden', 'true');
        const rect = document.createElementNS(svgNS, 'rect');
        rect.setAttribute('x', '0.75');
        rect.setAttribute('y', '0.75');
        rect.setAttribute('width', '99.2%');
        rect.setAttribute('height', '99.2%');
        rect.setAttribute('rx', '12');
        rect.setAttribute('ry', '12');
        rect.setAttribute('pathLength', '100');
        svg.appendChild(rect);
        card.appendChild(svg);
      }});

      let waveTimer = null;

      window.triggerTierBorderWave = function triggerTierBorderWave() {{
        if (window.isReducedMotionActive()) return;
        const parcerias = document.getElementById('parcerias');
        if (!parcerias || !parcerias.classList.contains('is-active')) return;

        cards.forEach((card, idx) => {{
          setTimeout(() => {{
            if (card.matches(':hover')) return;
            card.classList.remove('is-tracing');
            void card.offsetWidth; // Force reflow for clean restart
            card.classList.add('is-tracing');
            setTimeout(() => card.classList.remove('is-tracing'), 1550);
          }}, idx * 260);
        }});
      }};

      // Trigger shortly after navigating to #parcerias, and occasionally every 10.5s
      const parceriasEl = document.getElementById('parcerias');
      if (parceriasEl && typeof MutationObserver !== 'undefined') {{
        const obs = new MutationObserver(() => {{
          if (parceriasEl.classList.contains('is-active')) {{
            clearTimeout(waveTimer);
            waveTimer = setTimeout(() => window.triggerTierBorderWave(), 900);
          }}
        }});
        obs.observe(parceriasEl, {{ attributes: true, attributeFilter: ['class'] }});
      }}

      setInterval(() => {{
        if (!document.hidden) window.triggerTierBorderWave();
      }}, 10500);
    }})();
  </script>

  <!-- THREE.JS 3D VIEWER (COMPATÍVEL COM HTTP/HTTPS E FILE:// SEM CORS) -->
  <script>
    (function initTrinca3DViewer() {{
      const canvasHost = document.getElementById('trinca-model-canvas');
      const placeholder = document.getElementById('trinca-model-placeholder');
      const placeholderTitle = document.getElementById('trinca-placeholder-title');
      const hints = document.getElementById('trinca-model-hints');
      const statusEl = document.getElementById('trinca-model-status');
      const rotateBtn = document.getElementById('trinca-model-rotate');
      const rotateLabel = document.getElementById('trinca-rotate-label');
      const resetBtn = document.getElementById('trinca-model-reset');
      const selectEl = document.getElementById('trinca-3d-select');
      const stageRobotTag = document.getElementById('trinca-stage-robot-tag');
      const metaName = document.getElementById('trinca-meta-name');
      const metaCat = document.getElementById('trinca-meta-cat');
      const metaDesc = document.getElementById('trinca-meta-desc');

      let renderer = null;
      let scene = null;
      let camera = null;
      let controls = null;
      let currentModelGroup = null;
      let animationFrame = 0;
      let requestNumber = 0;
      let loadedModelUrl = null;
      let gltfLoader = null;
      let stlLoader = null;
      window.currentTrinca3DRobotId = 'asterion';

      function waitForThreeBundle() {{
        return new Promise((resolve, reject) => {{
          if (window.TRINCA_THREE) return resolve(window.TRINCA_THREE);
          let attempts = 0;
          const timer = setInterval(() => {{
            attempts++;
            if (window.TRINCA_THREE) {{
              clearInterval(timer);
              resolve(window.TRINCA_THREE);
            }} else if (attempts > 160) {{
              clearInterval(timer);
              reject(new Error('three_bundle_timeout'));
            }}
          }}, 50);
        }});
      }}

      function base64ToArrayBuffer(b64) {{
        const binary = atob(b64);
        const len = binary.length;
        const bytes = new Uint8Array(len);
        for (let i = 0; i < len; i++) bytes[i] = binary.charCodeAt(i);
        return bytes.buffer;
      }}

      function loadFileProtocolModel(modelUrl) {{
        return new Promise((resolve, reject) => {{
          window.__TRINCA_3D_B64 = window.__TRINCA_3D_B64 || {{}};
          if (window.__TRINCA_3D_B64[modelUrl]) {{
            return resolve(base64ToArrayBuffer(window.__TRINCA_3D_B64[modelUrl]));
          }}
          const script = document.createElement('script');
          script.src = modelUrl + '.js';
          script.onload = () => {{
            if (window.__TRINCA_3D_B64 && window.__TRINCA_3D_B64[modelUrl]) {{
              resolve(base64ToArrayBuffer(window.__TRINCA_3D_B64[modelUrl]));
            }} else {{
              reject(new Error('b64_payload_missing'));
            }}
          }};
          script.onerror = () => reject(new Error('b64_script_error'));
          document.head.appendChild(script);
        }});
      }}

      async function fetchModelBuffer(modelUrl) {{
        if (window.location.protocol === 'file:') {{
          return loadFileProtocolModel(modelUrl);
        }}
        const resp = await fetch(modelUrl);
        if (!resp.ok) throw new Error('fetch_failed');
        return resp.arrayBuffer();
      }}

      function updateRotateLabel() {{
        if (!controls || !rotateLabel) return;
        rotateLabel.textContent = controls.autoRotate ? 'PAUSAR ROTAÇÃO' : 'GIRAR AUTOMATICAMENTE';
        if (rotateBtn) rotateBtn.setAttribute('aria-pressed', String(controls.autoRotate));
      }}

      function resize3D() {{
        if (!renderer || !camera || !canvasHost) return;
        const width = canvasHost.clientWidth;
        const height = canvasHost.clientHeight;
        if (!width || !height) return;
        camera.aspect = width / height;
        camera.updateProjectionMatrix();
        renderer.setSize(width, height, false);
      }}

      function createScene(T) {{
        if (renderer) return;
        const {{ THREE, OrbitControls, RoomEnvironment }} = T;
        const canvas = document.createElement('canvas');
        canvas.tabIndex = 0;
        canvas.style.display = 'block';
        canvas.style.width = '100%';
        canvas.style.height = '100%';
        canvas.style.touchAction = 'none';
        canvas.style.cursor = 'grab';
        canvas.setAttribute('aria-label', 'Modelo 3D interativo do robô. Arraste para girar e use a roda do mouse para aproximar.');

        renderer = new THREE.WebGLRenderer({{ canvas, alpha: true, antialias: true }});
        renderer.setPixelRatio(Math.min(window.devicePixelRatio || 1, 2));
        renderer.outputColorSpace = THREE.SRGBColorSpace;
        renderer.toneMapping = THREE.ACESFilmicToneMapping;
        renderer.toneMappingExposure = 1.15;

        scene = new THREE.Scene();
        const pmremGenerator = new THREE.PMREMGenerator(renderer);
        scene.environment = pmremGenerator.fromScene(new RoomEnvironment(), 0.04).texture;
        pmremGenerator.dispose();

        camera = new THREE.PerspectiveCamera(38, 1, 0.01, 100);
        camera.position.set(3.1, 2.0, 3.5);

        scene.add(new THREE.HemisphereLight(0xffffff, 0x2d3348, 1.8));
        const keyLight = new THREE.DirectionalLight(0xffffff, 2.6);
        keyLight.position.set(4, 6, 6);
        scene.add(keyLight);
        const fillLight = new THREE.DirectionalLight(0xdbe6ff, 1.3);
        fillLight.position.set(-5, 3, 2);
        scene.add(fillLight);
        const rimLight = new THREE.DirectionalLight(0xd62429, 1.1);
        rimLight.position.set(-3, -2, -5);
        scene.add(rimLight);

        canvasHost.appendChild(canvas);
        controls = new OrbitControls(camera, canvas);
        controls.enableDamping = true;
        controls.dampingFactor = 0.06;
        controls.enablePan = false;
        controls.minDistance = 1.6;
        controls.maxDistance = 10;
        controls.autoRotate = !window.isReducedMotionActive();
        controls.autoRotateSpeed = 1.15;
        controls.saveState();

        window.addEventListener('trinca:a11y-prefs-changed', () => {{
          if (!controls) return;
          if (window.isReducedMotionActive()) {{
            controls.autoRotate = false;
            updateRotateLabel();
          }}
        }});

        new ResizeObserver(resize3D).observe(canvasHost);
        resize3D();
      }}

      function clearModel() {{
        if (animationFrame) cancelAnimationFrame(animationFrame);
        animationFrame = 0;
        if (currentModelGroup && scene) {{
          scene.remove(currentModelGroup);
          currentModelGroup.traverse(obj => {{
            if (obj.isMesh) {{
              if (obj.geometry) obj.geometry.dispose();
              if (Array.isArray(obj.material)) obj.material.forEach(m => m.dispose());
              else if (obj.material) obj.material.dispose();
            }}
          }});
          currentModelGroup = null;
        }}
        if (renderer) renderer.domElement.hidden = true;
        if (placeholder) placeholder.style.display = 'flex';
        if (rotateBtn) rotateBtn.disabled = true;
        if (resetBtn) resetBtn.disabled = true;
      }}

      function draw3D() {{
        if (!currentModelGroup) {{
          animationFrame = 0;
          return;
        }}
        controls.update();
        renderer.render(scene, camera);
        animationFrame = requestAnimationFrame(draw3D);
      }}

      function mountNormalizedObject(T, object3D) {{
        const {{ THREE }} = T;
        createScene(T);
        const meshBox = new THREE.Box3();
        let meshCount = 0;
        object3D.updateMatrixWorld(true);
        object3D.traverse(child => {{
          if (child.isMesh && child.geometry) {{
            child.geometry.computeBoundingBox();
            const b = child.geometry.boundingBox.clone();
            b.applyMatrix4(child.matrixWorld);
            meshBox.union(b);
            meshCount++;
            if (child.material) {{
              const mats = Array.isArray(child.material) ? child.material : [child.material];
              mats.forEach(m => {{
                m.side = THREE.DoubleSide;
                if (typeof m.metalness === 'number' && m.metalness > 0.85) {{
                  m.roughness = Math.max(m.roughness || 0.25, 0.22);
                }}
              }});
            }}
          }}
        }});

        if (meshCount === 0) throw new Error('empty_mesh');
        const size = meshBox.getSize(new THREE.Vector3());
        const largest = Math.max(size.x, size.y, size.z);
        if (!Number.isFinite(largest) || largest <= 0) throw new Error('invalid_bounds');
        const center = meshBox.getCenter(new THREE.Vector3());

        const wrapper = new THREE.Group();
        const innerOffset = new THREE.Group();
        innerOffset.position.set(-center.x, -center.y, -center.z);
        innerOffset.add(object3D);
        const scaleFactor = 2.65 / largest;
        wrapper.scale.setScalar(scaleFactor);
        wrapper.add(innerOffset);

        currentModelGroup = wrapper;
        scene.add(currentModelGroup);
        controls.reset();
        renderer.domElement.hidden = false;
        if (placeholder) placeholder.style.display = 'none';
        if (hints) hints.style.display = 'flex';
        if (rotateBtn) rotateBtn.disabled = false;
        if (resetBtn) resetBtn.disabled = false;
        if (statusEl) statusEl.textContent = 'MODELO 3D INTERATIVO DISPONÍVEL';
        updateRotateLabel();
        resize3D();
        draw3D();
      }}

      async function loadModelFromBuffer(T, buffer, ext) {{
        const {{ THREE, GLTFLoader, STLLoader, DRACOLoader }} = T;
        if (!gltfLoader) {{
          gltfLoader = new GLTFLoader();
          if (DRACOLoader) {{
            const dracoLoader = new DRACOLoader();
            dracoLoader.setDecoderPath('assets/vendor/three/draco/');
            if (window.location.protocol === 'file:') {{
              dracoLoader.setDecoderConfig({{ type: 'js' }});
            }}
            gltfLoader.setDRACOLoader(dracoLoader);
          }}
        }}
        if (!stlLoader) stlLoader = new STLLoader();

        if (ext === 'stl') {{
          const geometry = stlLoader.parse(buffer);
          geometry.computeVertexNormals();
          const mesh = new THREE.Mesh(
            geometry,
            new THREE.MeshStandardMaterial({{ color: 0xc8cbd2, metalness: 0.45, roughness: 0.38, side: THREE.DoubleSide }})
          );
          mountNormalizedObject(T, mesh);
        }} else {{
          const gltf = await new Promise((resolve, reject) => {{
            gltfLoader.parse(buffer, '', resolve, reject);
          }});
          mountNormalizedObject(T, gltf.scene || gltf.scenes[0]);
        }}
      }}

      function formatRobotDesc(text) {{
        if (!text) return '';
        const patterns = [
          /(Lightweight\s*\([^)]+\)|Featherweight\s*\([^)]+\)|Hobbyweight\s*\([^)]+\)|Beetleweight\s*\([^)]+\)|Antweight\s*\([^)]+\)|Fairyweight\s*\([^)]+\)|Middleweight\s*\([^)]+\))/gi,
          /(disco vertical(?:\s*\(vertical spinner\))?|eggbeater(?:\s*\(tambor vertical\))?|vertical spinner|horizontal spinner|tambor vertical|rampa|cunha)/gi,
          /(#\d+\s+lugar(?:\s+no\s+ranking[^,.]*)?)/gi,
          /(\d+\s+pódios\s+oficiais|\d+º\s+lugar[^,.]*|RoboGames\s+\d{4}(?:\s+e\s+\d{4})?|RCX\s+[A-Z0-9]+(?:\s*\(\d{4}\))?)/gi
        ];
        let out = text;
        patterns.forEach(rx => {{
          out = out.replace(rx, '<strong class="text-white font-semibold">$1</strong>');
        }});
        return out;
      }}

      window.selectTrinca3DRobot = async function selectTrinca3DRobot(robotId) {{
        const r = (typeof robotData !== 'undefined') ? robotData[robotId] : null;
        if (!r) return;
        window.currentTrinca3DRobotId = robotId;
        if (selectEl && selectEl.value !== robotId) selectEl.value = robotId;

        if (metaName) metaName.textContent = r.name;
        if (metaCat) metaCat.textContent = r.category;
        if (metaDesc) metaDesc.innerHTML = formatRobotDesc(r.desc);
        if (stageRobotTag) stageRobotTag.textContent = `${{r.name.toUpperCase()}} · ${{r.category.toUpperCase()}}`;

        const tapLoadBtn = document.getElementById('trinca-3d-tap-load-btn');
        const modelUrl = r.model3d;
        if (modelUrl && loadedModelUrl === modelUrl && currentModelGroup) {{
          if (tapLoadBtn) tapLoadBtn.classList.add('hidden');
          resize3D();
          return;
        }}

        const currentRequest = ++requestNumber;
        loadedModelUrl = null;
        clearModel();

        if (!modelUrl) {{
          if (tapLoadBtn) tapLoadBtn.classList.add('hidden');
          if (placeholderTitle) placeholderTitle.textContent = 'MODELO EM PREPARAÇÃO';
          if (statusEl) statusEl.textContent = 'MODELO 3D EM PREPARAÇÃO';
          return;
        }}

        // 4G Mobile Guard: require explicit tap on <768px before downloading 12-56 MB GLB
        if (window.innerWidth < 768 && !window.__trinca3DUserConsented) {{
          if (placeholderTitle) placeholderTitle.textContent = `${{r.name.toUpperCase()}} · 3D PRONTO`;
          if (tapLoadBtn) tapLoadBtn.classList.remove('hidden');
          if (statusEl) statusEl.textContent = 'TOQUE PARA CARREGAR MODELO 3D';
          return;
        }}

        if (tapLoadBtn) tapLoadBtn.classList.add('hidden');
        if (placeholderTitle) placeholderTitle.textContent = 'CARREGANDO MODELO 3D…';
        if (statusEl) statusEl.textContent = 'CARREGANDO MODELO 3D…';

        try {{
          const T = await waitForThreeBundle();
          const buffer = await fetchModelBuffer(modelUrl);
          if (currentRequest !== requestNumber) return;
          const ext = modelUrl.toLowerCase().endsWith('.stl') ? 'stl' : 'glb';
          await loadModelFromBuffer(T, buffer, ext);
          loadedModelUrl = modelUrl;
        }} catch (err) {{
          console.error('Erro ao carregar modelo 3D:', err);
          if (currentRequest === requestNumber) {{
            clearModel();
            if (placeholderTitle) placeholderTitle.textContent = 'NÃO FOI POSSÍVEL CARREGAR O MODELO';
            if (statusEl) statusEl.textContent = 'MODELO 3D TEMPORARIAMENTE INDISPONÍVEL';
          }}
        }}
      }};

      if (rotateBtn) {{
        rotateBtn.addEventListener('click', () => {{
          if (controls && currentModelGroup) {{
            controls.autoRotate = !controls.autoRotate;
            updateRotateLabel();
          }}
        }});
      }}

      if (resetBtn) {{
        resetBtn.addEventListener('click', () => {{
          if (controls && currentModelGroup) {{
            controls.reset();
          }}
        }});
      }}

      window.confirmMobile3DLoad = function confirmMobile3DLoad() {{
        window.__trinca3DUserConsented = true;
        window.selectTrinca3DRobot(window.currentTrinca3DRobotId || 'asterion');
      }};

      window.addEventListener('trinca:viewer3d-visible', () => {{
        if (!currentModelGroup && window.currentTrinca3DRobotId) {{
          window.selectTrinca3DRobot(window.currentTrinca3DRobotId);
        }} else {{
          setTimeout(resize3D, 40);
        }}
      }});

      // If the 3D view is already visible when this script runs, start loading immediately
      const viewerView = document.getElementById('projects-3d-view');
      if (viewerView && !viewerView.classList.contains('hidden')) {{
        window.selectTrinca3DRobot(window.currentTrinca3DRobotId);
      }}
    }})();
  </script>
</body>
</html>'''

with open('assets/css/styles.css', 'r', encoding='utf-8') as f:
    compiled_css = f.read()

# Inline Tailwind CSS directly to guarantee 100% self-contained offline rendering
html_content = html_content.replace('/* Placeholder - to be injected with compiled CSS */', compiled_css)

with open('index.html', 'w', encoding='utf-8') as f:
    f.write(html_content)

print('SUCCESS: Generated pristine, anti-slop index.html with inlined CSS')
