from supabase_client import supabase

# ── Fuente de verdad
def insert_sale(customer, amount):
    res = (
        supabase
        .table("sales")
        .insert({
            "customer_name": customer,
            "amount": amount
        })
        .execute()
    )

    if not res.data:
        raise RuntimeError("Insert falló")

    return res.data[0]


def get_sales():
    res = (
        supabase
        .table("sales")
        .select("id, customer_name, amount, created_by, created_at, version")
        .order("created_at", desc=True)
        .execute()
    )

    return res.data or []


# ── Vista derivada
def get_sales_by_customer():
    res = (
        supabase
        .table("sales_by_customer")
        .select("*")
        .order("total_amount", desc=True)
        .execute()
    )

    return res.data or []