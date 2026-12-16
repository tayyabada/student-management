FROM python:3.12-slim
WORKDIR /app
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY app.py .
COPY templates templates
ARG APP_VERSION=dev
ENV APP_VERSION=$APP_VERSION DB_PATH=/app/data/students.db
EXPOSE 8000
CMD ["gunicorn","-w","1","-b","0.0.0.0:8000","app:create_app()"]
