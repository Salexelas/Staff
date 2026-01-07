from router import route_query
from sql_generator import generate_sql
from supabase_client import execute_semantic_sql

def explain_answer(llm, question, data):
    prompt = f"""
Respondé en español, claro y breve.

Pregunta: {question}
Datos: {data}
"""
    return llm.predict(prompt, max_tokens=150)

def pipeline(query, llms, rag):
    route = route_query(llms["router"], query)

    if route == "sql":
        sql = generate_sql(llms["sql"], query)
        data = execute_semantic_sql(sql)
        answer = explain_answer(llms["general"], query, data)

        return {
            "route": "sql",
            "sql": sql,
            "data": data,
            "answer": answer
        }

    else:
        ctx = rag.search(query)
        prompt = f"Usa este contexto:\n{ctx}\n\nPregunta:{query}"
        return {
            "route": "general",
            "answer": llms["general"].predict(prompt)
        }