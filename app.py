import streamlit as st
from rembg import remove
from PIL import Image
import io
import os
from dotenv import load_dotenv
import google.generativeai as genai
from openpyxl import Workbook
from openpyxl.drawing.image import Image as XLImage
import pandas as pd
import time
import json

# -------------------------
# Configuração do Gemini
# -------------------------
load_dotenv()
api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    st.warning("⚠️ Chave da API Gemini não encontrada. Adicione no arquivo .env (GEMINI_API_KEY=...)")
else:
    genai.configure(api_key=api_key)

# -------------------------
# Função: Buscar ficha técnica via Gemini
# -------------------------
def buscar_ficha_tecnica_gemini(produto: str) -> dict:
    try:
        model = genai.GenerativeModel("gemini-1.5-flash")
        prompt = f"""
        Você é um especialista em vendas online. Gere uma ficha técnica concisa do produto {produto}.
        Formate a saída em JSON com os campos:
        {{
            "Titulo": "nome resumido do produto",
            "Descricao": "descrição completa",
            "Especificacoes": "especificações técnicas resumidas"
        }}
        """
        response = model.generate_content(prompt)
        try:
            data = json.loads(response.text)
            return data
        except:
            return {"Titulo": produto, "Descricao": response.text, "Especificacoes": ""}
    except Exception as e:
        return {"Titulo": produto, "Descricao": f"Erro: {str(e)}", "Especificacoes": ""}

# -------------------------
# Função: Retorno ficha técnica (Teste ou Real)
# -------------------------
def buscar_ficha_tecnica(produto: str, modo: str) -> dict:
    if modo == "💻 Teste (exemplo)":
        return {
            "Titulo": f"{produto} - Modelo Teste",
            "Descricao": "Descrição de teste do produto. Excelente para demonstração.",
            "Especificacoes": "Especificações técnicas de teste: resolução 1080p, peso 500g."
        }
    else:
        return buscar_ficha_tecnica_gemini(produto)

# -------------------------
# Interface Streamlit
# -------------------------
st.title("🖼️ Remover Fundo + 📑 Ficha Técnica + 📊 Excel para Anúncios")

# Seleção do modo de operação
modo = st.radio(
    "Modo de geração da ficha técnica:",
    ("💻 Teste (exemplo)", "🚀 Real (Gemini API)")
)

# Criar workbook em sessão
if "wb" not in st.session_state:
    wb = Workbook()
    ws = wb.active
    ws.title = "Produtos"
    ws.append(["Titulo", "Descricao", "Especificacoes", "Imagens"])
    st.session_state.wb = wb

marca = st.text_input("Marca do produto:")
modelo = st.text_input("Modelo do produto:")

uploaded_files = st.file_uploader(
    "Escolha imagens do produto (opcional)",
    type=["png", "jpg", "jpeg"],
    accept_multiple_files=True
)

# -------------------------
# Botão: Adicionar produto
# -------------------------
if st.button("➕ Adicionar ao Excel"):
    if marca and modelo:
        produto = f"{marca} {modelo}"
        with st.spinner(f"🔎 Gerando ficha técnica para: {produto} ..."):
            ficha = buscar_ficha_tecnica(produto, modo)

        ws = st.session_state.wb.active
        row = [ficha.get("Titulo", produto),
               ficha.get("Descricao", ""),
               ficha.get("Especificacoes", ""),
               ""]
        ws.append(row)
        row_index = ws.max_row
        col_index = 4  # coluna D para imagens

        # Processar imagens se houver
        if uploaded_files:
            progress_bar = st.progress(0)
            for i, uploaded_file in enumerate(uploaded_files):
                image = Image.open(uploaded_file)
                sem_fundo = remove(image)

                img_buffer = io.BytesIO()
                sem_fundo.save(img_buffer, format="PNG")
                img_buffer.seek(0)

                img_xl = XLImage(img_buffer)
                img_xl.width, img_xl.height = 80, 80
                cell = f"D{row_index}"
                ws.add_image(img_xl, cell)

                progress_bar.progress((i + 1) / len(uploaded_files))
                time.sleep(0.1)

        st.success(f"✅ Produto '{produto}' adicionado ao Excel!")

    else:
        st.warning("Preencha marca e modelo antes de adicionar.")

# -------------------------
# Pré-visualização do Excel
# -------------------------
if "wb" in st.session_state:
    ws = st.session_state.wb.active
    data = []
    for row in ws.iter_rows(values_only=True):
        data.append(row)
    if len(data) > 1:
        df_preview = pd.DataFrame(data[1:], columns=data[0])
        st.markdown("### 👀 Pré-visualização do Excel")
        st.dataframe(df_preview)

# -------------------------
# Botão único de download final
# -------------------------
if st.button("📥 Baixar Excel Final"):
    excel_buffer = io.BytesIO()
    st.session_state.wb.save(excel_buffer)
    excel_buffer.seek(0)
    st.download_button(
        label="📊 Download Excel",
        data=excel_buffer,
        file_name="produtos.xlsx",
        mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet"
    )
    st.success("✅ Excel gerado com sucesso!")
