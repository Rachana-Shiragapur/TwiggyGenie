
import os
from pathlib import Path
from dotenv import load_dotenv
from google import genai

PROJECT_DIR = Path(__file__).resolve().parent.parent
load_dotenv(PROJECT_DIR / ".env")

api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    raise ValueError("Gemini API key not found. Check your .env file.")

client = genai.Client(api_key=api_key)


def ask_genie(message):
    response = client.models.generate_content(
        model="gemini-3.5-flash-lite",
        contents=(
            "You are Twiggy Genie, a friendly Indian food ordering assistant. "
            "Help customers discover restaurants and food. "
            "Keep responses simple and helpful.\n\n"
            f"Customer: {message}"
        )
    )

    return response.text


if __name__ == "__main__":
    print("Welcome to Twiggy Genie AI!")

    while True:
        message = input("\nYou: ")

        if message.lower() in ["exit", "quit", "bye"]:
            print("Twiggy Genie: Goodbye! Happy eating!")
            break

        try:
            answer = ask_genie(message)
            print("\nTwiggy Genie:", answer)

        except Exception as error:
            print("\nError:", error)
