"""
Vista de Ventas

Responsabilidades:
- Alta de ventas
- Listado e historial
- Estadísticas y KPIs

Notas:
- El control de acceso por rol se resuelve a nivel UI
- La navegación se maneja desde app.py / registry
"""

import streamlit as st
from auth import get_user_roles
from repository import (
    insert_sale,
    get_sales,
    get_sales_by_customer,
)


def render() -> None:
    st.title("🧾 Ventas")

    # ── Roles
    roles = {r["role"] for r in get_user_roles()}

    if "admin" in roles:
        st.info("🔐 Modo administrador")

    # ─────────────────────────────
    # Tabs principales
    # ─────────────────────────────
    tab_new, tab_list, tab_stats = st.tabs([
        "➕ Nueva venta",
        "📋 Historial",
        "📊 Estadísticas",
    ])

    # ==========================================================
    # TAB 1 — NUEVA VENTA
    # ==========================================================
    with tab_new:
        st.subheader("Registrar venta")

        with st.form("new_sale_form"):
            customer = st.text_input("Cliente")
            amount = st.number_input("Monto", min_value=0.0, step=1.0)

            submitted = st.form_submit_button("Confirmar venta")

        if submitted:
            if not customer:
                st.error("Cliente obligatorio")
                return

            if amount <= 0:
                st.error("Monto inválido")
                return

            with st.spinner("Guardando venta..."):
                insert_sale(customer, amount)

            st.toast("Venta guardada correctamente", icon="✅")

    # ==========================================================
    # TAB 2 — HISTORIAL
    # ==========================================================
    with tab_list:
        st.subheader("Ventas confirmadas")

        with st.expander("🔎 Filtros"):
            min_amount = st.number_input(
                "Monto mínimo",
                min_value=0.0,
                value=0.0,
            )

        sales = get_sales()

        if min_amount > 0:
            sales = [s for s in sales if s["amount"] >= min_amount]

        if not sales:
            st.info("No hay ventas para mostrar")
            return

        st.table([
            {
                "ID": s["id"],
                "Cliente": s["customer_name"],
                "Monto": float(s["amount"]),
                "Usuario": s["created_by"],
                "Versión": s["version"],
            }
            for s in sales
        ])

    # ==========================================================
    # TAB 3 — ESTADÍSTICAS
    # ==========================================================
    with tab_stats:
        st.subheader("📊 Estadísticas de ventas")

        stats_tables, stats_charts, stats_kpis = st.tabs([
            "📋 Tablas",
            "📈 Gráficos",
            "📊 KPIs",
        ])

        sales_by_customer = get_sales_by_customer()

        # ── TABLAS
        with stats_tables:
            st.markdown("### Ventas por cliente")

            st.table([
                {
                    "Cliente": s["customer_name"],
                    "Cantidad ventas": s["total_sales"],
                    "Total vendido": float(s["total_amount"]),
                }
                for s in sales_by_customer
            ])

        # ── GRÁFICOS
        with stats_charts:
            st.markdown("### Distribución de ventas")

            chart_data = {
                s["customer_name"]: s["total_amount"]
                for s in sales_by_customer
            }

            st.bar_chart(chart_data)

        # ── KPIs
        with stats_kpis:
            col1, col2, col3 = st.columns(3)

            total_amount = sum(s["total_amount"] for s in sales_by_customer)
            total_sales = sum(s["total_sales"] for s in sales_by_customer)
            total_customers = len(sales_by_customer)

            with col1:
                st.metric("💰 Total vendido", f"${total_amount:,.0f}")

            with col2:
                st.metric("🧾 Cantidad ventas", total_sales)

            with col3:
                st.metric("👥 Clientes activos", total_customers)