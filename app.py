from flask import Flask, request, render_template, send_file, jsonify
from weasyprint import HTML
import os, uuid, shutil
from datetime import date

app = Flask(__name__)
app.config['MAX_CONTENT_LENGTH'] = 100 * 1024 * 1024

UPLOAD_FOLDER = '/tmp/rodversehub-uploads'
BRAND_FOLDER = '/root/.openclaw/workspace/brand'
os.makedirs(UPLOAD_FOLDER, exist_ok=True)

# ─── ROTAS PRINCIPAIS ─────────────────────────────────────────

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/roteiro')
def roteiro():
    return render_template('roteiro.html')

@app.route('/orcamento')
def orcamento():
    return render_template('orcamento.html')

# ─── GERAÇÃO: ROTEIRO ─────────────────────────────────────────

@app.route('/gerar/roteiro', methods=['POST'])
def gerar_roteiro():
    job_id = str(uuid.uuid4())[:8]
    job_dir = os.path.join(UPLOAD_FOLDER, job_id)
    os.makedirs(job_dir, exist_ok=True)
    try:
        for asset in ['logo-branco.png', 'icone-branco.png']:
            shutil.copy(os.path.join(BRAND_FOLDER, asset), os.path.join(job_dir, asset))

        cliente     = request.form.get('cliente', '')
        projeto     = request.form.get('projeto', '')
        tipo        = request.form.get('tipo', '')
        checkpoint  = request.form.get('checkpoint', '1')
        cor         = request.form.get('cor', '#ccf656')
        def_titulo  = request.form.get('defesa_titulo', '')
        def_texto   = request.form.get('defesa_texto', '')
        num_planos  = int(request.form.get('num_planos', 0))

        logo_tag = ''
        if 'logo_cliente' in request.files and request.files['logo_cliente'].filename:
            lf = request.files['logo_cliente']
            lf.save(os.path.join(job_dir, 'logo-cliente.png'))
            logo_tag = '<img src="logo-cliente.png" alt="cliente">'
        else:
            logo_tag = f'<div class="capa-logo-cliente-text">{cliente.upper()}</div>'

        cenas = []
        for i in range(1, num_planos + 1):
            desc  = request.form.get(f'cena_{i}_desc', '')
            local = request.form.get(f'cena_{i}_local', '')
            img_path = None
            if f'cena_{i}_img' in request.files and request.files[f'cena_{i}_img'].filename:
                img_file = request.files[f'cena_{i}_img']
                ext = os.path.splitext(img_file.filename)[1] or '.png'
                img_path = os.path.join(job_dir, f'cena{i}{ext}')
                img_file.save(img_path)
            cenas.append({'num': i, 'local': local, 'desc': desc, 'img': img_path, 'ext': os.path.splitext(img_path)[1] if img_path else '.png'})

        html = build_roteiro_html(cliente, projeto, tipo, checkpoint, cor, def_titulo, def_texto, cenas, logo_tag)
        html_path = os.path.join(job_dir, 'roteiro.html')
        with open(html_path, 'w') as f: f.write(html)

        pdf_path = os.path.join(job_dir, 'roteiro.pdf')
        HTML(filename=html_path, base_url=job_dir + '/').write_pdf(pdf_path)

        fname = f"Roteiro_{cliente.replace(' ','_')}_{projeto.replace(' ','_')}.pdf"
        return send_file(pdf_path, as_attachment=True, download_name=fname, mimetype='application/pdf')
    except Exception as e:
        return jsonify({'erro': str(e)}), 500

# ─── GERAÇÃO: ORÇAMENTO ───────────────────────────────────────

