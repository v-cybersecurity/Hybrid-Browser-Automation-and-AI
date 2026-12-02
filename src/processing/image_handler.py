from PIL import Image


def carregar_imagem(caminho):
    """Abre uma imagem a partir do caminho informado."""
    imagem = Image.open(caminho)

    return imagem
