# Pokeneas (Flask + S3 + Docker Swarm ready)

## Rutas
- `/` o `/pokenea`: HTML con imagen, frase y `container_id`.
- `/api/pokenea`: JSON con `id, nombre, altura, habilidad, container_id`.

## Variables de entorno
- `S3_BUCKET` (opcional en local): nombre del bucket S3 **público** con imágenes.
- `S3_REGION` (por defecto `us-east-1`).

> Sin `S3_BUCKET`, se usan imágenes *placeholder* para que siempre funcione.

# Local (sin Docker)
```powershell
python -m venv .venv
# Windows: .venv\Scripts\Activate.ps1
# macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt

# Development quick run (built-in Flask server; not for production):
python - << 'PY'
from app import create_app
app = create_app()
app.run(host="0.0.0.0", port=8000, debug=True)
PY

# On Windows: gunicorn is not supported (depends on fcntl). Use waitress instead:
python run_waitress.py

# On Linux (or inside Docker/WSL) you can use gunicorn (production):
gunicorn -w 2 -b 0.0.0.0:8000 app.wsgi:app
```

## Docker
```bash
docker build -t tuuser/pokeneas:latest .
docker run -p 8000:8000 -e S3_BUCKET=tu-bucket -e S3_REGION=us-east-1 tuuser/pokeneas:latest
```
