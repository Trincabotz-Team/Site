# Changelog & Protocolo de Commits — Trincabotz CEFET-MG

Este arquivo mantém o registro semântico de versões do portal e estabelece o padrão obrigatório de *Conventional Commits* para o projeto.

---

## 1. Protocolo de Commits Semânticos (Conventional Commits)

Todo commit deve seguir o formato:

```text
tipo(escopo): descrição imperativa concisa

- Detalhe ou motivação da alteração
- Referência a arquivos ou componentes alterados
```

**Tipos permitidos**:
- `feat`: Novo recurso ou funcionalidade para o usuário final.
- `fix`: Correção de bug ou comportamento inesperado.
- `style`: Ajustes estéticos, CSS, espaçamentos e paleta sem alteração de lógica.
- `refactor`: Reestruturação de código sem mudar o comportamento externo.
- `perf`: Otimização de performance, memória ou latencia.
- `docs`: Criação ou atualização de documentação e diretrizes.
- `chore`: Atualização de dependências, scripts de build ou configurações de ambiente.

---

## 2. Registro de Versões (Version Changelog)

| Versão | Data | Resumo das Mudanças | Breaking Changes & Armadilhas Resolvidas |
| :--- | :--- | :--- | :--- |
| **v2.2.0** | 2026-11-23 | • **Command Palette Global (`#cmd-palette-modal`)** com atalhos `Ctrl+K`, `⌘K`, `/`, *Lazy Indexing*, normalização sem acentos, destaque `<mark class="search-hl">`, navegação por setas/Enter, estado vazio e Focus Trap.<br>• **Marco Jurídico & LGPD (`#legal-modal`)** com 8 cláusulas canônicas, tabela de ciclo de vida *Local-First*, sumário Scrollspy e `@media print` para PDF.<br>• **Controlador Unificado (`window.ativarPagina`)** sincronizando menu desktop, `#mobile-dock`, hash e vibração háptica (`8ms`).<br>• **Física de Animação** (`prefers-reduced-motion`, `@media (hover: hover)`, `.modal-animate-in`).<br>• **Documentação Normativa** (`README.md`, `DESIGN.md`, `CHANGELOG.md`, `docs/CASE_STUDY.md`, `assets/docs/legacy/README.md`). | **Armadilhas resolvidas**: `robotData` era um objeto mapeado por ID (não array), corrigido com `Object.values(robotData)`; classes `.sr-only` e `max-h-[90dvh]` ausentes do CSS pré-compilado foram substituídas por `aria-label` e `style="max-height: 88dvh;"`; `r.weight` inexistente substituído por `[r.weapon, r.armor, r.chassis].filter(Boolean)`. |
| **v2.1.0** | 2026-11-23 | • **Barra Inferior Mobile (`#mobile-dock`)** fixa na zona do polegar com 6 destinos (`Início`, `Sobre`, `Robôs`, `Ações`, `Apoio`, `Equipe`), CSS explícito para posicionamento e `padding-bottom` no rodapé mobile.<br>• **Rodapé Corporativo**: remoção de badges antigos, adição do minimapa Campus II e botões sociais (Instagram, YouTube, LinkedIn).<br>• **Regras de Contraste & Identidade**: correção de logos (Kaishin, Treffer, S4E Tech, Carbotech, CapCut), troca de "Diretoria" por "Capitania", idioma `Português BR (BR)` e hover tri-modal em botões e links. | **Armadilha resolvida**: Utilitários `bottom-3`, `inset-x-3` e `w-14 h-11` não estavam no CSS pré-compilado, deslocando a dock para fora da tela e comprimindo ícones; resolvido com regras CSS explícitas para `#mobile-dock` e remoção de `w-14 h-11` nos itens. |
| **v2.0.0** | 2026-11-22 | • Consolidação do gerador estático [`scripts/build_refined_site.py`](./scripts/build_refined_site.py) produzindo [`index.html`](./index.html) autocontido com CSS inlined.<br>• Implementação do motor de temas tri-modal (`Noite`, `OLED`, `Claro`), i18n trilíngue (`pt`/`en`/`es`) e catálogo de robôs com modal técnico. | **Breaking change**: Fluxo de produção migrado do protótipo Next.js (`src/`) para geração estática offline-ready em `index.html`. |
| **v1.0.0** | 2026-11-22 | • Protótipo inicial da plataforma em Next.js (`src/app`, `src/components`) com estrutura inicial de seções e dados em `trincabotz_data.json`. | Base inicial superada pela arquitetura estática v2.0.0. |
