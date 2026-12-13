import PyPDF2  # Biblioteca para manipulação de PDFs.
import os

merger = PyPDF2.PdfMerger()  # Objeto responsável pela mesclagem dos PDFs.

lista_arquivos = os.listdir("arquivos")  
lista_arquivos.sort()  
print(lista_arquivos)  

# Itera pelos arquivos e adiciona apenas PDFs ao objeto de mesclagem.
for arquivo in lista_arquivos:
    if ".pdf" in arquivo:
        merger.append(f"arquivos/{arquivo}")

merger.write("PDF FINAL.pdf") 