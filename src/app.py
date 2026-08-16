import streamlit as st

from agente import perguntar


st.set_page_config(
    page_title="JavaFinder",
    page_icon="☕"
)

st.title("☕ JavaFinder")
st.write("Seu mentor virtual para aprender os fundamentos de Java.")


if "mensagens" not in st.session_state:
    st.session_state.mensagens = []


for mensagem in st.session_state.mensagens:
    with st.chat_message(mensagem["role"]):
        st.markdown(mensagem["content"])


pergunta = st.chat_input("Digite sua dúvida sobre Java...")

if pergunta:
    st.session_state.mensagens.append(
        {
            "role": "user",
            "content": pergunta
        }
    )

    with st.chat_message("user"):
        st.markdown(pergunta)

    resposta = perguntar(pergunta)

    st.session_state.mensagens.append(
        {
            "role": "assistant",
            "content": resposta
        }
    )

    with st.chat_message("assistant"):
        st.markdown(resposta)