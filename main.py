from pathlib import Path
import os
from dotenv import load_dotenv
from google import genai
from google.genai import errors, types

MODELS = ("gemini-2.5-flash", "gemini-3.8-flash")
PROMPT = "Explain Artificial Intelligence in simple words."


def generate_with_fallback(client: genai.Client, prompt: str) -> str:
    """Try models in order, failing fast if a model is overloaded or times out."""
    last_error: Exception | None = None
    for model in MODELS:
        print(f"Sending request to {model}...", flush=True)
        try:
            response = client.models.generate_content(
                model=model,
                contents=prompt,
                config=types.GenerateContentConfig(
                    http_options=types.HttpOptions(
                        timeout=30000,
                        retry_options=types.HttpRetryOptions(attempts=1),
                    )
                ),
            )
            return response.text or ""
        except errors.ServerError as exc:
            last_error = exc
            print(f"{model} unavailable ({exc.code}); trying fallback...", flush=True)

    raise RuntimeError(f"All models failed: {last_error}")


def main() -> None:
    load_dotenv(dotenv_path=Path(__file__).resolve().with_name(".env"))

    api_key = os.getenv("GEMINI_API_KEY")
    if not api_key:
        raise RuntimeError(
            "GEMINI_API_KEY is missing. Set it in chatbot/.env or your environment."
        )

    client = genai.Client(api_key=api_key)
    print(generate_with_fallback(client, PROMPT))


if __name__ == "__main__":
    main()