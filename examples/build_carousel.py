import base64
import hashlib
import json
import os
import urllib.request
from pathlib import Path

CWD = Path(__file__).resolve().parent
ASSETS = CWD.parent / "assets"
IMG = ASSETS / "profile.jpeg"
GEMINI_KEY = os.environ.get("GEMINI_API_KEY", "").strip()
GEMINI_MODEL = os.environ.get("GEMINI_IMAGE_MODEL", "gemini-3.1-flash-image-preview").strip()
AI_CACHE = ASSETS / ".ai_cache"
STYLE_SUFFIX = (
    " Editorial illustration, minimalist, muted palette, soft shadows, "
    "landscape composition, negative space, no text, no watermarks."
)


def img_to_uri(path: Path) -> str:
    ext = path.suffix.lower()
    mime = "image/jpeg" if ext in (".jpg", ".jpeg") else (
        "image/png" if ext == ".png" else (
            "image/webp" if ext == ".webp" else "image/jpeg"
        )
    )
    b64 = base64.b64encode(path.read_bytes()).decode()
    return f"data:{mime};base64,{b64}"


def generate_image(prompt: str) -> Path:
    """Generate an image with Gemini (Nano Banana). Cached by prompt hash."""
    if not GEMINI_KEY:
        raise RuntimeError(
            "GEMINI_API_KEY env var not set. "
            "Get one at https://aistudio.google.com/apikey"
        )
    AI_CACHE.mkdir(parents=True, exist_ok=True)
    full_prompt = prompt.strip() + STYLE_SUFFIX
    key = hashlib.sha1(f"{GEMINI_MODEL}|{full_prompt}".lower().encode()).hexdigest()[:12]
    out = AI_CACHE / f"{key}.png"
    if out.exists():
        return out

    url = (
        f"https://generativelanguage.googleapis.com/v1beta/models/"
        f"{GEMINI_MODEL}:generateContent?key={GEMINI_KEY}"
    )
    payload = json.dumps({
        "contents": [{"parts": [{"text": full_prompt}]}],
        "generationConfig": {"responseModalities": ["Text", "Image"]},
    }).encode()
    req = urllib.request.Request(
        url, data=payload, headers={"Content-Type": "application/json"}
    )
    with urllib.request.urlopen(req, timeout=60) as r:
        data = json.load(r)

    parts = data.get("candidates", [{}])[0].get("content", {}).get("parts", [])
    for p in parts:
        inline = p.get("inlineData") or p.get("inline_data")
        if inline and inline.get("data"):
            out.write_bytes(base64.b64decode(inline["data"]))
            return out
    raise RuntimeError(f"Gemini returned no image for prompt: {prompt!r}")


avatar_uri = img_to_uri(IMG)

NAME = "Patrick Rosa"
HANDLE = "patrick_rosa"

# Light mode palette
SLIDE_BG = "#FFFFFF"
TEXT_PRIMARY = "#0F1419"
TEXT_MUTED = "#536471"
DIVIDER = "#EFF3F4"
ICON_COLOR = "#536471"
X_BLUE = "#1D9BF0"