@app.route('/gerar/orcamento', methods=['POST'])
def gerar_orcamento():
    job_id = str(uuid.uuid4())[:8]
    job_dir = os.path.join(UPLOAD_FOLDER, job_id)
    os.makedirs(job_dir, exist_ok=True)
    try:
        for asset in ['logo-branco.png', 'icone-branco.png']:
            shutil.copy(os.path.join(BRAND_FOLDER, asset), os.path.join(job_dir, asset))

        cliente       = request.form.get('cliente', '')
        projeto       = request.form.get('projeto', '')
        tipo          = request.form.get('tipo', '')
        prazo         = request.form.get('prazo', 'A definir')
        duracao       = request.form.get('duracao', 'A definir')
        intro_titulo  = request.form.get('intro_titulo', '')
        intro_texto   = request.form.get('intro_texto', '')
        num_pacotes   = int(request.form.get('num_pacotes', 1))
        num_refs      = int(request.form.get('num_refs', 0))

        logo_tag = ''
        if 'logo_cliente' in request.files and request.files['logo_cliente'].filename:
            lf = request.files['logo_cliente']
            lf.save(os.path.join(job_dir, 'logo-cliente.png'))
            logo_tag = '<img src="logo-cliente.png" alt="cliente">'
        else:
            logo_tag = f'<div class="capa-logo-cliente-text">{cliente.upper()}</div>'

        pacotes = []
        for i in range(1, num_pacotes + 1):
            pacotes.append({
                'nome':      request.form.get(f'pacote_{i}_nome', ''),
                'desc':      request.form.get(f'pacote_{i}_desc', ''),
                'valor':     request.form.get(f'pacote_{i}_valor', ''),
                'destaque':  request.form.get(f'pacote_{i}_destaque', '') == 'on',
            })

        refs = []
        for i in range(1, num_refs + 1):
            if f'ref_{i}' in request.files and request.files[f'ref_{i}'].filename:
                rf = request.files[f'ref_{i}']
                ext = os.path.splitext(rf.filename)[1] or '.jpg'
                rpath = os.path.join(job_dir, f'ref{i}{ext}')
                rf.save(rpath)
                refs.append(f'ref{i}{ext}')

        html = build_orcamento_html(cliente, projeto, tipo, prazo, duracao, intro_titulo, intro_texto, pacotes, refs, logo_tag)
        html_path = os.path.join(job_dir, 'orcamento.html')
        with open(html_path, 'w') as f: f.write(html)

        pdf_path = os.path.join(job_dir, 'orcamento.pdf')
        HTML(filename=html_path, base_url=job_dir + '/').write_pdf(pdf_path)

        fname = f"Orcamento_{cliente.replace(' ','_')}_{projeto.replace(' ','_')}.pdf"
        return send_file(pdf_path, as_attachment=True, download_name=fname, mimetype='application/pdf')
    except Exception as e:
        return jsonify({'erro': str(e)}), 500

# ─── BUILDERS HTML ────────────────────────────────────────────

CSS_BASE = """
  * {{ margin: 0; padding: 0; box-sizing: border-box; }}
  @page {{ size: 1280px 720px; margin: 0; }}
  body {{ font-family: 'Inter', -apple-system, sans-serif; background: #0a0a0a; color: #f0f0f0; width: 1280px; }}
  .page {{ width: 1280px; height: 720px; overflow: hidden; page-break-after: always; display: flex; flex-direction: column; position: relative; }}
  .ph {{ display:flex;align-items:center;justify-content:space-between;padding:36px 72px 0;flex-shrink:0; }}
  .ph img {{ height:20px;opacity:.5; }}
  .phi {{ font-size:10px;color:#444;letter-spacing:.12em;text-transform:uppercase;text-align:right;line-height:1.8; }}
  .pf {{ display:flex;justify-content:space-between;align-items:center;border-top:1px solid #1a1a1a;padding:16px 72px;margin-top:auto;flex-shrink:0; }}
  .pf-copy {{ font-size:10px;color:#333;letter-spacing:.08em; }}
  .pf-num  {{ font-size:10px;color:#444;letter-spacing:.1em; }}
  .sl {{ font-size:10px;font-weight:700;letter-spacing:.22em;color:{cor};text-transform:uppercase;margin-bottom:10px; }}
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
  .cdh {{ width:48px;height:2px;background:{cor};margin-bottom:20px; }}
  .cpn {{ font-size:18px;font-weight:700;color:#ccc;letter-spacing:.12em;text-transform:uppercase;margin-bottom:8px;text-align:center; }}
  .ctp {{ font-size:13px;font-weight:300;color:#555;letter-spacing:.18em;text-transform:uppercase;text-align:center; }}
  .cbb {{ display:flex;justify-content:space-between;align-items:center;padding:20px 72px;border-top:1px solid #141414;flex-shrink:0; }}
  .ccl {{ font-size:10px;color:#333;letter-spacing:.12em;text-transform:uppercase; }}
"""

