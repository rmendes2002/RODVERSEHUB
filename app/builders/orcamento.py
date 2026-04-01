from .base import CSS_BASE, capa_html, paragrafos_html, today

COR = '#ccf656'

def build_orcamento_html(cliente, projeto, tipo, prazo, duracao,
                         intro_titulo, intro_texto, pacotes, refs, logo_tag) -> str:

    intro_ps = paragrafos_html(intro_texto)

    pacotes_html = ''
    for p in pacotes:
        dest = ' destaque' if p['destaque'] else ''
        pacotes_html += f'''<div class="pc{dest}">
  <div class="pi"><div class="pn">{p["nome"]}</div><div class="pd">{p["desc"]}</div></div>
  <div class="pp"><div class="pv">R$ {p["valor"]}</div><div class="pvl">Valor total</div></div>
</div>'''

    moodboard_html = ''
    if refs:
        cols = min(5, max(3, len(refs)))
        rows = -(-len(refs) // cols)
        items = ''.join([f'<div class="mi"><img src="{r}" alt="ref"></div>' for r in refs])
        moodboard_html = f'''<div class="page rp">
  <div class="ph"><img src="logo-branco.png" alt="Rodverse">
    <div class="phi">{cliente} · {projeto}<br>Referências Visuais</div></div>
  <div class="rb">
    <div class="sl" style="color:{COR}">Referências Visuais</div>
    <div class="mb cols{cols}" style="grid-template-rows:repeat({rows},220px)">{items}</div>
  </div>
  <div class="pf"><div class="pf-copy">Rodverse © 2026</div><div class="pf-num">02</div></div>
</div>'''

    val_num = '03' if refs else '02'
    css = CSS_BASE.replace('{{cor}}', COR)

    return f'''<!DOCTYPE html><html lang="pt-BR"><head><meta charset="UTF-8">
<style>
{css}
  .ip {{ background:#0f0f0f;padding:0 72px;justify-content:space-between; }}
  .ib {{ display:grid;grid-template-columns:1fr 1fr;gap:64px;flex:1;align-items:center;padding:40px 0 24px; }}
  .it {{ font-size:32px;font-weight:800;line-height:1.1;letter-spacing:-.02em;color:#f0f0f0;margin-bottom:20px; }}
  .itxt {{ font-size:13px;font-weight:300;line-height:1.9;color:#888; }}
  .itxt p {{ margin-bottom:12px; }}
  .si {{ display:flex;flex-direction:column;gap:10px; }}
  .sitem {{ display:flex;align-items:flex-start;gap:16px;padding:14px 18px;background:#141414;border:1px solid #1e1e1e;border-radius:3px; }}
  .sic {{ font-size:14px;flex-shrink:0;margin-top:1px; }}
  .sil {{ font-size:9px;font-weight:600;letter-spacing:.15em;color:{COR};text-transform:uppercase;margin-bottom:3px; }}
  .siv {{ font-size:12px;font-weight:400;color:#ccc;line-height:1.4; }}
  .rp {{ background:#0a0a0a;padding:0 72px;justify-content:space-between; }}
  .rb {{ flex:1;display:flex;flex-direction:column;padding:16px 0 0;gap:10px;overflow:hidden; }}
  .mb {{ display:grid;gap:4px;page-break-inside:avoid; }}
  .mb.cols3 {{ grid-template-columns:1fr 1fr 1fr; }}
  .mb.cols4 {{ grid-template-columns:1fr 1fr 1fr 1fr; }}
  .mb.cols5 {{ grid-template-columns:1fr 1fr 1fr 1fr 1fr; }}
  .mi {{ overflow:hidden;background:#141414; }}
  .mi img {{ width:100%;height:100%;object-fit:cover;display:block; }}
  .vp {{ background:#0f0f0f;padding:0 72px;justify-content:space-between; }}
  .vb {{ flex:1;display:flex;align-items:center;gap:64px;padding:40px 0 24px; }}
  .vl {{ flex:1; }}
  .vt {{ font-size:34px;font-weight:800;line-height:1.1;letter-spacing:-.02em;color:#f0f0f0;margin-bottom:12px; }}
  .vs {{ font-size:12px;font-weight:300;color:#666;line-height:1.7;max-width:360px; }}
  .vo {{ margin-top:24px;font-size:11px;font-weight:300;color:#444;line-height:1.7;max-width:360px;border-top:1px solid #1a1a1a;padding-top:16px; }}
  .vr {{ width:500px;flex-shrink:0;display:flex;flex-direction:column;gap:10px; }}
  .pc {{ background:#141414;border:1px solid #1e1e1e;border-radius:3px;padding:22px 26px;display:flex;justify-content:space-between;align-items:flex-start;gap:24px; }}
  .pc.destaque {{ border-color:{COR};background:#141f00; }}
  .pi {{ flex:1; }}
  .pn {{ font-size:14px;font-weight:700;color:#f0f0f0;margin-bottom:5px; }}
  .pc.destaque .pn {{ color:{COR}; }}
  .pd {{ font-size:11px;font-weight:300;color:#666;line-height:1.6; }}
  .pp {{ text-align:right;flex-shrink:0; }}
  .pv {{ font-size:28px;font-weight:900;color:#f0f0f0;letter-spacing:-.03em;line-height:1; }}
  .pc.destaque .pv {{ color:{COR}; }}
  .pvl {{ font-size:9px;color:#444;letter-spacing:.1em;text-transform:uppercase;margin-top:4px; }}
</style></head><body>
{capa_html("icone-branco.png", logo_tag, projeto, f"Proposta Comercial · {tipo}",
           cliente, "ORÇAMENTO", today(), COR)}
<div class="page ip">
  <div class="ph"><img src="logo-branco.png" alt="Rodverse">
    <div class="phi">{cliente} · {projeto}<br>Proposta Comercial</div></div>
  <div class="ib">
    <div>
      <div class="sl" style="color:{COR}">O Projeto</div>
      <div class="it">{intro_titulo}</div>
      <div class="itxt">{intro_ps}</div>
    </div>
    <div>
      <div class="sl" style="color:{COR}">Especificações</div>
      <div class="si">
        <div class="sitem"><div class="sic">🎬</div><div><div class="sil">Tipo de Produção</div><div class="siv">{tipo}</div></div></div>
        <div class="sitem"><div class="sic">📅</div><div><div class="sil">Prazo de Entrega</div><div class="siv">{prazo}</div></div></div>
        <div class="sitem"><div class="sic">⏱</div><div><div class="sil">Duração Estimada</div><div class="siv">{duracao}</div></div></div>
        <div class="sitem"><div class="sic">📦</div><div><div class="sil">Entrega Inclusa</div><div class="siv">Roteirização, pré-produção, produção, captações e entrega 360°</div></div></div>
      </div>
    </div>
  </div>
  <div class="pf"><div class="pf-copy">Rodverse © 2026</div><div class="pf-num">01</div></div>
</div>
{moodboard_html}
<div class="page vp">
  <div class="ph"><img src="logo-branco.png" alt="Rodverse">
    <div class="phi">{cliente} · {projeto}<br>Proposta de Valor</div></div>
  <div class="vb">
    <div class="vl">
      <div class="sl" style="color:{COR}">Investimento</div>
      <div class="vt">Proposta<br>Comercial</div>
      <div class="vs">Valores referentes à produção completa do projeto, conforme briefing apresentado.</div>
      <div class="vo">Proposta válida por 15 dias.</div>
    </div>
    <div class="vr">{pacotes_html}</div>
  </div>
  <div class="pf"><div class="pf-copy">Rodverse © 2026</div><div class="pf-num">{val_num}</div></div>
</div>
</body></html>'''
