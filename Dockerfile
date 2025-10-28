FROM python:3.12-slim
ENV PYTHONDONTWRITEBYTECODE=1 PYTHONUNBUFFERED=1
WORKDIR /app
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY app ./app
ENV FLASK_APP=app/wsgi.py S3_BUCKET= S3_REGION=us-east-1
EXPOSE 8000
CMD ["gunicorn","-w","2","-b","0.0.0.0:8000","app.wsgi:app"]
