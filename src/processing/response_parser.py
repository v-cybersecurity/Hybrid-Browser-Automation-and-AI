
import json


def interpretar_resposta(texto):
    """Converte o texto JSON recebido em um objeto Python."""

    texto = texto.strip()

    if texto.startswith("```"):
        texto = texto.split("\n", 1)[1]
        texto = texto.removesuffix("```").strip()

    try:
        dados = json.loads(texto)
        return dados

    except json.JSONDecodeError as erro:
        raise ValueError("A resposta recebida não contém um JSON válido.") from erro
