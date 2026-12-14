# 🔨 RmdForge

<p align="center">
  <img src="https://img.shields.io/badge/RmdForge-1.1.0-c2401f?style=for-the-badge" alt="RmdForge 1.0.0">
  <img src="https://img.shields.io/badge/HTML_CSS_JS-c2401f?style=for-the-badge" alt="HTML CSS JS">
  <img src="https://img.shields.io/badge/Zero_dependencias-brightgreen?style=for-the-badge" alt="Zero dependencias">
  <img src="https://img.shields.io/badge/pt--BR-blue?style=for-the-badge" alt="pt-BR">
</p>

**Construtor visual de READMEs no navegador** — monte o README perfeito com
formulário e prévia ao vivo, sem escrever markdown na mão. Copie o markdown
pronto ou baixe o arquivo `README.md`.

<p align="center">
  <img src="assets/demo.gif" alt="RmdForge: formulário, prévia e markdown" width="860">
</p>

---

## ✨ O que dá pra fazer

- **Perfil**: nome, frase/tagline e Sobre mim
- **Redes sociais**: GitHub, Instagram, X, LinkedIn, TikTok e Discord — com badges coloridos no estilo do seu perfil
- **Tech Stack**: 20 tecnologias com badges (JavaScript, TypeScript, Python, React, Go, Haskell, Elixir, C, Git, Linux e mais)
- **Estatísticas do GitHub**: cards de estatísticas e top linguagens, com 6 temas
- **Projetos em destaque**: adicione manualmente ou **busque seus repositórios públicos do GitHub** e marque os que entram no README
- **Aparência**: 5 estilos de badge (`for-the-badge`, `flat`, `flat-square`, `plastic`, `social`) e cor de destaque
- **Prévia ao vivo**: o README renderizado do lado do formulário, atualizando a cada tecla
- **Markdown pronto**: aba com o código gerado, botão **Copiar markdown** e **Baixar README.md**
- **Modelos**: salve configurações com nome e carregue depois
- **Exemplo da Allyson**: um clique preenche tudo com os dados reais do perfil dela
- Salvamento automático no navegador, funciona com mouse, toque **e teclado**
- **Acessível**: foco visível, link "pular para o formulário", abas Prévia/Markdown com padrão ARIA e setas, anúncios `aria-live` ao copiar/baixar/salvar modelo e rótulos em todos os campos
- **Identidade própria**: visual editorial "papel e tinta" com emblema `#_` em código

## 🖥️ O editor

![Editor do RmdForge com a prévia do perfil da Allyson](assets/print-editor.png)

## 📄 O markdown gerado

![Aba Markdown com o código gerado](assets/print-markdown.png)

Exemplo do markdown que ele gera:

```markdown
# 👋 Olá, eu sou Allyson Santos

> estudante de programação na 42 · criadora de jogos e ferramentas em pt-BR

## Sobre mim

Recém-formada no ensino médio e estudante da 42. Crio jogos em pixel art...

## 🌐 Conecte-se comigo

[![Instagram](https://img.shields.io/badge/Instagram-E4405F?style=for-the-badge&logo=instagram&logoColor=white)](https://www.instagram.com/allyssntos)

## 🛠️ Tech Stack

![JavaScript](https://img.shields.io/badge/JavaScript-F7DF1E?style=for-the-badge&logo=javascript&logoColor=black) ![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)

## 📊 Estatísticas

![Estatísticas do GitHub](https://github-readme-stats.vercel.app/api?username=allyxzs&show_icons=true&theme=radical)

## 🚀 Projetos em destaque

- **[PianoMagic](https://github.com/allyxzs/pianomagic)** — Aprenda teclado tocando...
```

---

## 🚀 Como usar

Abra o `index.html` no navegador — ou use a versão publicada no GitHub Pages:

👉 **https://allyxzs.github.io/rmdforge/**

Não precisa instalar nada nem criar conta. Seus dados ficam salvos
automaticamente neste navegador (`localStorage`).

---

## ✅ Verificado

Testado de ponta a ponta num navegador headless, sem erros de JavaScript:

- Exemplo da Allyson carrega completo (19 badges shields.io no markdown, stats com `allyxzs`, 4 projetos)
- Ligar/desligar seções tira e põe o conteúdo do markdown
- Trocar o estilo do badge muda as URLs geradas (`style=flat`)
- Adicionar projeto manualmente entra no markdown e na prévia
- Baixar `README.md` gera exatamente o markdown exibido (3.522 caracteres no teste)
- Modelo salvo, página recarregada e modelo carregado de volta com os dados intactos
- Busca de repos sem internet mostra aviso claro e não quebra nada
- Acessibilidade medida: todo controle tem nome acessível, abas ARIA respondem às setas, copiar anuncia no `aria-live` e o foco por teclado tem contorno de 3px (skip link primeiro)
- Mobile 390px sem overflow horizontal

## ⚠️ Limites honestos

- **Os cards de estatísticas dependem do serviço github-readme-stats**: na verificação de 2026-12-09 ele estava pausado (HTTP 503 `DEPLOYMENT_PAUSED`), então a prévia mostra um aviso no lugar dos cards — o markdown gerado continua certo e os cards voltam a aparecer no GitHub quando o serviço voltar.
- **As imagens dos badges precisam de internet**: sem conexão, a prévia mostra os nomes sem o visual; o markdown gerado não é afetado.
- **Busca de repos usa a API pública do GitHub sem login**: funciona sem chave, mas tem limite de requisições por hora — se estourar, adicione os projetos manualmente.
- **Um modelo por navegador**: modelos e o rascunho atual ficam no `localStorage` deste navegador.

---

## 📁 Estrutura

```text
rmdforge/
├── index.html   # app completo: HTML + CSS + JS, zero dependências
├── CHANGELOG.md # histórico de versões
└── assets/
    ├── demo.gif          # formulário, prévia e markdown
    ├── print-editor.png  # o editor com a prévia da Allyson
    └── print-markdown.png # a aba Markdown
```

Licença MIT.
