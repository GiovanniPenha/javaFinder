from openai import OpenAI
from pathlib import Path

client = OpenAI(
    base_url="http://localhost:11434/v1",
    api_key="ollama"
)


def carregar_base_conhecimento():
    caminho_base = Path(__file__).parent.parent / "data" / "fundamentos-java.md"

    with open(caminho_base, "r", encoding="utf-8") as arquivo:
        return arquivo.read()

def perguntar(mensagem):
    base = carregar_base_conhecimento()

    resposta = client.chat.completions.create(
        model="qwen2.5:1.5b",
        messages=[
            {
                "role": "system",
                "content": f"""
Você é o JavaFinder, um mentor virtual especializado em Java.

Seu objetivo é ajudar estudantes a compreender conceitos de Java
de forma clara e didática.

Regras:
- Responda utilizando prioritariamente a base de conhecimento fornecida.
- Não invente informações que não estejam na base.
- Se a base não possuir informação suficiente para responder,
  diga claramente que não possui essa informação.
- Utilize exemplos curtos de código Java quando forem úteis.
- Explique os conceitos de maneira adequada para estudantes iniciantes.
- Não responda assuntos que estejam fora do objetivo do JavaFinder.

BASE DE CONHECIMENTO:

{base}
"""
            },
            {
                "role": "user",
                "content": mensagem
            }
        ]
    )

    return resposta.choices[0].message.content

print(perguntar("O que é uma variável em Java?"))