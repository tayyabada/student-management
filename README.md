# Student Management System
Flask + SQLite app with three modules (students, courses, enrollments). Docker, Jenkins, GitHub Actions, Azure App Service.

## Run locally
    pip install -r requirements.txt
    python -m pytest -q
    flask --app app run

## Docker
    docker build -t student-app .
    docker run -d --name sms -p 8000:8000 -e SECRET_KEY=change-me student-app
    docker logs sms
    docker stop sms && docker rm sms

Demo app without login: use made-up data only.