slides = [
    {"text": "Time seguiu Clean Architecture à risca.\n\n6 meses depois, adotou IA com Claude Code.\n\nProdutividade CAIU.\n\nAdicionar um campo novo tocava 18 arquivos."},
    {"text": "Cada arquivo a mais = token a mais.\n\nCada indireção = um pulo a mais pra IA entender.\n\nCada abstração sem propósito = ruído.\n\nVocê paga pela sua escolha de design. Em dólar."},
    {"text": "Paper Navigation Paradox (2026):\n\nCom Dependency Injection, Claude Code acerta só 76% dos arquivos relevantes.\n\n1 em cada 4 arquivos críticos some. Silenciosamente."},
    {"text": "Por que a IA sugere Clean Arch quando você pede \"arquitetura boa\"?\n\nEla foi treinada com blogs sobre Event Sourcing, CQRS, Hexagonal.\n\nNinguém escreve \"fiz um CRUD em 3 arquivos e roda há 5 anos\".\n\nA média da internet é enviesada pro complexo."},
    {"text": "DDD estratégico ficou MAIS importante com IA:\n\n• Bounded context\n• Linguagem ubíqua\n• Pasta por domínio\n\nEscopo menor = menos token, menos alucinação.\n\nDDD tático (interface pra cada repo, use case pra cada CRUD) virou cerimônia."},
    {"text": "A regra que funciona:\n\n1. Monolítico com pastas por domínio\n2. Dentro: flat (entrada → lógica → persistência)\n3. Abstrai SÓ quando a dor justificar\n\nYAGNI não é novo. A IA só tornou o custo mensurável."},
    {"text": "A pergunta desconfortável:\n\nVocê defende a arquitetura do seu projeto por fundamento ou por hábito?\n\nConsegue justificar cada camada com o problema real que ela resolve?\n\nSegue @patrick_rosa — próximo post é sobre microserviços."},
]

TOTAL = len(slides)

VERIFIED_SVG = f'<svg width="18" height="18" viewBox="0 0 24 24" fill="{X_BLUE}" style="flex-shrink:0;"><path d="M22.25 12c0-1.43-.88-2.67-2.19-3.34.46-1.39.2-2.9-.81-3.91s-2.52-1.27-3.91-.81c-.66-1.31-1.91-2.19-3.34-2.19s-2.67.88-3.33 2.19c-1.4-.46-2.91-.2-3.92.81s-1.26 2.52-.8 3.91c-1.31.67-2.2 1.91-2.2 3.34s.89 2.67 2.2 3.34c-.46 1.39-.21 2.9.8 3.91s2.52 1.26 3.91.81c.67 1.31 1.91 2.19 3.34 2.19s2.68-.88 3.34-2.19c1.39.45 2.9.2 3.91-.81s1.27-2.52.81-3.91c1.31-.67 2.19-1.91 2.19-3.34zm-11.71 4.2L6.8 12.46l1.41-1.42 2.26 2.26 4.8-5.23 1.47 1.36-6.2 6.77z"/></svg>'

def media_block(s):
    if s.get("generate"):
        uris = [img_to_uri(generate_image(s["generate"]))]
    else:
        files = s.get("images") or ([s["image"]] if s.get("image") else [])
        if not files:
            return ""
        uris = [img_to_uri(ASSETS / f) for f in files]
    n = len(uris)
    base = f'margin:14px 22px 0;border-radius:16px;overflow:hidden;background:{DIVIDER};'
    if n == 1:
        return f'<div class="x-media" style="{base}aspect-ratio:16/9;border:1px solid {DIVIDER};"><img src="{uris[0]}" style="width:100%;height:100%;object-fit:cover;display:block;"></div>'
    if n == 2:
        imgs = "".join(f'<img src="{u}" style="width:100%;height:100%;object-fit:cover;">' for u in uris)
        return f'<div class="x-media" style="{base}display:grid;grid-template-columns:1fr 1fr;gap:2px;aspect-ratio:16/9;">{imgs}</div>'
    if n == 3:
        return f'<div class="x-media" style="{base}display:grid;grid-template-columns:1fr 1fr;grid-template-rows:1fr 1fr;gap:2px;aspect-ratio:16/9;"><img src="{uris[0]}" style="width:100%;height:100%;object-fit:cover;grid-row:span 2;"><img src="{uris[1]}" style="width:100%;height:100%;object-fit:cover;"><img src="{uris[2]}" style="width:100%;height:100%;object-fit:cover;"></div>'
    imgs = "".join(f'<img src="{u}" style="width:100%;height:100%;object-fit:cover;">' for u in uris[:4])
    return f'<div class="x-media" style="{base}display:grid;grid-template-columns:1fr 1fr;grid-template-rows:1fr 1fr;gap:2px;aspect-ratio:1/1;">{imgs}</div>'


