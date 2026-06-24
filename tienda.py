import streamlit as st
import pandas as pd
from modelos.sql_conect import get_connection

st.header("🏪 Tiendas Mayoristas Registradas")

try:
    conn = get_connection()
    df = pd.read_sql("SELECT * FROM tiendas", conn)
    st.dataframe(df, use_container_width=True)
    conn.close()
except Exception as e:
    st.error(f"Error al cargar tiendas: {e}")