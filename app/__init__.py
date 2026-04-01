from flask import Flask
import os

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

def create_app():
    app = Flask(__name__,
                template_folder=os.path.join(BASE_DIR, 'templates'),
                static_folder=os.path.join(BASE_DIR, 'static'))

    app.config['MAX_CONTENT_LENGTH'] = 100 * 1024 * 1024  # 100MB
    app.config['BRAND_FOLDER'] = os.environ.get('HUB_BRAND_FOLDER') or os.path.join(BASE_DIR, 'brand')
    app.config['UPLOAD_FOLDER'] = os.environ.get('HUB_UPLOAD_FOLDER') or '/tmp/rodversehub-uploads'

    os.makedirs(app.config['UPLOAD_FOLDER'], exist_ok=True)

    from .routes.main import bp as main_bp
    from .routes.roteiro import bp as roteiro_bp
    from .routes.orcamento import bp as orcamento_bp

    app.register_blueprint(main_bp)
    app.register_blueprint(roteiro_bp)
    app.register_blueprint(orcamento_bp)

    return app
