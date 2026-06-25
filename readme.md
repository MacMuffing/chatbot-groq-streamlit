# Chatbot de Ventas con Groq

Chatbot simple desarrollado en Python que utiliza un modelo LLM gratuito 
para responder consultas de clientes en el rol de un asistente de ventas.

## Proveedor y modelo utilizado
- **Proveedor:** Groq (https://console.groq.com)
- **Modelo:** llama-3.3-70b-versatile (Meta Llama 3.3, 70B parámetros)

## Tecnologías
- Python 3.14
- Streamlit (interfaz web)
- Librería oficial `groq` (cliente de la API)
- python-dotenv (manejo de variables de entorno)

## Rol del asistente (system prompt)
El chatbot está configurado como un asistente de ventas de una tienda 
online de tecnología, con comunicación cordial y profesional, 
respuestas en español y de extensión moderada.

## Cómo ejecutar el proyecto

1. Clonar el repositorio
2. Crear un entorno virtual e instalarlo:

python -m venv venv
venv\Scripts\activate
pip install streamlit groq python-dotenv

3. Crear un archivo `.env` en la raíz del proyecto con el siguiente contenido:
GROQ_API_KEY=tu_api_key_aqui
(Se puede generar una key gratuita en https://console.groq.com)
4. Ejecutar la aplicación:
streamlit run app.py

<img width="1781" height="995" alt="Captura de pantalla 2026-06-25 165821" src="https://github.com/user-attachments/assets/2a85a3b2-8a28-48c1-99b7-b5dd6455c689" />