def build_slide(s):
    body = s["text"].replace("\n", "<br>")
    media = media_block(s)
    return f'''
    <div class="x-slide" style="width:420px;height:525px;flex-shrink:0;background:{SLIDE_BG};display:flex;flex-direction:column;justify-content:center;">
      <div class="x-header" style="display:flex;align-items:center;gap:12px;padding:0 22px 14px;">
        <div style="width:48px;height:48px;border-radius:50%;overflow:hidden;flex-shrink:0;background:#ddd;">
          <img src="{avatar_uri}" style="width:100%;height:100%;object-fit:cover;display:block;">
        </div>
        <div style="display:flex;flex-direction:column;gap:1px;min-width:0;">
          <div style="display:flex;align-items:center;gap:4px;">
            <span class="x-font" style="font-size:16px;font-weight:700;color:{TEXT_PRIMARY};">{NAME}</span>
            {VERIFIED_SVG}
          </div>
          <span class="x-font" style="font-size:15px;font-weight:400;color:{TEXT_MUTED};">@{HANDLE}</span>
        </div>
      </div>
      <div class="x-content" style="padding:0 22px;">
        <p class="x-font" style="font-size:20px;font-weight:400;line-height:1.55;color:{TEXT_PRIMARY};margin:0;">{body}</p>
      </div>
      {media}
    </div>'''


slides_html = "".join(build_slide(s) for s in slides)
dots_html = "".join(f'<div class="x-dot" data-idx="{i}" style="width:6px;height:6px;border-radius:50%;background:{"#0F1419" if i==0 else "#CFD9DE"};transition:background .2s;cursor:pointer;"></div>' for i in range(TOTAL))

