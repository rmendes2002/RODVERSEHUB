from .base import CSS_BASE, capa_html, paragrafos_html, today

def build_roteiro_html(cliente, projeto, tipo, checkpoint, cor,
                       def_titulo, def_texto, cenas, logo_tag) -> str:

    badges = ''.join([f'<div class="pb">Plano {c["num"]:02d}</div>' for c in cenas])
    paragrafos = paragrafos_html(def_texto)

    cenas_slides = ''
    for i, c in enumerate(cenas):
        pn = i + 3
        if c['img']:
            fname = f'cena{c["num"]}{c["ext"]}'
            img_tag = f'<img src="{fname}" alt="Plano {c["num"]:02d}"><div class="cio"></div>'
        else:
            img_tag = f'<span class="iph">Imagem · Plano {c["num"]:02d}</span>'
        local_html = f'<div class="cl">{c["local"]}</div>' if c['local'] else ''

        cenas_slides += f'''<div class="page cp">
  <div class="cih">{img_tag}</div>
  <div class="cif">
    <div>
      <div class="cnl">Plano {c["num"]:02d}</div>
      {local_html}
      <div class="cdiv"></div>
      <div class="cd">{c["desc"]}</div>
    </div>
    <div class="cf">
      <div class="cfl"><img src="logo-branco.png" alt="Rodverse"></div>
      <div class="cfn">{pn:02d}</div>
    </div>
  </div>
</div>'''

    css = CSS_BASE.replace('{{cor}}', cor)

    return f'''<!DOCTYPE html><html lang="pt-BR"><head><meta charset="UTF-8">
<style>
{css}
  .dp {{ background:#0f0f0f;padding:0 72px;justify-content:space-between; }}
  .db {{ display:grid;grid-template-columns:1fr 1fr;gap:48px;flex:1;align-items:center;padding:40px 0 24px; }}
  .dt {{ font-size:28px;font-weight:800;line-height:1.15;letter-spacing:-.02em;color:#f0f0f0;max-width:520px;margin-bottom:20px; }}
  .dtxt {{ font-size:12.5px;font-weight:300;line-height:1.85;color:#888; }}
  .dtxt p {{ margin-bottom:12px; }}
  .pbl {{ font-size:10px;font-weight:600;letter-spacing:.2em;color:#444;text-transform:uppercase;margin-bottom:14px; }}
  .pbg {{ display:grid;grid-template-columns:1fr 1fr;gap:8px; }}
  .pb {{ background:#141414;border:1px solid #1e1e1e;border-radius:3px;padding:12px 14px;font-size:12px;font-weight:600;color:#f0f0f0;letter-spacing:.08em;text-transform:uppercase; }}
  .cp {{ flex-direction:row; }}
  .cih {{ width:640px;height:720px;flex-shrink:0;overflow:hidden;position:relative;background:#141414;display:flex;align-items:center;justify-content:center; }}
  .cih img {{ width:100%;height:100%;object-fit:cover; }}
  .cio {{ position:absolute;inset:0;background:linear-gradient(to right,transparent 60%,#0f0f0f); }}
  .iph {{ font-size:10px;color:#2a2a2a;letter-spacing:.2em;text-transform:uppercase; }}
  .cif {{ flex:1;background:#0f0f0f;padding:56px 52px;display:flex;flex-direction:column;justify-content:space-between; }}
  .cnl {{ font-size:48px;font-weight:900;letter-spacing:-.02em;color:{cor};text-transform:uppercase;margin-bottom:16px;line-height:1; }}
  .cl  {{ font-size:13px;color:#666;letter-spacing:.1em;text-transform:uppercase;margin-bottom:16px; }}
  .cdiv {{ width:32px;height:2px;background:{cor};margin-bottom:20px; }}
  .cd  {{ font-size:12.5px;font-weight:300;line-height:1.8;color:#888; }}
  .cf  {{ display:flex;justify-content:space-between;align-items:flex-end;border-top:1px solid #1a1a1a;padding-top:16px; }}
  .cfl img {{ height:16px;opacity:.4; }}
  .cfn {{ font-size:10px;color:#444;letter-spacing:.1em; }}
</style></head><body>
{capa_html("icone-branco.png", logo_tag, projeto, f"Roteiro · {tipo}",
           cliente, f"ROTEIRO · CHECK POINT {checkpoint}", today(), cor)}
<div class="page dp">
  <div class="ph"><img src="logo-branco.png" alt="Rodverse">
    <div class="phi">{cliente} · {projeto}<br>Check Point {checkpoint}</div></div>
  <div class="db">
    <div>
      <div class="sl" style="color:{cor}">Defesa de Conceito</div>
      <div class="dt">{def_titulo}</div>
      <div class="dtxt">{paragrafos}</div>
    </div>
    <div>
      <div class="pbl">Estrutura de Planos</div>
      <div class="pbg">{badges}</div>
    </div>
  </div>
  <div class="pf"><div class="pf-copy">Rodverse © 2026</div><div class="pf-num">01</div></div>
</div>
{cenas_slides}
</body></html>'''
