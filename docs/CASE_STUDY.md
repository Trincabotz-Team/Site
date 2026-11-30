# Case Study Executivo: Portal Institucional Trincabotz CEFET-MG

## 1. Cabeçalho Executivo
- **Produto**: Portal Oficial e Catálogo Técnico — Equipe Trincabotz CEFET-MG
- **Papel**: Product Design, Frontend Architecture & Design Systems Engineering
- **Período de Execução**: Novembro de 2026
- **Ecossistema de Usuários**: Estudantes candidatos ao Processo Seletivo, patrocinadores corporativos (cotas Diamante/Ouro/Prata), comunidade acadêmica do CEFET-MG e público de competições de robótica (RCX, Winter Challenge, Technoxian).

---

## 2. Resumo Executivo
O portal da **Trincabotz CEFET-MG** foi reengenheirado para atuar simultaneamente como vitrine de engenharia competitiva, canal de captação de patrocínios corporativos e porta de entrada para novos membros. A plataforma entrega navegação SPA instantânea, catálogo técnico pesquisável com Command Palette (`⌘K` / `Ctrl+K`), três modos de contraste (Noite, OLED e Claro), suporte trilíngue (`BR`, `EN`, `ES`) e transparência jurídica alinhada à LGPD em um único artefato HTML autocontido.

---

## 3. Diagnóstico do Estado Inicial (As Dores)
1. **Inconsistência Visual e "Síndrome de Template"**: Logotipos de patrocinadores exibiam alturas desalinhadas, fundos contrastantes e bugs de recorte (Kaishin, S4E Tech, Carbotech, CapCut); títulos possuíam baixo espaçamento entre linhas e subtítulos apagados em cinza.
2. **Contraste Frágil entre Temas**: Botões primários, secundários ("Seja Membro") e hiperlinks não respondiam de maneira uniforme às transições entre os modos Claro, Noite (`#0E1221`) e Meia-Noite (`#000000`).
3. **Atrito na Navegação Mobile**: Ausência de barra fixa na zona de alcance do polegar para alternar entre as 6 seções principais em telas pequenas, além de utilitários CSS ausentes do bundle pré-compilado.
4. **Ausência de Busca Global e Blindagem Jurídica**: Usuários precisavam rolar até a seção de projetos para buscar um robô específico, e o rodapé carecia de termos de uso, disclaimer institucional do CEFET-MG e política LGPD formalizada.

---

## 4. Princípios de Design e Direção de Arte
- **Estética Industrial & Anti-Slop**: Superfícies escuras precisas (`#0E1221` / `#000000`), acento cirúrgico em Vermelho Trincabotz (`#D62429`), tipografia técnica combinando `Orbitron` (display), `Inter` (leitura) e `JetBrains Mono` (dados e comandos).
- **Hierarquia Limpa**: Remoção de badges redundantes do rodapé, incorporação de minimapa do Campus II e canais sociais diretos, além de nomenclatura institucional fiel à equipe (**Capitania** em vez de Diretoria).
- **Ergonomia Mobile-First**: Barra inferior flutuante (`#mobile-dock`) com 6 ícones vetoriais uniformes (`18px`) e área de toque WCAG (`>= 44px`).

---

## 5. Arquitetura de Engenharia e Tecnologias
- **Gerador Estático Autocontido**: Script Python ([`scripts/build_refined_site.py`](../scripts/build_refined_site.py)) consolida HTML, dados JSON ([`trincabotz_data.json`](../trincabotz_data.json)), CSS compilado ([`assets/css/styles.css`](../assets/css/styles.css)) e lógica Vanilla JS em um único [`index.html`](../index.html) offline-ready.
- **Single Source of Navigation Truth**: Controlador [`window.ativarPagina(pagina, origem)`](../scripts/build_refined_site.py) mantém menu desktop, barra mobile, URL e feedback háptico (`navigator.vibrate(8)`) sincronizados sem recarregamentos.
- **Command Palette com Lazy Indexing**: Construção de índice apenas na primeira abertura ou via `requestIdleCallback`, busca sem acentos (`normalize('NFD')`), destaque em tempo real (`<mark class="search-hl">`) e Focus Trap completo.
- **Legal Design (LGPD)**: Modal jurídico com 8 cláusulas canônicas, tabela de ciclo de vida *Local-First*, sumário lateral com Scrollspy e folha `@media print` dedicada para exportação em PDF.

---

## 6. Resultados e Métricas de Impacto
- **Zero Erros em Runtime**: Validado via Playwright automatizado sem erros de console ou exceções JS (`errors: []`).
- **Paridade Desktop & Mobile**: Verificação automatizada em `1440x900` e `390x844` confirmando ausência de overflow horizontal (`overflowX: false`), alinhamento de `18px` nos 6 ícones da dock e alternância trilíngue completa (`pt`, `en`, `es`).
- **Acessibilidade e Performance**: Animações restritas à GPU (`transform`/`opacity`), respeito integral a `prefers-reduced-motion` e isolamento de hover para ponteiro fino (`@media (hover: hover)`).

---

## 7. Lições Aprendidas e Próximos Passos
- **Lições Aprendidas**: CSS pré-compilado exige verificação visual e computada no navegador sempre que novas classes utilitárias são introduzidas; estruturas de dados em JS (`robotData` como dicionário vs. array) devem ser validadas diretamente na fonte antes da indexação.
- **Próximos Passos**: Automatizar testes regressivos de Playwright a cada build de [`scripts/build_refined_site.py`](../scripts/build_refined_site.py) e arquivar módulos antigos do protótipo `src/` conforme a política de custódia em [`assets/docs/legacy/README.md`](../assets/docs/legacy/README.md).
