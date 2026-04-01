from flask import Blueprint, render_template, request, send_file, jsonify, current_app
from ..services.file_handler import prepare_job, save_upload, copy_brand_assets
from ..builders.orcamento import build_orcamento_html
from weasyprint import HTML
import os

bp = Blueprint('orcamento', __name__)

@bp.route('/orcamento')
def orcamento():
    return render_template('orcamento.html')

@bp.route('/gerar/orcamento', methods=['POST'])
def gerar():
    job_dir = prepare_job(current_app.config['UPLOAD_FOLDER'])
    try:
        copy_brand_assets(current_app.config['BRAND_FOLDER'], job_dir)

        cliente      = request.form.get('cliente', '')
        projeto      = request.form.get('projeto', '')
        tipo         = request.form.get('tipo', '')
        prazo        = request.form.get('prazo', 'A definir')
        duracao      = request.form.get('duracao', 'A definir')
        intro_titulo = request.form.get('intro_titulo', '')
        intro_texto  = request.form.get('intro_texto', '')
        num_pacotes  = int(request.form.get('num_pacotes', 1))
        num_refs     = int(request.form.get('num_refs', 0))

        logo_tag = f'<div class="lct">{cliente.upper()}</div>'
        if 'logo_cliente' in request.files and request.files['logo_cliente'].filename:
            save_upload(request.files['logo_cliente'], job_dir, 'logo-cliente.png')
            logo_tag = '<img src="logo-cliente.png" alt="cliente">'

        pacotes = []
        for i in range(1, num_pacotes + 1):
            pacotes.append({
                'nome':     request.form.get(f'pacote_{i}_nome', ''),
                'desc':     request.form.get(f'pacote_{i}_desc', ''),
                'valor':    request.form.get(f'pacote_{i}_valor', ''),
                'destaque': request.form.get(f'pacote_{i}_destaque', '') == 'on',
            })

        refs = []
        for i in range(1, num_refs + 1):
            if f'ref_{i}' in request.files and request.files[f'ref_{i}'].filename:
                f = request.files[f'ref_{i}']
                ext = os.path.splitext(f.filename)[1] or '.jpg'
                rpath = save_upload(f, job_dir, f'ref{i}{ext}')
                refs.append(f'ref{i}{ext}')

        html = build_orcamento_html(cliente, projeto, tipo, prazo, duracao, intro_titulo, intro_texto, pacotes, refs, logo_tag)
        html_path = os.path.join(job_dir, 'orcamento.html')
        with open(html_path, 'w') as f:
            f.write(html)

        pdf_path = os.path.join(job_dir, 'orcamento.pdf')
        HTML(filename=html_path, base_url=job_dir + '/').write_pdf(pdf_path)

        fname = f"Orcamento_{cliente.replace(' ','_')}_{projeto.replace(' ','_')}.pdf"
        return send_file(pdf_path, as_attachment=True, download_name=fname, mimetype='application/pdf')

    except Exception as e:
        return jsonify({'erro': str(e)}), 500
