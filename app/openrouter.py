import httpx
from .config import EMBEDDING_DIM, EMBEDDING_MODEL, LLM_MODEL, OPENROUTER_API_KEY, OPENROUTER_URL

HEADERS = {"Authorization": f"Bearer {OPENROUTER_API_KEY}"}

def embeddings(textos: list[str]) -> list[list[float]]:
    """Convierte cada texto en un vector de 1024 números."""
    r = httpx.post(
        f"{OPENROUTER_URL}/embeddings",
        headers=HEADERS,
        json={"model": EMBEDDING_MODEL, "input": textos},
        timeout=30,
    )
    r.raise_for_status()
    datos = sorted(r.json()["data"], key=lambda d: d["index"])
    vectores = [d["embedding"] for d in datos]
    for v in vectores:
        if len(v) != EMBEDDING_DIM:
            raise ValueError(f"El modelo devolvió {len(v)} dimensiones, se esperaban {EMBEDDING_DIM}")
    return vectores

def completar(mensajes: list[dict]) -> str:
    """Envía los mensajes al LLM y devuelve el texto de la respuesta."""
    r = httpx.post(
        f"{OPENROUTER_URL}/chat/completions",
        headers=HEADERS,
        json={"model": LLM_MODEL, "messages": mensajes, "max_tokens": 600, "temperature": 0.2},
        timeout=60,
    )
    r.raise_for_status()
    return r.json()["choices"][0]["message"]["content"].strip()
