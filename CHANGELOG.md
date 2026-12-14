# Changelog — RmdForge

## 1.1.0 — 2026-12-14

Identidade visual própria e acessibilidade (o rmdforge era o único Forge que
ainda não tinha recebido o tratamento de a11y do sprint de 2026-12-13).

### Visual

- Nova identidade editorial "papel e tinta", própria do projeto: fundo papel
  pontilhado, tinta azul-petróleo, vermelho-telha e verde-azulado, título em
  serifada, rótulos em fonte mono e emblema `#_` desenhado em código — sai o
  roxo/rosa padronizado dos Forges (não havia sprite da Lia neste projeto).
- Prints e GIF do README regenerados com o novo visual.

### Acessibilidade

- Foco visível por teclado em todos os controles (contorno de 3px) e link
  "Pular para o formulário" como primeiro elemento focável.
- Abas Prévia/Markdown com padrão ARIA completo: `tablist`/`tab`/`tabpanel`,
  `aria-selected`, navegação com setas, Home e End.
- Regiões `aria-live` anunciam copiar, baixar, carregar exemplo, salvar/
  carregar/apagar modelo, remover projeto e o resultado da busca de repos.
- Campos de projeto ganharam `aria-label` numerado ("Nome do projeto 1"…),
  assim como o nome do modelo, o seletor de modelos e o markdown gerado.
- O `alert()` ao salvar modelo sem nome virou anúncio acessível com foco
  voltando para o campo; adicionar projeto foca o campo novo.
- Respeita `prefers-reduced-motion`.

### Verificação

- `verify.py` ganhou checks reais de a11y (todo controle com nome acessível,
  abas ARIA + setas, anúncio no `aria-live` ao copiar, foco visível medido
  via Tab) e de mobile (390px sem overflow horizontal) — tudo verde em
  navegador headless, sem erros de JS.

## 1.0.0 — 2026-12-09

- Lançamento: construtor visual de READMEs com formulário e prévia ao vivo,
  badges de redes sociais e tech stack, cards de estatísticas do GitHub,
  projetos manuais ou buscados da API pública do GitHub, 5 estilos de badge,
  copiar/baixar o markdown, modelos salvos no navegador e exemplo da Allyson.
