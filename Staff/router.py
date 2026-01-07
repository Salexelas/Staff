def route_query(llm, query: str) -> str:
    prompt = f"Responde SOLO 'sql' o 'general'. Petición: {query}"
    r = llm.predict(prompt, max_tokens=10).lower()
    return "sql" if "sql" in r else "general"