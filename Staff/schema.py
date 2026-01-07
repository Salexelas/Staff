TABLE_SCHEMA = """
Tabla disponible:

sales(
  id BIGSERIAL,
  customer_name TEXT,
  amount NUMERIC,
  created_by TEXT,
  created_at TIMESTAMPTZ,
  updated_at TIMESTAMPTZ,
  version INTEGER
)
"""