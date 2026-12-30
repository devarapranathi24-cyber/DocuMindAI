
import os
from dotenv import load_dotenv
from google import genai

load_dotenv()


def answer_question(context, question):
    """
    Generate an answer using Gemini and document context.
    """

    api_key = os.getenv("GEMINI_API_KEY")

    if not api_key:
        raise ValueError(
            "Gemini API key is missing. Please configure your .env file."
        )

    client = genai.Client(api_key=api_key)

    prompt = f"""
    You are DocuMind AI.

    Answer the question using ONLY the document context below.

    If the answer is not available in the context,
    say that it is not available in the uploaded document.

    Document Context:
    {context}

    Question:
    {question}

    Give a clear and accurate answer.
    """

    response = client.models.generate_content(
        model="gemini-3.5-flash-lite",
        contents=prompt
    )

    return response.text
