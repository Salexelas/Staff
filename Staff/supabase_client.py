from supabase import create_client
import os
from dotenv import load_dotenv
from huggingface_hub import InferenceClient

load_dotenv()

HF_TOKEN = os.environ["HF_TOKEN"]  # 👈 falla explícito si no existe

client = InferenceClient(api_key=HF_TOKEN)

supabase = create_client(
    os.environ["SUPABASE_URL"],
    os.environ["SUPABASE_ANON_KEY"]
)

def execute_semantic_sql(sql: str):
    """
    Ejecuta SQL generado por el LLM.
    Punto único de acceso a la base.
    """
    res = supabase.rpc(
        "execute_sql",
        {"query": sql}
    ).execute()

    return res.data