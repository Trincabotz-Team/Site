import re

with open('scripts/build_refined_site.py', 'r', encoding='utf-8') as f:
    c = f.read()

# 1. FIX SYNTAX ERROR IN I18N: Escape unescaped apostrophe in impact_c3_desc
old_err = "impact_c3_desc: 'Association with cutting-edge innovation, advanced machining, and academic excellence that elevates your organization's brand reputation.',"
new_fixed = r"impact_c3_desc: 'Association with cutting-edge innovation, advanced machining, and academic excellence that elevates your organization\'s brand reputation.',"

if old_err in c:
    c = c.replace(old_err, new_fixed)
    print("1. Fixed syntax error in I18N string.")
else:
    print("Warning: old_err not found directly, checking regex")
    c = re.sub(r"elevates your organization's brand reputation\.", r"elevates your organization\'s brand reputation.", c)

# 2. REMOVE SEARCH BUTTON FROM HEADER
# The header button:
header_btn_old = '''          <!-- COMMAND PALETTE TRIGGER (Ctrl+K / ⌘K · MENU_AND_SEARCH_SYSTEM_SPEC) -->
          <button
            id="cmd-palette-trigger"
            type="button"
            onclick="openCommandPalette()"
            style="gap: 0.45rem;"
            class="touch-target px-2.5 py-1.5 rounded-lg border border-surface-border bg-surface-raised/80 hover:border-titanium-400 text-titanium-300 hover:text-white transition-all flex items-center text-xs font-mono active:scale-95"
            title="Busca Global (Ctrl+K / ⌘K)"
            aria-label="Abrir Busca Global"
          >
            <svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" class="shrink-0"><circle cx="11" cy="11" r="8"/><path d="m21 21-4.3-4.3"/></svg>
            <span class="hidden lg:inline text-[11px] uppercase tracking-wider" data-i18n="cmd_btn_label">Buscar</span>
            <kbd class="hidden sm:inline-flex items-center px-1.5 py-0.5 text-[10px] font-mono rounded bg-white/[0.06] border border-white/10 text-titanium-400">⌘K</kbd>
          </button>'''

if header_btn_old in c:
    c = c.replace(header_btn_old, '          <!-- COMMAND PALETTE MOVED TO FLOATING BUTTON -->')
    print("2. Removed search button from header.")
else:
    print("Warning: header_btn_old not found directly! Searching pattern...")
    c = re.sub(r'<!-- COMMAND PALETTE TRIGGER.*?<button\s+id="cmd-palette-trigger".*?</button>', '<!-- COMMAND PALETTE MOVED TO FLOATING BUTTON -->', c, flags=re.DOTALL)

# 3. ADD FLOATING SEARCH BUTTON IN LOWER-RIGHT CORNER
# We define the floating button HTML right before </body> or closing tags
floating_btn_html = '''
  <!-- FLOATING SEARCH ACTION BUTTON (CANTO INFERIOR DIREITO) -->
  <button
    id="cmd-palette-trigger"
    type="button"
    onclick="openCommandPalette()"
    class="floating-search-btn shadow-2xl active:scale-90 transition-all duration-300 flex items-center justify-center group"
    title="Pesquisa Global e Comandos (Ctrl+K / ⌘K)"
    aria-label="Pesquisa Global e Comandos"
  >
    <svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" class="transition-transform group-hover:scale-110">
      <circle cx="11" cy="11" r="8"/>
      <path d="m21 21-4.3-4.3"/>
    </svg>
    <span class="floating-search-tooltip font-mono text-[11px] uppercase tracking-wider font-semibold pointer-events-none">
      Buscar <kbd class="opacity-70 ml-1">⌘K</kbd>
    </span>
  </button>
'''

# Place it right after mobile-dock or before modal
dock_target = '  </nav>\n\n  <!-- ROBOT TEAR-DOWN MODAL'
if dock_target in c:
    c = c.replace(dock_target, '  </nav>\n' + floating_btn_html + '\n  <!-- ROBOT TEAR-DOWN MODAL')
    print("3. Injected floating search button.")
else:
    print("Warning: dock_target not found!")

