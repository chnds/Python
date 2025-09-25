import streamlit as st
from rembg import remove
from PIL import Image
import io
import zipfile
import os
from dotenv import load_dotenv
import google.generativeai as genai

# -------------------------
# Configuração do Gemini
# -------------------------
load_dotenv()
api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    st.error("⚠️ Chave da API Gemini não encontrada. Adicione no arquivo .env (GEMINI_API_KEY=...)")
else:
    genai.configure(api_key=api_key)

# -------------------------
# Função: Buscar ficha técnica com Gemini
# -------------------------
def buscar_ficha_tecnica_gemini(produto: str) -> str:
    try:
        model = genai.GenerativeModel("gemini-1.5-flash")
        prompt = f"""
        Você é um especialista em tecnologia. Gere uma ficha técnica detalhada e organizada para o produto: {produto}.
        Inclua:
        - Nome do produto
        - Descrição resumida
        - Especificações técnicas
        - Recursos principais
        - Condição e garantia
        """
        response = model.generate_content(prompt)
        return response.text.strip()
    except Exception as e:
        return f"Erro ao consultar Gemini: {str(e)}"

# -------------------------
# Interface Streamlit
# -------------------------
st.title("🖼️ Remover Fundo + 📑 Ficha Técnica com IA")

marca = st.text_input("Marca do produto:")
modelo = st.text_input("Modelo do produto:")

uploaded_files = st.file_uploader(
    "Escolha imagens do produto",
    type=["png", "jpg", "jpeg"],
    accept_multiple_files=True
)

if uploaded_files and marca and modelo:
    produto = f"{marca} {modelo}"
    st.info(f"🔎 Consultando IA Gemini para: {produto} ...")

    ficha_tecnica = buscar_ficha_tecnica_gemini(produto)

    # Criar ZIP em memória
    zip_buffer = io.BytesIO()
    descricoes = [f"Ficha técnica de {produto}:\n\n{ficha_tecnica}\n"]

    with zipfile.ZipFile(zip_buffer, "w") as zip_file:
        progress_bar = st.progress(0)

        for i, uploaded_file in enumerate(uploaded_files):
            image = Image.open(uploaded_file)
            sem_fundo = remove(image)

            nome_produto = uploaded_file.name.split('.')[0]

            # Salvar imagem no ZIP
            buf = io.BytesIO()
            sem_fundo.save(buf, format="PNG")
            buf.seek(0)
            zip_file.writestr(f"{nome_produto}_sem_fundo.png", buf.read())

            progress_bar.progress((i + 1) / len(uploaded_files))

        # Salvar ficha técnica
        zip_file.writestr("ficha_tecnica.txt", "\n".join(descricoes))

    # Mostrar ficha técnica na tela
    st.markdown("### 📑 Ficha Técnica")
    st.write(ficha_tecnica)

    # Botão de download do ZIP
    zip_buffer.seek(0)
    st.download_button(
        label="📦 Baixar imagens + ficha técnica em ZIP",
        data=zip_buffer,
        file_name=f"{produto.replace(' ', '_')}.zip",
        mime="application/zip"
    )

    st.success("✅ Processamento concluído!")
else:
    st.warning("Preencha marca, modelo e selecione imagens para continuar.")
