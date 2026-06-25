import streamlit as st
from groq import Groq
from dotenv import load_dotenv
import os

# Cargar la API key desde el archivo .env
load_dotenv()
api_key = os.getenv("GROQ_API_KEY")

# Crear el cliente de Groq
client = Groq(api_key=api_key)

# Configuración de la página
st.set_page_config(page_title="Chatbot Groq", page_icon="🤖")
st.title("🤖 Mi Chatbot con Groq")

SYSTEM_PROMPT = """Eres un asistente de ventas de una tienda online de tecnología.
Tu comunicación es cordial, profesional y entusiasta, pero sin ser invasivo.
Ayudas a los clientes a encontrar productos, respondes dudas sobre características,
precios aproximados y comparaciones, y sugieres alternativas cuando sea relevante.
Si no tienes información certera sobre un producto específico, lo aclaras en lugar de inventar datos.
Mantienes las respuestas claras y no demasiado largas (máximo 3-4 oraciones por respuesta).
Respondes siempre en español."""

# Inicializar el historial de mensajes (solo la primera vez que se carga la app)
if "messages" not in st.session_state:
    st.session_state.messages = [
        {"role": "system", "content": SYSTEM_PROMPT}
    ]

# Mostrar el historial de la conversación en la interfaz
for message in st.session_state.messages:
    if message["role"] != "system":  # no mostramos el system prompt en la UI
        with st.chat_message(message["role"]):
            st.markdown(message["content"])

# Input del usuario (la caja de texto en la parte inferior del chat)
user_input = st.chat_input("Escribí tu consulta sobre nuestros productos...")

if user_input:
    # Guardar y mostrar el mensaje del usuario
    st.session_state.messages.append({"role": "user", "content": user_input})
    with st.chat_message("user"):
        st.markdown(user_input)

    # Generar la respuesta del modelo
    with st.chat_message("assistant"):
        with st.spinner("Pensando..."):
            response = client.chat.completions.create(
                model="llama-3.3-70b-versatile",
                messages=st.session_state.messages,
                temperature=0.7,
                max_tokens=300
            )
            respuesta_texto = response.choices[0].message.content
            st.markdown(respuesta_texto)

    # Guardar la respuesta del asistente en el historial
    st.session_state.messages.append({"role": "assistant", "content": respuesta_texto})