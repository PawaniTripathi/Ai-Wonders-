from pathlib import Path
import os
from dotenv import load_dotenv
from google import genai
from google.genai import errors, types

MODELS = ("gemini-2.5-flash", "gemini-3.8-flash")

# Load environment variables from the .env file next to this script
load_dotenv(dotenv_path=Path(__file__).resolve().with_name(".env"))

# Get API key
api_key = os.getenv("GEMINI_API_KEY")
if not api_key:
    raise ValueError("GEMINI_API_KEY not found in chatbot/.env or environment")

# Initialize Gemini client
client = genai.Client(api_key=api_key)


def generate_reply(contents: list[dict]) -> str | None:
    """Send conversation history to Gemini with fast fallback on 503 overload."""
    last_error: Exception | None = None
    for model in MODELS:
        try:
            response = client.models.generate_content(
                model=model,
                contents=contents,
                config=types.GenerateContentConfig(
                    http_options=types.HttpOptions(
                        timeout=30000,
                        retry_options=types.HttpRetryOptions(attempts=1),
                    )
                ),
            )
            return response.text
        except errors.ServerError as exc:
            last_error = exc
            print(f"{model} unavailable ({exc.code}); trying fallback...", flush=True)

    raise RuntimeError(f"All models failed: {last_error}")


def main() -> None:
    # Store conversation history as alternating user/model turns
    conversation_history: list[dict] = []

    print("\n========== AI WONDERS CHATBOT ==========")
    print("Connected to Gemini")
    print("Type 'exit' to quit")
    print("========================================\n")

    while True:
        try:
            user_input = input("You: ").strip()
        except (EOFError, KeyboardInterrupt):
            print("\nChatbot: Goodbye!")
            break

        if user_input.lower() == "exit":
            print("Chatbot: Goodbye!")
            break

        if not user_input:
            continue

        user_message = {"role": "user", "parts": [{"text": user_input}]}

        try:
            print("Gemini: thinking...", flush=True)
            assistant_response = generate_reply([*conversation_history, user_message])

            if not assistant_response:
                print("\nGemini: (No text response returned.)\n")
                continue

            print("\nGemini:", assistant_response, "\n")

            # Only persist both turns after a valid response so history stays balanced
            conversation_history.append(user_message)
            conversation_history.append({
                "role": "model",
                "parts": [{"text": assistant_response}],
            })

        except Exception as e:
            print("Error:", e)


if __name__ == "__main__":
    main()
