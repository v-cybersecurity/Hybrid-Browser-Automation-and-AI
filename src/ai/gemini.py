
import os
from dotenv import load_dotenv
from google import genai

load_dotenv()


def gerar_resposta(prompt, imagem):
    api_key = os.getenv("GEMINI_API_KEY")

    if not api_key:
        raise ValueError("Chave da API Gemini não encontrada.")

    client = genai.Client(api_key=api_key)

    resposta = client.models.generate_content(
        model="gemini-3.6-flash",
        contents=[prompt, imagem]
    )

    return resposta.text
