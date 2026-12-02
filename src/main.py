from ai.gemini import gerar_resposta
from processing.image_handler import carregar_imagem
from processing.response_parser import interpretar_resposta


def main():
    caminho_imagem = input("Informe o caminho da imagem: ")

    prompt = """
    Analise a questão apresentada na imagem.
    Retorne a resposta exclusivamente em formato JSON,
    contendo as chaves "tipo" e "respostas".
    """

    imagem = carregar_imagem(caminho_imagem)


    resposta_texto = gerar_resposta(prompt, imagem)
    



    dados = interpretar_resposta(resposta_texto)

    print("\nResposta interpretada:")
    print(dados)


if __name__ == "__main__":
    main()
