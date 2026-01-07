import streamlit as st
from supabase_client import supabase

def require_user():
    if "user" not in st.session_state:
        email = st.text_input("Email")
        password = st.text_input("Password", type="password")
        if st.button("Login"):
            # Este JWT va a validar las RLS policies
            user = supabase.auth.sign_in_with_password({"email": email, "password": password})
            st.session_state.user = user.session.user
            st.rerun()
        st.stop()
    return st.session_state.user


def get_user_roles():
    res = (
        supabase
        .rpc("get_user_roles")  # la creamos ahora
        .execute()
    )
    return res.data or []