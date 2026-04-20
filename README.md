# Carrossel estilo Twitter — Claude Code Skill

Gera carrosséis do Instagram no visual de post do X (Twitter): layout minimalista (só avatar, nome, @ e texto), formato 4:5 (1080×1350px), preview HTML interativo e download dos slides como PNG direto no navegador.

![preview](https://img.shields.io/badge/Claude_Code-skill-7c3aed) ![license](https://img.shields.io/badge/license-MIT-green)

---

## Instalação rápida

Uma linha, clonando direto na pasta de skills do Claude Code:

```bash
git clone https://github.com/jltardim/carrossel-estilo-twitter.git ~/.claude/skills/instagram-carousel-tweet
```

Pronto. Abre o Claude Code e a skill já está disponível — descoberta automática pelo nome `instagram-carousel-tweet`.

### Atualizar depois

```bash
cd ~/.claude/skills/instagram-carousel-tweet && git pull
```

### Remover

```bash
rm -rf ~/.claude/skills/instagram-carousel-tweet
```

---

## Como usar

Com a skill instalada, basta pedir pro Claude Code algo como:

> "Cria um carrossel estilo X sobre [tema] com 7 slides"
> "Me faz um carrossel tweet-style com essa transcrição: [...]"
> "Transforma esse artigo em carrossel de Instagram em estilo twitter"

O Claude vai:

1. **Perguntar o fundo** — claro (branco) ou escuro (preto)
2. **Coletar marca** — display name, @handle, selo verificado
3. **Procurar foto** automaticamente em `{seu-projeto}/assets/` ou nos assets padrão da skill
4. **Gerar o preview HTML** — slides swipeáveis, 420×525 por slide
5. **Mostrar pra revisão** antes de exportar
6. **Exportar PNGs** — botão "Baixar todos como PNG" no próprio preview (ZIP com os 7 slides a 1080×1350)

---

## Layout

Cada slide é intencionalmente minimalista:

```
┌─────────────────────────────────┐
│                                 │
│                                 │
│  [avatar] Nome ✓                │
│           @handle               │
│                                 │
│  Texto do tweet aqui.           │
│  Pode ocupar várias linhas.     │
│                                 │
│  [imagem opcional]              │
│                                 │
│                                 │
└─────────────────────────────────┘
```

- **Sem** topbar do X, sem search, sem sininho
- **Sem** engagement bar (reply/repost/like/views)
- **Sem** contador de slide (`1/7`)
- **Sem** linhas divisórias
- Formato 4:5 fixo — conteúdo centralizado verticalmente na zona segura

---

## Recursos

- **Fundo claro ou escuro** — escolha por carrossel
- **Tipografia Inter** via Google Fonts
- **Selo verificado** (SVG nativo do X)
- **Imagens opcionais por slide** — 1, 2, 3 ou 4 em grid estilo X
- **Download client-side em ZIP** — sem servidor, PNG 1080×1350 via `html-to-image` + `JSZip`
- **Export Playwright** — alternativa server-side pra automações (ver `SKILL.md`)
- **Swipe interativo** no preview (pointer events + teclas de seta)

---

## Anexando imagens aos slides

Cole suas imagens em `assets/` e referencie pelo nome no builder:

```python
slides = [
    {"text": "Tweet só texto"},
    {"text": "Com imagem", "image": "chart.png"},
    {"text": "Duas imagens", "images": ["before.jpg", "after.jpg"]},
    {"text": "2×2 grid", "images": ["a.jpg", "b.jpg", "c.jpg", "d.jpg"]},
]
```

A skill converte pra base64, monta o layout correto (1 fullwidth, 2 side-by-side, 3 com uma grande + 2 stacked, 4 em grid 2×2) e garante que tudo caiba no 4:5.

---

## Estrutura do repo

```
carrossel-estilo-twitter/
├── SKILL.md              # a skill em si (carregada pelo Claude Code)
├── README.md             # este arquivo
├── assets/
│   └── profile.jpeg      # foto de exemplo (substitua pela sua)
└── examples/
    └── build_carousel.py # exemplo funcional completo (7 slides)
```

---

## Testando o exemplo

```bash
cd examples
python3 build_carousel.py
# abre carousel.html no navegador, ou:
python3 -m http.server 8000
# acessa http://localhost:8000/carousel.html
```

Clica em **"Baixar todos como PNG"** e pronto — `carousel_slides.zip` com os 7 slides prontos pra postar.

---

## Branches

- **`main`** — versão enxuta (só texto, sem imagens)
- **[`with-images`](../../tree/with-images)** — imagens manuais por slide (1, 2, 3 ou 4 em grid)
- **[`ai-images`](../../tree/ai-images)** — imagens manuais + geração automática via Nano Banana (Gemini)

## Recomendações que vêm por aí

- Conteúdo externalizado em `slides.json`/`slides.yml`
- Ênfase tipográfica (**negrito**, destaque colorido, hook grande)
- Quote tweets / reply blocks
- Link preview cards pro CTA
- Export CLI nativo (`--export` sem botão manual)

---

## Licença

MIT — use, modifique, publique. Um creditinho é gentileza, não obrigação.
