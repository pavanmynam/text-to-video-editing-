"""One place for Gemini calls. If a model is retired, closed to this key or busy, the next one is tried."""

MODELS = ("gemini-3.8-flash", "gemini-3.5-flash-lite", "gemini-2.5-flash")


def generate(api_key, prompt):
    from google import genai

    client = genai.Client(api_key=api_key)
    last = None
    for model in MODELS:
        try:
            text = client.models.generate_content(model=model, contents=prompt).text
            if text and text.strip():
                return text
            last = RuntimeError(f"{model} returned no text")
        except Exception as exc:
            last = exc
            if getattr(exc, "code", None) in (401, 403) or "API key not valid" in str(exc):
                break
    raise last
