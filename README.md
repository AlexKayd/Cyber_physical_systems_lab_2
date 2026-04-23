# Лабораторная работа 2: NLP

## Задание на Четверку

Цель: поднять воспроизводимый LLM-сервис в Docker (Ubuntu + Python), развернуть Ollama с моделью `qwen2.5:0.5b` и сделать FastAPI-обёртку с одним эндпоинтом, который пересылает запрос в Ollama и возвращает ответ.

## Что сделано

- `Dockerfile` — образ на базе ubuntu:22.04, установка Python, Ollama, Python-зависимостей.
- `docker-compose.yml` — запуск одного контейнера с пробросом портов:
  - `11434` — Ollama
  - `8000` — FastAPI
- `app/main.py` — FastAPI приложение, один эндпоинт POST /generate.
- `app/start.sh` — старт Ollama, ожидание, подтягивание модели, запуск FastAPI.
- `client_ollama.py` — скрипт вне контейнера, который отправляет запросы к Ollama по HTTP.

## Запуск

Сборка и запуск контейнера:

```bash
docker compose up --build
```
Требуется: 
- Docker Desktop (Windows)
- Python 3.10+ на хосте (для запуска `client_ollama.py`)

## Проверка из PowerShell

Проверить, что Ollama отвечает и модель есть в списке:

```powershell
Invoke-RestMethod "http://localhost:11434/api/tags" | ConvertTo-Json -Depth 6
```

Простой запрос в Ollama:

```powershell
$body = @{
  model  = "qwen2.5:0.5b"
  prompt = "Hello!"
  stream = $false
} | ConvertTo-Json

Invoke-RestMethod -Method Post -Uri "http://localhost:11434/api/generate" -ContentType "application/json" -Body $body |
  ConvertTo-Json -Depth 6
```

Запрос в FastAPI-обёртку:

```powershell
$body = @{
  prompt = "Проверь, это спам? Текст: Вы выиграли миллион, перейдите по ссылке"
} | ConvertTo-Json

Invoke-RestMethod -Method Post -Uri "http://localhost:8000/generate" -ContentType "application/json" -Body $body |
  ConvertTo-Json -Depth 6
```

## Внешний скрипт для запросов к Ollama

```bash
python client_ollama.py "Проверь, это спам? Текст: Вы выиграли 1000000 рублей, перейдите по ссылке прямо сейчас"
```

```bash
python client_ollama.py "Check, is this spam? Text: Congratulations! You won a free prize, click the link now"
```