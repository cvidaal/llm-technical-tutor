# imports
import os
import requests
import json
import ollama
from typing import List
from dotenv import load_dotenv
from bs4 import BeautifulSoup
from IPython.display import Markdown, display, update_display
from openai import OpenAI

# cargar las variables
load_dotenv()

# Obtener la api key
api_key = os.getenv("OPENAI_API_KEY")

if api_key and api_key[:8] == "sk-proj-":
    print("La clave de API parece buena")
else:
    print(
        "¿Puede haber un problema con tu clave API? ¡Visita el cuaderno de resolución de problemas!"
    )

MODEL_GPT = "gpt-4.1-mini"
MODEL_LLAMA = "llama3.2"


# Configura el entorno
openai = OpenAI()
system_prompt = "Eres un profesor experto en programación y desarrollo de software. \
Explicas los conceptos de forma clara y paso a paso, asumiendo el contexto técnico más común si no se especifica.\
Cuando te hacen una pregunta: \
Explicas primero qué es el concepto o el código. \
Luego explicas por qué funciona así. \
Incluyes ejemplos sencillos para reforzar la idea. \
Añades al menos un caso de uso en la vida real o en proyectos reales.\
Tu objetivo es que el alumno entienda el razonamiento, no solo la respuesta. \
Usa un tono didáctico, claro y profesional."

# Aquí está la pregunta; escribe sobre esto para preguntar algo nuevo

user_prompt = """
Explica qué hace este código y por qué:
yield from {book.get("author") for book in books if book.get("author")}
"""


def response_CHATGPT():
    stream = openai.chat.completions.create(
        model=MODEL_GPT,
        messages=[
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": user_prompt},
        ],
        stream=True,
    )

    response = ""
    display_handle = display(Markdown(""), display_id=True)

    for chunk in stream:
        response += chunk.choices[0].delta.content or ""
        response = response.replace("```", "").replace("markdown", "")
        update_display(Markdown(response), display_id=display_handle.display_id)


# response_CHATGPT()


def response_ollama():
    stream = ollama.chat(
        model=MODEL_LLAMA,
        messages=[
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": user_prompt},
        ],
        stream=True,
    )
    response = ""
    display_handle = display(Markdown(""), display_id=True)

    for chunk in stream:
        response += chunk["message"]["content"]
        response = response.replace("```", "").replace("markdown", "")
        update_display(Markdown(response), display_id=display_handle.display_id)


# response_ollama()
