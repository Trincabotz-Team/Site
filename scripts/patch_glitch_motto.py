#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Patch build_refined_site.py to implement:
- Hero headline motto: "BEWARE OF THE" + rotating dynamic word:
  DOG (red)
  HEAVY (red)
  ROAR (red)
  BRs (green and yellow representing Brazilian flag)
  TRINCA (red)
- High-tech kinetic glitch effect on transition and periodic micro-glitch.
"""

with open('scripts/build_refined_site.py', 'r', encoding='utf-8') as f:
    content = f.read()

# 1. Add CSS rules in <style> block before </style>
css_to_add = """
    /* ========================================================= */
    /* HERO GLITCH TEXT ENGINE (BEWARE OF THE DOG / ROTATING)    */
    /* ========================================================= */
    .hero-glitch-word {
      position: relative;
      display: inline-block;
      text-transform: uppercase;
      font-weight: 900;
      letter-spacing: -0.02em;
      transition: color 150ms ease, filter 150ms ease;
    }

    /* Red theme words (DOG, HEAVY, ROAR, TRINCA) */
    .hero-glitch-word.word-red {
      color: #EC3136;
      text-shadow: 0 0 24px rgba(236, 49, 54, 0.5), 0 0 45px rgba(236, 49, 54, 0.25);
    }

    /* Brazilian flag theme word (BRs: Verde e Amarelo do Brasil) */
    .hero-glitch-word.word-brasil,
    .text-brasil {
      background: linear-gradient(100deg, #00A859 0%, #00C853 42%, #FFDF00 58%, #FFD700 100%);
      -webkit-background-clip: text;
      -webkit-text-fill-color: transparent;
      display: inline-block;
      filter: drop-shadow(0 0 16px rgba(0, 200, 83, 0.45)) drop-shadow(0 0 24px rgba(255, 215, 0, 0.45));
    }

    body.theme-light .hero-glitch-word.word-brasil,
    body.theme-light .text-brasil {
      background: linear-gradient(100deg, #008744 0%, #008744 45%, #D49B00 55%, #D49B00 100%);
      -webkit-background-clip: text;
      -webkit-text-fill-color: transparent;
      filter: drop-shadow(0 0 4px rgba(0, 0, 0, 0.15));
    }

    /* Active Glitch State */
    .hero-glitch-word.is-glitching {
      animation: heroGlitchBurst 340ms steps(2, end) forwards;
    }

    .hero-glitch-word.is-glitching::before,
    .hero-glitch-word.is-glitching::after {
      content: attr(data-text);
      position: absolute;
      top: 0;
      left: 0;
      width: 100%;
      height: 100%;
      pointer-events: none;
    }

    .hero-glitch-word.is-glitching::before {
      left: 2px;
      text-shadow: -2px 0 #00ffff;
      clip-path: polygon(0 15%, 100% 15%, 100% 45%, 0 45%);
      animation: heroGlitchSlice1 340ms infinite linear alternate-reverse;
      opacity: 0.85;
    }

    .hero-glitch-word.is-glitching::after {
      left: -2px;
      text-shadow: -2px 0 #EC3136;
      clip-path: polygon(0 60%, 100% 60%, 100% 85%, 0 85%);
      animation: heroGlitchSlice2 340ms infinite linear alternate-reverse;
      opacity: 0.85;
    }

    @keyframes heroGlitchBurst {
      0% { transform: translate(0); }
      20% { transform: translate(-3px, 1.5px) skewX(-2deg); }
      40% { transform: translate(3px, -1.5px) skewX(2deg); filter: brightness(1.3); }
      60% { transform: translate(-2px, -1px); }
      80% { transform: translate(1px, 2px); }
      100% { transform: translate(0); }
    }

    @keyframes heroGlitchSlice1 {
      0% { clip-path: polygon(0 10%, 100% 10%, 100% 35%, 0 35%); transform: translate(-3px); }
      50% { clip-path: polygon(0 40%, 100% 40%, 100% 65%, 0 65%); transform: translate(3px); }
      100% { clip-path: polygon(0 70%, 100% 70%, 100% 90%, 0 90%); transform: translate(-2px); }
    }

    @keyframes heroGlitchSlice2 {
      0% { clip-path: polygon(0 25%, 100% 25%, 100% 50%, 0 50%); transform: translate(3px); }
      50% { clip-path: polygon(0 60%, 100% 60%, 100% 80%, 0 80%); transform: translate(-3px); }
      100% { clip-path: polygon(0 5%, 100% 5%, 100% 20%, 0 20%); transform: translate(2px); }
    }
  </style>"""

if '/* Sticker micro-interactions (Content sections only) */' in content:
    target_str = '  </style>'
    # Find last occurrence of </style> in head
    head_style_end = content.find('  </style>\n</head>')
    if head_style_end != -1:
        content = content[:head_style_end] + css_to_add + content[head_style_end + len(target_str):]
        print("SUCCESS: Added glitch CSS styles")
    else:
        print("ERROR: </style></head> not found")

# 2. Update Hero <h1> title
old_h1 = """            <h1 class="font-display font-black text-5xl sm:text-7xl lg:text-8xl tracking-[-0.03em] text-white uppercase leading-[0.92]">
              <span data-i18n="hero_title_1">ENGENHARIA</span><br>
              <span class="text-white" data-i18n="hero_title_2">DE COMBATE & AUTONOMIA</span>
            </h1>"""

new_h1 = """            <h1 class="font-display font-black text-5xl sm:text-7xl lg:text-8xl tracking-[-0.03em] uppercase leading-[0.92]">
              <span class="text-white">BEWARE OF THE</span><br>
              <span id="hero-glitch-word" class="hero-glitch-word word-red" data-text="DOG">DOG</span>
            </h1>"""

if old_h1 in content:
    content = content.replace(old_h1, new_h1)
    print("SUCCESS: Replaced hero <h1> title with BEWARE OF THE DOG")
else:
    print("ERROR: old_h1 not found")

# 3. Add initHeroGlitchEngine() in <script> section
# Notice all JavaScript curly braces must be doubled for Python f-string {{ and }}
glitch_js_code = """    // ==========================================
    // HERO GLITCH MOTTO ENGINE (BEWARE OF THE DOG / ROTATING)
    // Sequences: DOG (red) -> HEAVY (red) -> ROAR (red) -> BRs (Brasil) -> TRINCA (red)
    // ==========================================
    (function initHeroGlitchEngine() {{
      const el = document.getElementById('hero-glitch-word');
      if (!el) return;

      const WORDS = [
        {{ text: 'DOG', type: 'red' }},
        {{ text: 'HEAVY', type: 'red' }},
        {{ text: 'ROAR', type: 'red' }},
        {{ text: 'BRs', type: 'brasil' }},
        {{ text: 'TRINCA', type: 'red' }}
      ];

      const GLYPHS = '#!?/X90%&@DOG8317<>*[]_';
      let wordIdx = 0;
      let isBusy = false;

      function glitchTransition() {{
        if (isBusy || document.hidden) return;
        isBusy = true;

        const nextIdx = (wordIdx + 1) % WORDS.length;
        const target = WORDS[nextIdx];
        const prevText = WORDS[wordIdx].text;
        
        el.classList.add('is-glitching');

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
        if (isBusy || document.hidden) return;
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

    // Mobile Dock Active State Observer (Regra 2.3)"""

old_dock_observer_header = """    // Mobile Dock Active State Observer (Regra 2.3)"""

if old_dock_observer_header in content:
    content = content.replace(old_dock_observer_header, glitch_js_code)
    print("SUCCESS: Added initHeroGlitchEngine()")
else:
    print("ERROR: old_dock_observer_header not found")

with open('scripts/build_refined_site.py', 'w', encoding='utf-8') as f:
    f.write(content)

print("ALL PATCHES APPLIED TO build_refined_site.py")
