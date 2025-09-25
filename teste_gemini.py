import google.generativeai as genai
import os
from dotenv import load_dotenv

load_dotenv()  # carrega .env
api_key = os.getenv("GEMINI_API_KEY")

genai.configure(api_key=api_key)
model = genai.GenerativeModel("gemini-1.5-flash")

response = model.generate_content("Escreva uma ficha técnica para Canon EOS R5")
print(response.text)
