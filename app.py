import streamlit as st
from rembg import remove
from PIL import Image
import io
import zipfile

st.title("Remover Fundo de Imagens (Múltiplas)")

# Upload de múltiplos arquivos
uploaded_files = st.file_uploader(
    "Escolha imagens", 
    type=["png", "jpg", "jpeg"], 
    accept_multiple_files=True
)

if uploaded_files:
    st.write(f"{len(uploaded_files)} imagem(ns) selecionada(s).")

    # Criar ZIP em memória
    zip_buffer = io.BytesIO()
    with zipfile.ZipFile(zip_buffer, "w") as zip_file:
        progress_bar = st.progress(0)  # Barra de progresso
        for i, uploaded_file in enumerate(uploaded_files):
            image = Image.open(uploaded_file)
            resultado = remove(image)

            # Salvar no ZIP
            buf = io.BytesIO()
            resultado.save(buf, format="PNG")
            buf.seek(0)
            zip_file.writestr(f"{uploaded_file.name.split('.')[0]}_sem_fundo.png", buf.read())

            # Atualizar progresso
            progress_bar.progress((i + 1) / len(uploaded_files))

    # Botão de download do ZIP
    zip_buffer.seek(0)
    st.download_button(
        label="Baixar todas as imagens em ZIP",
        data=zip_buffer,
        file_name="imagens_sem_fundo.zip",
        mime="application/zip"
    )
    st.success("Processamento concluído!")
