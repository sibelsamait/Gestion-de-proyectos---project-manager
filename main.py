"""Entrypoint WSGI para Vercel (detección automática de Flask).

Vercel busca un `app` de Flask en main.py y le envía cada request con su
ruta original, por eso vercel.json ya no necesita rewrites.
"""

from app import create_app

app = create_app()
