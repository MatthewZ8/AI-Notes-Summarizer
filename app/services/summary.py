from app.DB.queries import save_summary
from openai import OpenAI
from dotenv import load_dotenv

load_dotenv()

client = OpenAI()

def generate_summary(text: str):
    response = client.responses.create(
        model="gpt-4o-mini",
        instructions="Summarize the text into concise study notes.",
        input=text
    )

    summary = response.output_text
    saved_summary = save_summary(original_text=text, summary=summary)

    return saved_summary