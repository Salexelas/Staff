import os
import psycopg2
from psycopg2.extras import RealDictCursor
from contextlib import contextmanager
from dotenv import load_dotenv

load_dotenv()

# ─────────────────────────
# Infraestructura (conexión)
# ─────────────────────────

DATABASE_URL = os.getenv("DATABASE_URL")
if not DATABASE_URL:
    raise RuntimeError("DATABASE_URL no está configurada")

# ─────────────────────────
# Connection handling
# ─────────────────────────

@contextmanager
def get_conn():
    conn = psycopg2.connect(DATABASE_URL)
    try:
        yield conn
        conn.commit()
    except Exception:
        conn.rollback()
        raise
    finally:
        conn.close()

# ─────────────────────────
# Query execution (READ ONLY)
# ─────────────────────────

def run_sql(query: str) -> list[dict]:
    """
    Ejecuta SOLO SELECT.
    Devuelve filas como dict.
    """
    q = query.strip().lower()

    if not q.startswith("select"):
        raise ValueError("Solo se permiten queries SELECT")

    with get_conn() as conn:
        with conn.cursor(cursor_factory=RealDictCursor) as cur:
            cur.execute(query)
            return cur.fetchall()