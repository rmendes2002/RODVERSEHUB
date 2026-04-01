import os, uuid, shutil
from werkzeug.datastructures import FileStorage

def prepare_job(upload_folder: str) -> str:
    """Cria um diretório temporário único para o job."""
    job_id = str(uuid.uuid4())[:8]
    job_dir = os.path.join(upload_folder, job_id)
    os.makedirs(job_dir, exist_ok=True)
    return job_dir

def copy_brand_assets(brand_folder: str, job_dir: str) -> None:
    """Copia logo e ícone Rodverse para o diretório do job."""
    for asset in ['logo-branco.png', 'icone-branco.png']:
        src = os.path.join(brand_folder, asset)
        dst = os.path.join(job_dir, asset)
        if os.path.exists(src):
            shutil.copy(src, dst)

def save_upload(file: FileStorage, job_dir: str, filename: str) -> str:
    """Salva um arquivo uploaded e retorna o caminho completo."""
    path = os.path.join(job_dir, filename)
    file.save(path)
    return path

def cleanup_job(job_dir: str) -> None:
    """Remove o diretório temporário do job."""
    if os.path.exists(job_dir):
        shutil.rmtree(job_dir)
