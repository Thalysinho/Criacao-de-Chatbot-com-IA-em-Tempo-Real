# titulo
# input
# a cada mensagem que o user enviar:
    # mostrar a mensagem que o user enviou
    # pegar a pergunta e enviar para a API do chatGPT
    # mostrar a resposta do chatGPT

# Streamlit e OpenAi

import streamlit as st
from openai import OpenAI
from dotenv import load_dotenv
import os

load_dotenv()

api_key = os.getenv("OPENAI_API_KEY")
modelo_ia = OpenAI(api_key=api_key)

st.write("# Chatbot com IA")

if not "lista_mensagens" in st.session_state:
    st.session_state["lista_mensagens"] = []

text_user = st.chat_input("Digite sua mensagem aqui...")

for message in st.session_state["lista_mensagens"]:
    role = message["role"]
    content = message["content"]
    st.chat_message(role).write(content)


if text_user:
    st.chat_message("user").write(text_user)
    messagem_user = {"role": "user", "content": text_user}
    st.session_state["lista_mensagens"].append(messagem_user)

    # Resposta IA
    resposta_chatgpt = modelo_ia.chat.completions.create(messages=st.session_state["lista_mensagens"], model="gpt-4o-mini")
    
    text_resposta_chatgpt = resposta_chatgpt.choices[0].message.content

    st.chat_message("assistant").write(text_resposta_chatgpt)
    message_chatgpt = {"role": "assistant", "content": text_resposta_chatgpt}
    st.session_state["lista_mensagens"].append(message_chatgpt)

   