from schema import TABLE_SCHEMA

def generate_sql(llm, user_query: str) -> str:
    prompt = f"""
Eres un experto en SQL para PostgreSQL.
Usa SOLO las columnas listadas.

{TABLE_SCHEMA}

Pregunta: {user_query}

Devuelve SOLO la query SQL.
"""
    return llm.predict(prompt, max_tokens=200).strip()