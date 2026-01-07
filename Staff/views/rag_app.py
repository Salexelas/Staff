import os
from dotenv import load_dotenv
from huggingface_hub import InferenceClient

from llm import HFChatLLM
from pipeline import pipeline
from views.rag import SimpleRAG
from db import run_sql   # ejecuta SQL en postgres

load_dotenv()

# ─────────────────────────
# Inicialización GLOBAL
# ─────────────────────────

hf = InferenceClient(token=os.getenv("HF_TOKEN"))
model = os.getenv("HF_MODEL")

llms = {
    "router": HFChatLLM(
        hf,
        model,
        "Decidís si la pregunta requiere SQL o no."
    ),
    "sql": HFChatLLM(
        hf,
        model,
        "Generás SQL PostgreSQL. SOLO la query."
    ),
    "general": HFChatLLM(
        hf,
        model,
        "Sos un asistente claro en español."
    ),
}

rag = SimpleRAG()
rag.add([
    "Las ventas se almacenan en la tabla sales.",
    "amount representa el monto de la venta.",
    "Supabase es la fuente de verdad.",
])

# ─────────────────────────
# FUNCIÓN QUE USA STREAMLIT
# ─────────────────────────

def ask_question(question: str) -> dict:
    """
    Punto único de entrada para la UI
    """
    result = pipeline(question, llms, rag)

    if result["route"] == "sql":
        result["data"] = run_sql(result["sql"])

    return result