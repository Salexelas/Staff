import streamlit as st
from auth import get_user_roles
from views.rag_app import ask_question   # donde inicializás el pipeline

def render_result(result: dict):
    route = result.get("route")

    if route == "sql":
        st.markdown("### 🧠 Interpretación")
        st.write(result["answer"])

        st.markdown("### 🧾 SQL generado")
        st.code(result["sql"], language="sql")

        st.markdown("### 📊 Datos")
        st.json(result["data"])
    else:
        st.markdown("### 💬 Respuesta")
        st.write(result["answer"])


def render() -> None:
    st.title("🤖 Machine Learning")

    roles = {r["role"] for r in get_user_roles()}
    if "admin" in roles:
        st.info("🔐 Modo administrador")

    _, tab_rag = st.tabs(["🧠 Modelos ML", "📚 RAG / Q&A"])

    with tab_rag:
        st.subheader("📚 Preguntas sobre datos")

        question = st.text_input(
            "❓ Escribí tu pregunta",
            placeholder="Ej: ¿Cuánto vendió cada cliente?",
        )

        if st.button("🔍 Consultar", use_container_width=True):
            if not question:
                st.warning("Ingresá una pregunta")
                return

            with st.spinner("Consultando conocimiento..."):
                result = ask_question(question)

            render_result(result)