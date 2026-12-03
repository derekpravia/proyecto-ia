import streamlit as st
import requests

st.set_page_config(
    page_title="Chatbot UADY",
    page_icon="🎓"
)

st.title("Chatbot UADY")

if "messages" not in st.session_state:
    st.session_state.messages = []

prompt = st.chat_input(
    "Pregunta sobre carreras UADY"
)

if prompt:

    st.session_state.messages.append(
        {
            "role": "user",
            "content": prompt
        }
    )

    try:

        response = requests.post(
            "http://localhost:8000/query",
            json={
                "question": prompt
            }
        )

        data = response.json()

        respuesta = data["answer"]

        fuentes = data["sources"]

        texto = respuesta 

        fuentes_unicas = set()

        for fuente in fuentes:
            fuentes_unicas.add(fuente["source"])

        texto += "\n\n### Fuente\n"

        for fuente in fuentes_unicas:
            texto += f"- {fuente}\n"

    except Exception as e:

        texto = f"Error: {e}"

    st.session_state.messages.append(
        {
            "role": "assistant",
            "content": texto
        }
    )

for message in st.session_state.messages:

    with st.chat_message(
        message["role"]
    ):

        st.markdown(
            message["content"]
        )