def build_roteiro_html(cliente, projeto, tipo, checkpoint, cor, def_titulo, def_texto, cenas, logo_tag):
    badges = ''.join([f'<div class="pb">Plano {c["num"]:02d}</div>' for c in cenas])
    paragrafos = ''.join([f'<p>{p.strip().replace(chr(10)," ")}</p>' for p in def_texto.strip().split('\n\n') if p.strip()])

    cenas_html = ''
    for i, c in enumerate(cenas):
        pn = i + 3
        if c['img']:
            fname = f'cena{c["num"]}{c["ext"]}'
            img_tag = f'<img src="{fname}" alt="Plano {c["num"]:02d}"><div class="cio"></div>'
        else:
            img_tag = f'<span class="iph">Imagem · Plano {c["num"]:02d}</span>'
        local_html = f'<div class="cl">{c["local"]}</div>' if c['local'] else ''
        cenas_html += f'''<div class="page cp">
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

    return f'''<!DOCTYPE html><html lang="pt-BR"><head><meta charset="UTF-8">
<style>
{CSS_BASE.format(cor=cor)}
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
<div class="page capa">
  <div class="ctb"><div class="ctl"><img src="logo-branco.png" alt="Rodverse"></div><div class="ctag">ROTEIRO · CHECK POINT {checkpoint}<br>{date.today().strftime('%d / %m / %Y')}</div></div>
  <div class="cc">
    <div class="logos">
      <div class="lr"><img src="icone-branco.png" alt="Rodverse"></div>
      <div class="ld"></div>
      <div class="lc">{logo_tag}</div>
    </div>
    <div class="cdh"></div>
    <div class="cpn">{projeto}</div>
    <div class="ctp">Roteiro · {tipo}</div>
  </div>
  <div class="cbb"><div class="ccl">{cliente} · 2026</div><div class="ccl">Rodverse © 2026</div></div>
</div>
<div class="page dp">
  <div class="ph"><img src="logo-branco.png" alt="Rodverse"><div class="phi">{cliente} · {projeto}<br>Check Point {checkpoint}</div></div>
  <div class="db">
    <div><div class="sl">Defesa de Conceito</div><div class="dt">{def_titulo}</div><div class="dtxt">{paragrafos}</div></div>
    <div><div class="pbl">Estrutura de Planos</div><div class="pbg">{badges}</div></div>
  </div>
  <div class="pf"><div class="pf-copy">Rodverse © 2026</div><div class="pf-num">01</div></div>
</div>
{cenas_html}
</body></html>'''


def build_orcamento_html(cliente, projeto, tipo, prazo, duracao, intro_titulo, intro_texto, pacotes, refs, logo_tag):
    cor = '#ccf656'

    intro_ps = ''.join([f'<p>{p.strip().replace(chr(10)," ")}</p>' for p in intro_texto.strip().split('\n\n') if p.strip()])

    pacotes_html = ''
    for p in pacotes:
        dest_class = ' destaque' if p['destaque'] else ''
        pacotes_html += f'''<div class="pc{dest_class}">
  <div class="pi"><div class="pn">{p["nome"]}</div><div class="pd">{p["desc"]}</div></div>
  <div class="pp"><div class="pv">R$ {p["valor"]}</div><div class="pvl">Valor total</div></div>
</div>'''

    # moodboard
    moodboard_html = ''
    if refs:
        cols = min(5, max(3, len(refs)))
        rows = -(-len(refs) // cols)
        items = ''.join([f'<div class="mi"><img src="{r}" alt="ref"></div>' for r in refs])
        moodboard_html = f'''<div class="page rp">
  <div class="ph"><img src="logo-branco.png" alt="Rodverse"><div class="phi">{cliente} · {projeto}<br>Referências Visuais</div></div>
  <div class="rb">
    <div class="sl">Referências Visuais</div>
    <div class="mb cols{cols}" style="grid-template-rows:repeat({rows},220px)">{items}</div>
  </div>
  <div class="pf"><div class="pf-copy">Rodverse © 2026</div><div class="pf-num">02</div></div>
</div>'''

    val_num = '03' if refs else '02'

    return f'''<!DOCTYPE html><html lang="pt-BR"><head><meta charset="UTF-8">
