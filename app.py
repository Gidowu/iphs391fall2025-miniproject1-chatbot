import os, json, time
from pathlib import Path
from dotenv import load_dotenv
from openai import OpenAI

# load your API key from .env
load_dotenv(dotenv_path=".env")
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

# load the persona text
PERSONA = Path("persona.md").read_text(encoding="utf-8")
LOG_DIR = Path("logs"); LOG_DIR.mkdir(exist_ok=True)

def ask(user_text: str, prev_id: str | None):
    """
    Send a user message to the model with the Coach Atlas persona.
    We use the Responses API with instructions=input persona,
    input=user turn, and previous_response_id to keep context.
    """
    resp = client.responses.create(
        model="gpt-4o-mini",
        instructions=PERSONA,
        input=user_text,
        previous_response_id=prev_id
    )
    return resp.output_text, resp.id

def main():
    print("Coach Atlas — the Touchline Cartographer ⚽️\nType 'exit' to quit.")
    prev_id = None
    transcript_path = LOG_DIR / f"session_{int(time.time())}.jsonl"

    while True:
        user = input("\nYou: ")
        if user.strip().lower() == "exit":
            print("\n[Session ended — transcript saved]")
            break

        answer, prev_id = ask(user, prev_id)
        print(f"\nAtlas: {answer}")

        # log the conversation for your 10x dialog requirement
        with open(transcript_path, "a", encoding="utf-8") as f:
            f.write(json.dumps({"t": time.time(), "user": user, "atlas": answer}) + "\n")

if __name__ == "__main__":
    main()