html = f'''<!DOCTYPE html>
<html lang="pt-BR">
<head>
<meta charset="UTF-8">
<title>Carousel — {NAME}</title>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&display=swap" rel="stylesheet">
<script src="https://cdn.jsdelivr.net/npm/html-to-image@1.11.11/dist/html-to-image.js"></script>
<script src="https://cdnjs.cloudflare.com/ajax/libs/jszip/3.10.1/jszip.min.js"></script>
<style>
* {{ box-sizing: border-box; }}
html, body {{ margin:0; padding:0; background:#E6ECF0; font-family:'Inter', -apple-system, BlinkMacSystemFont, 'Segoe UI', sans-serif; }}
body {{ min-height:100vh; display:flex; align-items:center; justify-content:center; padding:24px; }}
.x-font {{ font-family:'Inter', -apple-system, BlinkMacSystemFont, 'Segoe UI', sans-serif; }}
.x-frame {{ width:420px; max-width:100%; background:{SLIDE_BG}; border-radius:16px; box-shadow:0 10px 40px rgba(15,20,25,.12); overflow:hidden; border:1px solid {DIVIDER}; }}
.carousel-viewport {{ width:420px; height:525px; overflow:hidden; cursor:grab; user-select:none; background:{SLIDE_BG}; }}
.carousel-viewport:active {{ cursor:grabbing; }}
.carousel-track {{ display:flex; width:{420*TOTAL}px; transition:transform .35s cubic-bezier(.22,.61,.36,1); will-change:transform; }}
.x-dots {{ display:flex; justify-content:center; gap:6px; padding:12px 0 14px; background:{SLIDE_BG}; border-top:1px solid {DIVIDER}; }}
.x-download {{ padding:10px 16px 16px; border-top:1px solid {DIVIDER}; background:{SLIDE_BG}; }}
.x-download button {{ width:100%; padding:11px 14px; border:0; border-radius:999px; background:{TEXT_PRIMARY}; color:{SLIDE_BG}; font-size:14px; font-weight:600; cursor:pointer; transition:opacity .15s; }}
.x-download button:hover {{ opacity:.88; }}
.x-download button:disabled {{ opacity:.55; cursor:not-allowed; }}
.x-download .status {{ text-align:center; font-size:12px; color:{TEXT_MUTED}; margin-top:8px; min-height:14px; }}
</style>
</head>
<body>
<div class="x-frame">
  <div class="carousel-viewport">
    <div class="carousel-track">{slides_html}
    </div>
  </div>
  <div class="x-dots">{dots_html}</div>
  <div class="x-download">
    <button id="dl-all" class="x-font">Baixar todos como PNG</button>
    <div id="dl-status" class="status x-font"></div>
  </div>
</div>
<script>
(function() {{
  const track = document.querySelector('.carousel-track');
  const viewport = document.querySelector('.carousel-viewport');
  const dots = document.querySelectorAll('.x-dot');
  const TOTAL = {TOTAL};
  const W = 420;
  let current = 0, startX = 0, dragging = false, delta = 0;

  function go(i) {{
    current = Math.max(0, Math.min(TOTAL-1, i));
    track.style.transition = 'transform .35s cubic-bezier(.22,.61,.36,1)';
    track.style.transform = 'translateX(' + (-current * W) + 'px)';
    dots.forEach((d, idx) => d.style.background = idx === current ? '#0F1419' : '#CFD9DE');
  }}

  viewport.addEventListener('pointerdown', e => {{
    dragging = true; startX = e.clientX; delta = 0;
    track.style.transition = 'none';
    viewport.setPointerCapture(e.pointerId);
  }});
  viewport.addEventListener('pointermove', e => {{
    if (!dragging) return;
    delta = e.clientX - startX;
    track.style.transform = 'translateX(' + (-current*W + delta) + 'px)';
  }});
  viewport.addEventListener('pointerup', () => {{
    if (!dragging) return;
    dragging = false;
    if (delta < -40) go(current+1);
    else if (delta > 40) go(current-1);
    else go(current);
    delta = 0;
  }});
  viewport.addEventListener('pointercancel', () => {{ dragging = false; go(current); }});

  dots.forEach(d => d.addEventListener('click', () => go(parseInt(d.dataset.idx))));
  document.addEventListener('keydown', e => {{
    if (e.key === 'ArrowRight') go(current+1);
    if (e.key === 'ArrowLeft') go(current-1);
  }});
}})();

document.getElementById('dl-all').addEventListener('click', async () => {{
  const btn = document.getElementById('dl-all');
  const status = document.getElementById('dl-status');
  const slides = document.querySelectorAll('.x-slide');
  const zip = new JSZip();
  btn.disabled = true;
  try {{
    for (let i = 0; i < slides.length; i++) {{
      status.textContent = 'Renderizando ' + (i+1) + '/' + slides.length + '…';
      const dataUrl = await htmlToImage.toPng(slides[i], {{
        width: 420,
        height: 525,
        pixelRatio: 1080 / 420,
        cacheBust: true,
        style: {{ transform: 'none' }}
      }});
      zip.file('slide_' + (i+1) + '.png', dataUrl.split(',')[1], {{ base64: true }});
    }}
    status.textContent = 'Gerando ZIP…';
    const blob = await zip.generateAsync({{ type: 'blob' }});
    const url = URL.createObjectURL(blob);
    const a = document.createElement('a');
    a.href = url; a.download = 'carousel_slides.zip';
    document.body.appendChild(a); a.click(); a.remove();
    URL.revokeObjectURL(url);
    status.textContent = '✓ ' + slides.length + ' slides baixados (carousel_slides.zip)';
  }} catch (e) {{
    status.textContent = 'Erro: ' + e.message;
  }} finally {{
    btn.disabled = false;
  }}
}});
</script>
</body>
</html>
'''

out = CWD / "carousel.html"
out.write_text(html, encoding="utf-8")
print(f"Wrote {out} ({len(html):,} bytes)")
