# Política de Custódia e Arquivamento de Legados

Este diretório (`assets/docs/legacy/`) destina-se à preservação segura de arquivos, protótipos de tela, estilos antigos e documentos descontinuados do portal **Trincabotz CEFET-MG**.

---

## 1. Estrutura de Custódia

- `assets/docs/legacy/`: Telas, scripts ou componentes substituídos em versões anteriores (ex.: protótipos iniciais ou versões legadas de páginas).
- `assets/docs/design/`: Ativos fonte de design (`.fig`, `.psd`, `.ai`, `.svg` originais) que não vão diretamente para produção.
- `assets/docs/`: Documentos institucionais públicos ativos (como `midia_kit_trincabotz.pdf` e `proposta_parceria_trincabotz_2025.pdf`).

---

## 2. Regra de Isolamento em Produção

1. **Zero Dependência Ativa**: Nenhum arquivo de produção ([`index.html`](../../../index.html), [`scripts/build_refined_site.py`](../../../scripts/build_refined_site.py), `js/` ou `css/`) pode importar, carregar ou referenciar arquivos armazenados em `assets/docs/legacy/`.
2. **Cabeçalho Obrigatório de Depreciação**: Todo arquivo movido para esta pasta deve conter no topo um comentário ou cabeçalho indicando:
   - Versão em que foi descontinuado (ex.: `v2.0.0`);
   - Data do arquivamento;
   - Módulo ou arquivo atual que o substituiu.

### Exemplo de Cabeçalho

```text
DEPRECATED: Descontinuado na v2.0.0 (2026-11-22)
Substituído por: scripts/build_refined_site.py -> index.html
Motivo: Migração para build estático autocontido com CSS inlined.
```
