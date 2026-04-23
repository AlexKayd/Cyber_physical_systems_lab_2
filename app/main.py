from __future__ import annotations
from typing import Any
import requests
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field


OLLAMA_URL = "http://127.0.0.1:11434/api/generate"
DEFAULT_MODEL = "qwen2.5:0.5b"


class GenerateRequest(BaseModel):
    """Тело запроса"""

    prompt: str = Field(..., min_length=1, description="Текст, который нужно отправить модели")
    model: str | None = Field(default=None, description="Название модели в Ollama")


class GenerateResponse(BaseModel):
    """Тело ответа"""

    response: str = Field(..., description="Ответ модели")
    model: str = Field(..., description="Название модели, которая использовалась")


def call_ollama(model: str, prompt: str) -> dict[str, Any]:
    """Вызвать Ollama по HTTP и вернуть ответ"""
    
    payload = {"model": model, "prompt": prompt, "stream": False}
    try:
        r = requests.post(OLLAMA_URL, json=payload, timeout=120)
    except requests.RequestException as e:
        raise HTTPException(status_code=502, detail=f"Ollama недоступна: {e}") from e

    if r.status_code != 200:
        raise HTTPException(status_code=502, detail=f"Ошибка Ollama: {r.text}")

    try:
        return r.json()
    except ValueError as e:
        raise HTTPException(status_code=502, detail="Ollama вернула ответ не в формате JSON") from e


app = FastAPI(title="Лабораторная 2")


@app.post("/generate", response_model=GenerateResponse)
def generate(data: GenerateRequest) -> GenerateResponse:
    """Пересылает запрос в Ollama и возвращает ответ"""

    model = data.model or DEFAULT_MODEL
    raw = call_ollama(model=model, prompt=data.prompt)
    text = str(raw.get("response", "")).strip()
    return GenerateResponse(response=text, model=model)