import os
from tkinter.filedialog import askdirectory

# Selecionar o diretório
caminho = askdirectory(title="Selecione uma pasta")

if caminho:
    lista_arquivos = os.listdir(caminho)

    locais = {
        "imagens": [".png", ".jpg"],
        "planilhas": [".xlsx"],
        "pdfs": [".pdf"],
        "csv": [".csv"],
    }

    for arquivo in lista_arquivos:
        if os.path.isfile(os.path.join(caminho, arquivo)):
            nome, extensao = os.path.splitext(arquivo)
            extensao = extensao.lower()  # Normalizar para minúsculas
            for pasta, extensoes in locais.items():
                if extensao in extensoes:
                    destino_pasta = os.path.join(caminho, pasta)
                    if not os.path.exists(destino_pasta):
                        os.mkdir(destino_pasta)
                    try:
                        os.rename(
                            os.path.join(caminho, arquivo),
                            os.path.join(destino_pasta, arquivo)
                        )
                        print(f"Movido: {arquivo} -> {destino_pasta}")
                    except Exception as e:
                        print(f"Erro ao mover {arquivo}: {e}")
else:
    print("Nenhuma pasta selecionada.")
