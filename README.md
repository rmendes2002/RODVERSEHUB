# RodverseHub

Plataforma interna da Rodverse para geração de documentos em PDF (roteiros, orçamentos e mais).

## Estrutura

```
rodversehub/
├── run.py                  # Entrypoint principal
├── requirements.txt
├── brand/                  # Assets de marca (logo, ícones)
├── static/                 # Arquivos estáticos servidos pelo Flask
├── templates/              # HTML das páginas da interface
└── app/
    ├── __init__.py         # Factory da aplicação Flask
    ├── routes/             # Endpoints por ferramenta
    │   ├── main.py         # Hub (página inicial)
    │   ├── roteiro.py      # Gerador de roteiro
    │   └── orcamento.py    # Gerador de orçamento
    ├── services/
    │   └── file_handler.py # Upload, cópia de assets, limpeza de jobs
    └── builders/           # Geração do HTML → PDF
        ├── base.py         # CSS compartilhado + helpers
        ├── roteiro.py      # Builder do documento de roteiro
        └── orcamento.py    # Builder do documento de orçamento
```

## Instalação

```bash
pip install -r requirements.txt
python run.py
```

Acessa em: `http://localhost:8901`

## Adicionar uma nova ferramenta

1. Criar `app/routes/nova_ferramenta.py` com o Blueprint
2. Criar `app/builders/nova_ferramenta.py` com o builder HTML
3. Registrar o Blueprint em `app/__init__.py`
4. Criar `templates/nova_ferramenta.html` com o formulário

## Produção

Use gunicorn:
```bash
gunicorn -w 4 -b 0.0.0.0:8901 "app:create_app()"
```

## Variáveis de ambiente (opcional)

| Variável | Default | Descrição |
|---|---|---|
| `HUB_PORT` | `8901` | Porta do servidor |
| `HUB_BRAND_FOLDER` | `/root/rodversehub/brand` | Pasta dos assets de marca |
| `HUB_UPLOAD_FOLDER` | `/tmp/rodversehub-uploads` | Pasta temporária de uploads |