# 4. ADD CSS FOR FLOATING SEARCH BUTTON
floating_css = '''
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
    /* On mobile (<768px), position above the bottom dock */
    @media (max-width: 767px) {{
      .floating-search-btn {{
        right: 1rem !important;
        bottom: calc(4.75rem + env(safe-area-inset-bottom, 0px)) !important;
        width: 3.25rem !important;
        height: 3.25rem !important;
      }}
    }}
    .floating-search-tooltip {{
      position: absolute;
      right: calc(100% + 0.75rem);
      top: 50%;
      transform: translateY(-50%) translateX(6px);
      background-color: rgba(14, 18, 33, 0.95);
      border: 1px solid rgba(255, 255, 255, 0.12);
      backdrop-filter: blur(12px);
      -webkit-backdrop-filter: blur(12px);
      color: #FFFFFF;
      padding: 0.35rem 0.75rem;
      border-radius: 0.5rem;
      white-space: nowrap;
      opacity: 0;
      transition: all 0.2s cubic-bezier(0.16, 1, 0.3, 1);
      box-shadow: 0 8px 24px rgba(0, 0, 0, 0.4);
    }}
    .floating-search-btn:hover .floating-search-tooltip {{
      opacity: 1;
      transform: translateY(-50%) translateX(0);
    }}
    body.theme-light .floating-search-tooltip {{
      background-color: #FFFFFF;
      border-color: rgba(15, 23, 42, 0.12);
      color: #0F172A;
      box-shadow: 0 8px 24px rgba(15, 23, 42, 0.12);
    }}
    body.theme-light .floating-search-btn {{
      box-shadow: 0 10px 28px -4px rgba(236, 49, 54, 0.4), 0 4px 12px rgba(15, 23, 42, 0.08) !important;
    }}
'''

# Add CSS to build script
target_css_insert = '    /* BANNER FAÇA PARTE DA NOSSA JORNADA (HERO BANNER) */'
if target_css_insert in c:
    c = c.replace(target_css_insert, floating_css + '\n' + target_css_insert)
    print("4. Added CSS for floating search button.")

# 5. HARMONIZE SPACING ON HERO NEW SECTIONS
# Adjust mt-20 pt-16 to consistent, breathable padding
c = c.replace(
    '<!-- 1. NOSSOS PRINCÍPIOS (MISSÃO, VISÃO E VALORES)            -->\n    <!-- ========================================================= -->\n    <div class="max-w-7xl mx-auto w-full border-t border-surface-border mt-20 pt-16">',
    '<!-- 1. NOSSOS PRINCÍPIOS (MISSÃO, VISÃO E VALORES)            -->\n    <!-- ========================================================= -->\n    <div class="max-w-7xl mx-auto w-full border-t border-surface-border mt-24 pt-20 pb-4">'
)

c = c.replace(
    '<!-- 2. NOSSAS DIVISÕES                                        -->\n    <!-- ========================================================= -->\n    <div class="max-w-7xl mx-auto w-full border-t border-surface-border mt-20 pt-16">',
    '<!-- 2. NOSSAS DIVISÕES                                        -->\n    <!-- ========================================================= -->\n    <div class="max-w-7xl mx-auto w-full border-t border-surface-border mt-24 pt-20 pb-4">'
)

c = c.replace(
    '<!-- 3. PROJETOS (DESTAQUE COM 3 EXEMPLOS DE ROBÔS CAMPEÕES)    -->\n    <!-- ========================================================= -->\n    <div class="max-w-7xl mx-auto w-full border-t border-surface-border mt-20 pt-16">',
    '<!-- 3. PROJETOS (DESTAQUE COM 3 EXEMPLOS DE ROBÔS CAMPEÕES)    -->\n    <!-- ========================================================= -->\n    <div class="max-w-7xl mx-auto w-full border-t border-surface-border mt-24 pt-20 pb-4">'
)

c = c.replace(
    '<!-- 4. FAÇA PARTE DA NOSSA JORNADA                            -->\n    <!-- ========================================================= -->\n    <div class="max-w-7xl mx-auto w-full mt-20 mb-6">',
    '<!-- 4. FAÇA PARTE DA NOSSA JORNADA                            -->\n    <!-- ========================================================= -->\n    <div class="max-w-7xl mx-auto w-full mt-24 mb-16">'
)

with open('scripts/build_refined_site.py', 'w', encoding='utf-8') as f:
    f.write(c)

print("All updates written to scripts/build_refined_site.py!")
