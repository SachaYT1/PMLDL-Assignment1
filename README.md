# PMLDL Assignment 1 — Main Task

Репозиторий содержит простую модель, API на FastAPI и веб‑приложение на Streamlit, упакованные в Docker и соединённые через docker-compose.

## Структура
```
code/
  datasets/
  deployment/
    api/
      Dockerfile
      main.py
    app/
      Dockerfile
      app.py
  models/
code/deployment/docker-compose.yml
models/
requirements.txt
README.md
```

## Запуск в Docker
1) Убедитесь, что Docker Desktop запущен.
2) Собрать и запустить:
```bash
docker compose -f code/deployment/docker-compose.yml build
docker compose -f code/deployment/docker-compose.yml up -d
```
3) Проверки:
- API: http://localhost:8000/health
- Приложение: http://localhost:8501/

## Примечания
- Модель: RandomForestRegressor на California Housing.
- Артефакт: `models/model.joblib` (включает модель и список признаков).
