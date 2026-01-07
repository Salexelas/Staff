''' import streamlit as st
from auth import require_user
from sidebar import render_sidebar
from views.ml import render as ml_view

from views.sales import render as sales_view
from views.clients import render as clients_view
# from views.production import render as production_view

st.set_page_config(layout="wide")

# 🔐 AUTH GATE
require_user()  # si no hay user → st.stop()

# 🧭 Estado inicial
if "page" not in st.session_state:
    st.session_state.page = "sales"

# 📂 Sidebar (roles → opciones)
render_sidebar()

# 🧠 Router manual
page = st.session_state.page

if page == "sales":
    sales_view()

elif page == "clients":
    clients_view()

elif page == "production":
    st.title("🏭 Producción")
    st.info("Módulo en construcción")

elif page == "ML":
    ml_view()

    '''

import streamlit as st
from auth import require_user
from sidebar import render_sidebar
from views.registry import VIEWS

st.set_page_config(layout="wide")

# 🔐 AUTH
require_user()

# 🧭 Estado inicial
if "page" not in st.session_state:
    st.session_state.page = "sales"

# 📂 Sidebar
render_sidebar()

# 🧠 Router
view_map = {v.key: v for v in VIEWS}
current = view_map.get(st.session_state.page)

if not current:
    st.error("Vista no encontrada")
else:
    current.loader()
