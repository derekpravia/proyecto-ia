from google import genai
import os
from dotenv import load_dotenv

load_dotenv()

client = genai.Client(
    api_key=os.getenv("GOOGLE_API_KEY")
)
def generate_answer(question, context):

    prompt = f"""
Responde la pregunta usando exclusivamente el texto del contexto.

Pregunta:
{question}

Contexto:
{context[:10000]}

Si el contexto está vacío, indícalo.
"""

    print("LONGITUD CONTEXTO:", len(context))

    response = client.models.generate_content(
        model="gemini-3.5-flash-lite",
        contents=prompt
    )

    print(response.text)

    return response.text
