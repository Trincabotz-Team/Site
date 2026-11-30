# Manual de Identidade Visual e Design System — Trincabotz CEFET-MG

Este documento especifica os tokens fundamentais, variações de contraste entre temas, escala tipográfica, regras de iconografia e física de animações do portal oficial da **Trincabotz CEFET-MG**.

---

## 1. Tokens Fundamentais de Cor

### 1.1. Paleta Tri-Modal (CSS Variables)

| Token CSS | Modo Noite (`dark`, Padrão) | Modo Meia-Noite (`midnight` / OLED) | Modo Claro (`light`) | Papel Semântico |
| :--- | :--- | :--- | :--- | :--- |
| `--color-bg` | `#0E1221` | `#000000` | `#F6F8FA` *(ref. `#meta-theme-color`)* | Fundo principal da viewport |
| `--color-surface` | `#161B33` | `#08080A` | `#FFFFFF` | Cartões, modais e contêineres elevados |
| `--color-surface-raised` | `#1D2442` | `#111114` | `#EEF2F6` | Controles secundários, pills e inputs |
| `--color-navbg` | `rgba(14, 18, 33, 0.84)` | `rgba(0, 0, 0, 0.88)` | `rgba(246, 248, 250, 0.96)` | Barra superior fixa com blur |
| `--color-border` | `rgba(255, 255, 255, 0.08)` | `rgba(255, 255, 255, 0.10)` | `rgba(15, 23, 42, 0.09)` | Divisores e bordas sutis |
| `--color-border-hover` | `rgba(236, 49, 54, 0.45)` | `rgba(236, 49, 54, 0.60)` | `rgba(236, 49, 54, 0.45)` | Borda em estado interativo |
| `--color-primary` | `#D62429` | `#D62429` | `#C81E23` | Acento principal (Vermelho Trincabotz) |
| `--color-primary-hover` | `#B91C21` | `#B91C21` | `#B0181D` | Hover de CTAs primários |
| `--color-text-main` | `#F0F2F5` | `#FFFFFF` | `#0F172A` | Títulos e corpo principal |
| `--color-text-muted` | `#A8B0BF` | `#A0A5B0` | `#1E293B` | Descrições e texto de apoio |
| `--color-text-subtle` | `#8C95A6` | `#707580` | `#334155` | Metadados e legendas |

### 1.2. Regras de Contraste em Botões e Hiperlinks
- **CTAs Primários (`.bg-primary`, `.filter-pill.active`)**: Texto sempre `#FFFFFF` em todos os temas.
- **Botões Brancos / Escuros e "Seja Membro" (`#nav-member-btn`)**:
  - **Modo Noite**: Botões brancos usam texto azul escuro (`#0E1221`); botões escuros ficam brancos com texto `#0E1221` no hover.
  - **Modo Meia-Noite**: Efeito branco no hover usa texto em preto absoluto (`#000000`).
  - **Modo Claro**: Botões brancos (incluindo *Seja Membro*) transitam para fundo `#0E1221` com texto `#FFFFFF` no hover.
- **Hiperlinks**: Hover vermelho no Modo Claro, branco no Modo Noite e vermelho no Modo Meia-Noite.

---

## 2. Escala Tipográfica e Espaçamentos

### 2.1. Pilha Tipográfica
- **Display (Títulos de Impacto)**: `'Orbitron', 'Inter', sans-serif` (`--font-display`)
- **Interface & Leitura (Sans)**: `'Inter', -apple-system, BlinkMacSystemFont, sans-serif` (`--font-sans`)
- **Técnica & Metadados (Mono)**: `'JetBrains Mono', monospace` (`--font-mono`)

### 2.2. Escala e Ritmo
- **Títulos de Seção**: Espaçamento vertical ampliado entre linhas (`leading-[1.15]` / `leading-tight`), mantendo apenas o destaque estratégico em vermelho (`--color-primary`) — sem subtítulos apagados em cinza.
- **Hero Principal**: Escala `text-5xl sm:text-7xl lg:text-[6rem] xl:text-[6.5rem]` com `leading-[0.9]`.
- **Escala de Espaçamentos Proporcionais**: Base modular de `4px`, `8px`, `12px`, `16px`, `24px`, `32px` e respiro dedicado entre seções adjacentes e entre ícones e rótulos (`gap: 0.5rem` a `0.75rem`).

---

## 3. Iconografia, Logotipos e Simbolos

- **Ícones Vetoriais de UI**: `viewBox="0 0 24 24"`, `stroke="currentColor"`, `stroke-width="2"`, `stroke-linecap="round"`, `stroke-linejoin="round"`, sem preenchimentos dissonantes.
- **Barra Inferior Mobile (`#mobile-dock`)**: Ícones padronizados em `18px x 18px` com rótulo `10px` em caixa alta (`font-mono`), área mínima de toque `44px` (WCAG).
- **Normalização de Patrocinadores**: Todas as logos de patrocinadores são padronizadas pela altura visual da logo **Treffer**, preservando proporção e leitura em fundo escuro/claro (incluindo correções de recorte/contraste em **Kaishin**, **S4E Tech** e **Carbotech**).

---

## 4. Física de Movimento e Microinterações

- **Curva Natural (Entradas e Interações)**: `--ease-natural: cubic-bezier(0.16, 1, 0.3, 1)`
- **Curva de Chaves / Controles**: `--ease-switch: cubic-bezier(0.4, 0, 0.2, 1)`
- **Propriedades GPU-Only**: Animações limitadas a `transform` e `opacity` (ex.: `@keyframes modal-scale-in` em `250ms`).
- **Isolamento Touch vs. Ponteiro**: Elevações de hover (`translateY(-1.5px)` em CTAs e `translateY(-2px)` em cartões) são encapsuladas em `@media (hover: hover) and (pointer: fine)` para evitar estados presos em telas touch.
- **Acessibilidade Vestibular**: `@media (prefers-reduced-motion: reduce)` reduz durações para `0.01ms` e desativa `scroll-behavior: smooth`.

---

## 5. Diretrizes Rígidas de Minimalismo e Anti-Slop (UI/UX Sênior)

- **Proibido "Card dentro de Card"**: Nunca aninhar caixas com bordas (`border`) e fundos elevados (`bg-surface-raised`) dentro de outro card ou seção.
- **Listas, Métricas e Canais Clean**: Blocos de estatísticas, KPIs, históricos e canais de contato devem usar layout aberto (grid com `column-gap: 2rem–3rem` e `row-gap: 1.5rem–2.25rem`), tipografia nítida e **apenas separadores horizontais sutis** (`border-b border-surface-border/50`) — sem retângulos fechados em volta de cada item.
- **Alinhamento Consistente**: Títulos, descrições e links de ação devem manter o mesmo alinhamento (à esquerda em blocos informativos), sem links centralizados perdidos no fundo de caixas vazias.
- **Espaçamento Interno Garantido em Botões**: Todo botão primário/secundário (`.agency-btn`) deve ter `padding` explícito mínimo (`0.85rem 1.75rem`) e nunca depender apenas de classes Tailwind que possam não existir no CSS pré-compilado.
- **Tratamento Gramatical**: O nome **Trincabotz** deve ser tratado sempre no masculino (**o Trincabotz**, **do Trincabotz**, **no Trincabotz**, **pelo Trincabotz**), nunca no feminino.
- **Validação Visual Obrigatória**: Toda alteração visual deve ser verificada em screenshot real antes da entrega, garantindo que nenhum print temporário permaneça na pasta raiz do projeto.
