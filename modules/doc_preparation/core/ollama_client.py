"""
Hardened Ollama Client
Production-safe integration with health checks, streaming,
timeouts, retries, and model validation.
"""

import requests
import json
import time
from typing import Generator
from core.logger import log_error, log_info
from config import OLLAMA_URL, OLLAMA_MODEL


DEFAULT_TIMEOUT = 60
RETRY_COUNT = 2


# --------------------------------------------------
# Check Ollama Availability
# --------------------------------------------------
def ollama_available(timeout: int = 3) -> bool:
    try:
        response = requests.get(
            f"{OLLAMA_URL}/api/tags",
            timeout=timeout
        )
        return response.status_code == 200
    except Exception:
        return False


# --------------------------------------------------
# Check Model Exists
# --------------------------------------------------
def model_available(model: str = OLLAMA_MODEL) -> bool:
    try:
        response = requests.get(f"{OLLAMA_URL}/api/tags", timeout=5)
        response.raise_for_status()
        models = response.json().get("models", [])
        return any(model in m.get("name", "") for m in models)
    except Exception as e:
        log_error(f"Model check failed: {e}")
        return False


# --------------------------------------------------
# Standard (Non-Streaming) Request
# --------------------------------------------------
def ask_ollama(
    prompt: str,
    model: str = OLLAMA_MODEL,
    timeout: int = DEFAULT_TIMEOUT
) -> str:

    if not ollama_available():
        raise RuntimeError("Ollama is not running.")

    if not model_available(model):
        raise RuntimeError(f"Ollama model '{model}' not found.")

    payload = {
        "model": model,
        "prompt": prompt,
        "stream": False
    }

    for attempt in range(RETRY_COUNT + 1):
        try:
            response = requests.post(
                f"{OLLAMA_URL}/api/generate",
                json=payload,
                timeout=timeout
            )
            response.raise_for_status()

            data = response.json()
            return data.get("response", "").strip()

        except requests.Timeout:
            log_error("Ollama request timed out.")
        except requests.RequestException as e:
            log_error(f"Ollama request failed: {e}")
        except json.JSONDecodeError:
            log_error("Ollama returned invalid JSON.")

        time.sleep(1)

    raise RuntimeError("Ollama request failed after retries.")


# --------------------------------------------------
# Streaming Mode
# --------------------------------------------------
def stream_ollama(
    prompt: str,
    model: str = OLLAMA_MODEL,
    timeout: int = DEFAULT_TIMEOUT
) -> Generator[str, None, None]:

    if not ollama_available():
        raise RuntimeError("Ollama is not running.")

    payload = {
        "model": model,
        "prompt": prompt,
        "stream": True
    }

    try:
        response = requests.post(
            f"{OLLAMA_URL}/api/generate",
            json=payload,
            stream=True,
            timeout=timeout
        )

        response.raise_for_status()

        for line in response.iter_lines():
            if line:
                try:
                    data = json.loads(line.decode("utf-8"))
                    chunk = data.get("response", "")
                    if chunk:
                        yield chunk
                except json.JSONDecodeError:
                    continue

    except Exception as e:
        log_error(f"Streaming failed: {e}")
        raise RuntimeError("Ollama streaming failed.")
