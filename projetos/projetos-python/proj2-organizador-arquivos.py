import os
import tkinter as tk
from tkinter import filedialog

root = tk.Tk()
root.withdraw()

caminho = filedialog.askdirectory(title="Escolha a pasta:")

lista_arquivos = os.listdir(caminho)

locais = {
    "imagens": [".png",".jpeg",".jpg",".gif",".JPEG",".JPG","heic",".HEIC"],
    "videos": [".mp4"],
    "compactados": [".zip",".rar",],
    "planilhas": [".xlsx",".xls",".csv"],
    "docs": [".doc", ".DOC", ".docx", ".DOCX", ".txt"],
    "pdf": [".pdf"],
    "executaveis": [".exe",".msi"]
}

for arquivo in lista_arquivos:
    nome, extensao = os.path.splitext(f"{caminho}/{arquivo}")
    for pasta in locais:
        if extensao in locais [pasta]:
            if not os.path.exists(f"{caminho}/{pasta}"):
                os.mkdir(f"{caminho}/{pasta}")
            os.rename(f"{caminho}/{arquivo}",f"{caminho}/{pasta}/{arquivo}")
        