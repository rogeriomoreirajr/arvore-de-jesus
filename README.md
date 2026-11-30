# A Árvore de Jesus — Devocional do Advento

Site estático (HTML + JS, sem build). Seletor de dias 1–25 de dezembro; abre automaticamente no dia atual.

## Publicar no GitHub Pages
1. Coloque `index.html` e `data.js` na raiz do repositório.
2. Settings → Pages → Source: *Deploy from a branch* → `main` / `(root)`.

Link direto para um dia: `…/#dia-12`.

Conteúdo baseado no devocional de Rachel Chaney (rachelchaney.com, 2012), adaptado por Dan Bianchin, Samara Andrade e Yasmin Pinheiro Borba.

## Instalar no Android (PWA)
Publique em HTTPS (GitHub Pages serve). No Chrome do Android abra o link → menu ⋮ → **Instalar app** (ou "Adicionar à tela inicial"). Funciona offline após o primeiro acesso. Ao alterar arquivos, incremente `CACHE` em `sw.js`.
