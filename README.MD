🖼️ Remover Fundo de Imagens com Python + IA

Este projeto permite remover automaticamente o fundo de imagens e, opcionalmente, gerar descrições técnicas para produtos usando IA.

Ele possui:

Um script em Python que processa imagens em lote (modo pasta).

Uma interface web interativa feita com Streamlit (upload múltiplo de imagens, barra de progresso, download em ZIP).

Suporte para integração com modelos de IA (ex.: Google Gemini, OpenAI, CLIP) para gerar fichas técnicas de produtos.

🚀 Funcionalidades

📂 Processamento em lote de imagens em uma pasta.

🌐 Interface web simples para upload múltiplo.

✂️ Remoção automática de fundo usando rembg
.

📦 Download das imagens processadas em um arquivo ZIP.

🤖 Integração opcional com IA para gerar descrições técnicas de produtos.

📋 Pré-requisitos

Python 3.8+ instalado

Dependências principais

Instale as bibliotecas necessárias:

pip install rembg pillow
pip install streamlit
pip install google-generativeai

Dependências adicionais (opcionais)

Se você quiser usar modelos de IA alternativos para classificação ou descrições:

pip install git+https://github.com/openai/CLIP.git
pip install torch torchvision
pip install beautifulsoup4 requests
pip install python-dotenv

▶️ Como rodar
1. Modo pasta (processa todas as imagens de uma vez)

Edite o script processar.py e configure as pastas de entrada/saída.
Execute:

python processar.py

2. Modo web (com Streamlit)

Rode a interface no navegador:

streamlit run app.py


Depois, acesse: http://localhost:8501

⚙️ Integração com IA (opcional)

Você pode integrar uma IA para gerar descrições de produtos a partir da marca + modelo digitados no app.

Exemplo com Google Gemini API

Crie uma conta no Google Cloud
.

Ative a Generative Language API (Gemini).

Gere uma API Key e salve em um arquivo .env:

GEMINI_API_KEY=SUACHAVEAQUI


No código (app.py):

import google.generativeai as genai
import os
from dotenv import load_dotenv

load_dotenv()
genai.configure(api_key=os.getenv("GEMINI_API_KEY"))

model = genai.GenerativeModel("gemini-1.5-flash")
resp = model.generate_content("Escreva a ficha técnica da Canon EOS R5")
print(resp.text)

📦 Saída

Imagens sem fundo em formato .png.

Arquivo ZIP contendo todas as imagens processadas.

Opcional: arquivo ficha_tecnica.txt com a descrição gerada pela IA.

🛠️ Tecnologias usadas

Python

rembg

Streamlit

Pillow (PIL)

Google Gemini API
 (opcional)

OpenAI CLIP
 (opcional)

📌 Observações

Se você não usar IA, o app funciona apenas para remoção de fundo.

Se quiser descrições técnicas reais, use o Google Gemini ou outro modelo suportado.

O custo de IA depende da API utilizada (Gemini tem free tier, OpenAI cobra por uso).