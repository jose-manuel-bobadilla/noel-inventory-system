import streamlit as st
import pandas as pd
from modelos.sql_conect import get_connection # Importamos tu función

st.header("📦 Inventario Actual de Galletas")

try:
    conn = get_connection()
    df = pd.read_sql("SELECT * FROM productos", conn)
    st.dataframe(df, use_container_width=True)
    conn.close()
except Exception as e:
    st.error(f"Error al cargar inventario: {e}")