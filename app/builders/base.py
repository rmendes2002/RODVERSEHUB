from datetime import date

# ─── CSS compartilhado entre todos os builders ───────────────────────────────

CSS_BASE = """
  * {{ margin: 0; padding: 0; box-sizing: border-box; }}
  @page {{ size: 1280px 720px; margin: 0; }}
  body {{ font-family: 'Inter', -apple-system, sans-serif; background: #0a0a0a; color: #f0f0f0; width: 1280px; }}
  .page {{ width: 1280px; height: 720px; overflow: hidden; page-break-after: always; display: flex; flex-direction: column; }}
  .ph  {{ display:flex;align-items:center;justify-content:space-between;padding:36px 72px 0;flex-shrink:0; }}
  .ph img {{ height:20px;opacity:.5; }}
  .phi {{ font-size:10px;color:#444;letter-spacing:.12em;text-transform:uppercase;text-align:right;line-height:1.8; }}
  .pf  {{ display:flex;justify-content:space-between;align-items:center;border-top:1px solid #1a1a1a;padding:16px 72px;margin-top:auto;flex-shrink:0; }}
  .pf-copy {{ font-size:10px;color:#333;letter-spacing:.08em; }}
  .pf-num  {{ font-size:10px;color:#444;letter-spacing:.1em; }}
  .sl {{ font-size:10px;font-weight:700;letter-spacing:.22em;color:{{cor}};text-transform:uppercase;margin-bottom:10px; }}
  /* CAPA */
  .capa {{ background:#0a0a0a;justify-content:space-between; }}
  .ctb {{ display:flex;justify-content:space-between;align-items:center;padding:36px 72px;flex-shrink:0; }}
  .ctl img {{ height:20px;opacity:.5; }}
  .ctag {{ font-size:10px;color:#444;letter-spacing:.15em;text-transform:uppercase;text-align:right;line-height:1.8; }}
  .cc {{ flex:1;display:flex;flex-direction:column;align-items:center;justify-content:center; }}
  .logos {{ display:flex;align-items:center;gap:48px;margin-bottom:32px; }}
  .lr img {{ height:150px;opacity:.95; }}
  .ld {{ width:1px;height:130px;background:#2a2a2a; }}
  .lc {{ height:150px;display:flex;align-items:center;justify-content:center; }}
  .lc img {{ max-height:150px;max-width:320px;object-fit:contain; }}
  .lct {{ font-size:56px;font-weight:900;color:#f0f0f0;letter-spacing:-.01em; }}
  .cdh {{ width:48px;height:2px;background:{{cor}};margin-bottom:20px; }}
  .cpn {{ font-size:18px;font-weight:700;color:#ccc;letter-spacing:.12em;text-transform:uppercase;margin-bottom:8px;text-align:center; }}
  .ctp {{ font-size:13px;font-weight:300;color:#555;letter-spacing:.18em;text-transform:uppercase;text-align:center; }}
  .cbb {{ display:flex;justify-content:space-between;align-items:center;padding:20px 72px;border-top:1px solid #141414;flex-shrink:0; }}
  .ccl {{ font-size:10px;color:#333;letter-spacing:.12em;text-transform:uppercase; }}
"""

def capa_html(icone_src: str, logo_tag: str, projeto: str, subtitulo: str,
              cliente: str, tag_linha1: str, tag_linha2: str, cor: str) -> str:
    return f'''<div class="page capa">
  <div class="ctb">
    <div class="ctl"><img src="logo-branco.png" alt="Rodverse"></div>
    <div class="ctag">{tag_linha1}<br>{tag_linha2}</div>
  </div>
  <div class="cc">
    <div class="logos">
      <div class="lr"><img src="{icone_src}" alt="Rodverse"></div>
      <div class="ld"></div>
      <div class="lc">{logo_tag}</div>
    </div>
    <div class="cdh"></div>
    <div class="cpn">{projeto}</div>
    <div class="ctp">{subtitulo}</div>
  </div>
  <div class="cbb">
    <div class="ccl">{cliente} · 2026</div>
    <div class="ccl">Rodverse © 2026</div>
  </div>
</div>'''

def paragrafos_html(texto: str) -> str:
    return ''.join(
        f'<p>{p.strip().replace(chr(10), " ")}</p>'
        for p in texto.strip().split('\n\n') if p.strip()
    )

def today() -> str:
    return date.today().strftime('%d / %m / %Y')
