from flask import Blueprint, render_template, request, send_file, jsonify, current_app
from ..services.file_handler import prepare_job, cleanup_job, save_upload, copy_brand_assets
from ..builders.roteiro import build_roteiro_html
from weasyprint import HTML
import os

bp = Blueprint('roteiro', __name__)

@bp.route('/roteiro')
def roteiro():
    return render_template('roteiro.html')

@bp.route('/gerar/roteiro', methods=['POST'])
def gerar():
    job_dir = prepare_job(current_app.config['UPLOAD_FOLDER'])
    try:
        copy_brand_assets(current_app.config['BRAND_FOLDER'], job_dir)

        cliente    = request.form.get('cliente', '')
        projeto    = request.form.get('projeto', '')
        tipo       = request.form.get('tipo', '')
        checkpoint = request.form.get('checkpoint', '1')
        cor        = request.form.get('cor', '#ccf656')
        def_titulo = request.form.get('defesa_titulo', '')
        def_texto  = request.form.get('defesa_texto', '')
        num_planos = int(request.form.get('num_planos', 0))

        # Logo do cliente
        logo_tag = f'<div class="lct">{cliente.upper()}</div>'
        if 'logo_cliente' in request.files and request.files['logo_cliente'].filename:
            save_upload(request.files['logo_cliente'], job_dir, 'logo-cliente.png')
            logo_tag = '<img src="logo-cliente.png" alt="cliente">'

        # Cenas
        cenas = []
        for i in range(1, num_planos + 1):
            img_path = None
            if f'cena_{i}_img' in request.files and request.files[f'cena_{i}_img'].filename:
                f = request.files[f'cena_{i}_img']
                ext = os.path.splitext(f.filename)[1] or '.png'
                img_path = save_upload(f, job_dir, f'cena{i}{ext}')
            cenas.append({
                'num':   i,
                'local': request.form.get(f'cena_{i}_local', ''),
                'desc':  request.form.get(f'cena_{i}_desc', ''),
                'img':   img_path,
                'ext':   os.path.splitext(img_path)[1] if img_path else '.png',
            })

        html = build_roteiro_html(cliente, projeto, tipo, checkpoint, cor, def_titulo, def_texto, cenas, logo_tag)
        html_path = os.path.join(job_dir, 'roteiro.html')
        with open(html_path, 'w') as f:
            f.write(html)

        pdf_path = os.path.join(job_dir, 'roteiro.pdf')
        HTML(filename=html_path, base_url=job_dir + '/').write_pdf(pdf_path)

        fname = f"Roteiro_{cliente.replace(' ','_')}_{projeto.replace(' ','_')}.pdf"
        return send_file(pdf_path, as_attachment=True, download_name=fname, mimetype='application/pdf')

    except Exception as e:
        return jsonify({'erro': str(e)}), 500
