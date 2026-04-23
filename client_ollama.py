from __future__ import annotations
import argparse
from typing import Any
import requests


def call_ollama(host: str, model: str, prompt: str) -> dict[str, Any]:
    """Отправить HTTP-запрос в Ollama и вернуть JSON-ответ"""

    url = host.rstrip("/") + "/api/generate"
    payload = {"model": model, "prompt": prompt, "stream": False}
    r = requests.post(url, json=payload, timeout=120)
    r.raise_for_status()
    return r.json()


def main() -> int:

    parser = argparse.ArgumentParser()
    parser.add_argument("prompt")
    parser.add_argument("--host", default="http://localhost:11434")
    parser.add_argument("--model", default="qwen2.5:0.5b")
    args = parser.parse_args()

    data = call_ollama(host=args.host, model=args.model, prompt=args.prompt)
    print(data.get("response", ""))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())