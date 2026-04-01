from flask import Flask

def create_app():
    app = Flask(__name__,
                template_folder='../templates',
                static_folder='../static')

    app.config['MAX_CONTENT_LENGTH'] = 100 * 1024 * 1024  # 100MB
    app.config['BRAND_FOLDER'] = '/root/rodversehub/brand'
    app.config['UPLOAD_FOLDER'] = '/tmp/rodversehub-uploads'

    import os
    os.makedirs(app.config['UPLOAD_FOLDER'], exist_ok=True)

    from .routes.main import bp as main_bp
    from .routes.roteiro import bp as roteiro_bp
    from .routes.orcamento import bp as orcamento_bp

    app.register_blueprint(main_bp)
    app.register_blueprint(roteiro_bp)
    app.register_blueprint(orcamento_bp)

    return app
