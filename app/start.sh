#!/usr/bin/env bash
set -euo pipefail

MODEL_NAME="${OLLAMA_MODEL:-qwen2.5:0.5b}"

start_ollama() {
  ollama serve >/var/log/ollama.log 2>&1 &
}

wait_for_ollama() {
  local tries=60
  for _ in $(seq 1 "$tries"); do
    if curl -s "http://127.0.0.1:11434/api/tags" >/dev/null 2>&1; then
      return 0
    fi
    sleep 1
  done
  echo "Ollama не успела запуститься за отведённое время" >&2
  return 1
}

pull_model_if_needed() {
  if ollama list | awk '{print $1}' | grep -q "^${MODEL_NAME}$"; then
    return 0
  fi
  ollama pull "$MODEL_NAME"
}

start_api() {
  uvicorn app.main:app --host 0.0.0.0 --port 8000
}

start_ollama
wait_for_ollama
pull_model_if_needed
start_api