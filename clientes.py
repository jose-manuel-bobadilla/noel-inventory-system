import streamlit as st
import pandas as pd
from modelos.sql_conect import get_connection

st.header("👥 Directorio de Clientes")

try:
    conn = get_connection()
    df = pd.read_sql("SELECT * FROM clientes", conn)
    st.dataframe(df, use_container_width=True)
    conn.close()
except Exception as e:
    st.error(f"Error al cargar clientes: {e}")