import streamlit as st
from repository import get_sales_by_customer

def render():
    st.title("👥 Clientes")
    st.subheader("📊 Ventas por cliente")

    sales_by_customer = get_sales_by_customer()

    st.table([
        {
            "Cliente": s["customer_name"],
            "Cantidad ventas": s["total_sales"],
            "Total vendido": float(s["total_amount"]),
        }
        for s in sales_by_customer
    ])