'''
import streamlit as st
from auth import get_user_roles

def render_sidebar():
    roles = get_user_roles()
    roles = {r["role"] for r in roles}

    st.sidebar.title("📂 Módulos")

    if "admin" in roles or "sales" in roles:
        if st.sidebar.button("🧾 Ventas"):
            st.session_state.page = "sales"

    if "admin" in roles or "production" in roles:
        if st.sidebar.button("🏭 Producción"):
            st.session_state.page = "production"

    if "admin" in roles or "clients" in roles:
        if st.sidebar.button("👥 Clientes"):
            st.session_state.page = "clients"

    if "admin" in roles or "ML" in roles:
        if st.sidebar.button("👥 ML"):
            st.session_state.page = "ML"

'''

import streamlit as st
from auth import get_user_roles
from views.registry import VIEWS


def render_sidebar():
    user_roles = {r["role"] for r in get_user_roles()}

    st.sidebar.title("📂 Módulos")

    for view in VIEWS:
        if user_roles & view.roles:
            if st.sidebar.button(f"{view.icon} {view.label}"):
                st.session_state.page = view.key