<style>
{CSS_BASE.format(cor=cor)}
  .ip {{ background:#0f0f0f;padding:0 72px;justify-content:space-between; }}
  .ib {{ display:grid;grid-template-columns:1fr 1fr;gap:64px;flex:1;align-items:center;padding:40px 0 24px; }}
  .it {{ font-size:32px;font-weight:800;line-height:1.1;letter-spacing:-.02em;color:#f0f0f0;margin-bottom:20px; }}
  .itxt {{ font-size:13px;font-weight:300;line-height:1.9;color:#888; }}
  .itxt p {{ margin-bottom:12px; }}
  .si {{ display:flex;flex-direction:column;gap:10px; }}
  .sitem {{ display:flex;align-items:flex-start;gap:16px;padding:14px 18px;background:#141414;border:1px solid #1e1e1e;border-radius:3px; }}
  .sic {{ font-size:14px;flex-shrink:0;margin-top:1px; }}
  .sil {{ font-size:9px;font-weight:600;letter-spacing:.15em;color:{cor};text-transform:uppercase;margin-bottom:3px; }}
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
  .pc.destaque {{ border-color:{cor};background:#141f00; }}
  .pi {{ flex:1; }}
  .pn {{ font-size:14px;font-weight:700;color:#f0f0f0;margin-bottom:5px; }}
  .pc.destaque .pn {{ color:{cor}; }}
  .pd {{ font-size:11px;font-weight:300;color:#666;line-height:1.6; }}
  .pp {{ text-align:right;flex-shrink:0; }}
  .pv {{ font-size:28px;font-weight:900;color:#f0f0f0;letter-spacing:-.03em;line-height:1; }}
  .pc.destaque .pv {{ color:{cor}; }}
  .pvl {{ font-size:9px;color:#444;letter-spacing:.1em;text-transform:uppercase;margin-top:4px; }}
</style></head><body>
<div class="page capa">
  <div class="ctb"><div class="ctl"><img src="logo-branco.png" alt="Rodverse"></div><div class="ctag">ORÇAMENTO<br>{date.today().strftime('%d / %m / %Y')}</div></div>
  <div class="cc">
    <div class="logos">
      <div class="lr"><img src="icone-branco.png" alt="Rodverse"></div>
      <div class="ld"></div>
      <div class="lc">{logo_tag}</div>
    </div>
    <div class="cdh"></div>
    <div class="cpn">{projeto}</div>
    <div class="ctp">Proposta Comercial · {tipo}</div>
  </div>
  <div class="cbb"><div class="ccl">{cliente} · 2026</div><div class="ccl">Rodverse © 2026</div></div>
</div>
<div class="page ip">
  <div class="ph"><img src="logo-branco.png" alt="Rodverse"><div class="phi">{cliente} · {projeto}<br>Proposta Comercial</div></div>
  <div class="ib">
    <div><div class="sl">O Projeto</div><div class="it">{intro_titulo}</div><div class="itxt">{intro_ps}</div></div>
    <div><div class="sl">Especificações</div><div class="si">
      <div class="sitem"><div class="sic">🎬</div><div><div class="sil">Tipo de Produção</div><div class="siv">{tipo}</div></div></div>
      <div class="sitem"><div class="sic">📅</div><div><div class="sil">Prazo de Entrega</div><div class="siv">{prazo}</div></div></div>
      <div class="sitem"><div class="sic">⏱</div><div><div class="sil">Duração Estimada</div><div class="siv">{duracao}</div></div></div>
      <div class="sitem"><div class="sic">📦</div><div><div class="sil">Entrega Inclusa</div><div class="siv">Roteirização, pré-produção, produção, captações e entrega 360°</div></div></div>
    </div></div>
  </div>
  <div class="pf"><div class="pf-copy">Rodverse © 2026</div><div class="pf-num">01</div></div>
</div>
{moodboard_html}
<div class="page vp">
  <div class="ph"><img src="logo-branco.png" alt="Rodverse"><div class="phi">{cliente} · {projeto}<br>Proposta de Valor</div></div>
  <div class="vb">
    <div class="vl">
      <div class="sl">Investimento</div>
      <div class="vt">Proposta<br>Comercial</div>
      <div class="vs">Valores referentes à produção completa do projeto, conforme briefing apresentado.</div>
      <div class="vo">Proposta válida por 15 dias.</div>
    </div>
    <div class="vr">{pacotes_html}</div>
  </div>
  <div class="pf"><div class="pf-copy">Rodverse © 2026</div><div class="pf-num">{val_num}</div></div>
</div>
</body></html>'''


if __name__ == '__main__':
    app.run(host='0.0.0.0', port=8901, debug=False)
