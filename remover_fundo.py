
import os
from tkinter import Tk, Button, Label, filedialog
from rembg import remove
from PIL import Image

def selecionar_pasta_entrada():
    global pasta_entrada
    pasta_entrada = filedialog.askdirectory()
    label_entrada.config(text=f"Pasta de entrada: {pasta_entrada}")

def selecionar_pasta_saida():
    global pasta_saida
    pasta_saida = filedialog.askdirectory()
    label_saida.config(text=f"Pasta de saída: {pasta_saida}")

def processar_imagens():
    os.makedirs(pasta_saida, exist_ok=True)
    for arquivo in os.listdir(pasta_entrada):
        if arquivo.lower().endswith((".png", ".jpg", ".jpeg")):
            caminho_entrada = os.path.join(pasta_entrada, arquivo)
            caminho_saida = os.path.join(pasta_saida, os.path.splitext(arquivo)[0] + ".png")
            with Image.open(caminho_entrada) as img:
                resultado = remove(img)
                resultado.save(caminho_saida)
            print(f"✅ Processado: {arquivo}")
    label_status.config(text="✅ Processamento concluído!")

# Configuração da interface
root = Tk()
root.title("Remover Fundo de Imagens")

Button(root, text="Selecionar pasta de entrada", command=selecionar_pasta_entrada).pack(pady=5)
label_entrada = Label(root, text="Pasta de entrada: Nenhuma")
label_entrada.pack()

Button(root, text="Selecionar pasta de saída", command=selecionar_pasta_saida).pack(pady=5)
label_saida = Label(root, text="Pasta de saída: Nenhuma")
label_saida.pack()

Button(root, text="Processar imagens", command=processar_imagens).pack(pady=10)
label_status = Label(root, text="")
label_status.pack()

root.mainloop()
