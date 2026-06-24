import streamlit as st
import pandas as pd
import plotly.express as px
from modelos.sql_conect import get_connection

st.title("📊 Panel de Analítica - Noel")

st.sidebar.header("Filtros de Análisis")
opciones = ["Todas", "Medellín", "Bogotá", "Cali", "Ibagué"]
filtro_ciudad = st.sidebar.selectbox("Selecciona una Ciudad", opciones)

if filtro_ciudad == "Todas":
    condicion = ""
else:
    condicion = f"WHERE t.ciudad = '{filtro_ciudad}'"

def cargar_datos(query):
    conn = get_connection()
    df = pd.read_sql(query, conn)
    conn.close()
    return df

def obtener_valor_unico(query):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute(query)
    resultado = cursor.fetchone()[0]
    conn.close()
    return resultado

# Métrica 1: Usamos JOIN para llegar a la ciudad
total_ventas = obtener_valor_unico(f"""
    SELECT SUM(v.total_venta) 
    FROM ventas v
    JOIN tiendas t ON v.tienda_id = t.tienda_id
    {condicion}
""")

# Métrica 2: Ticket promedio
ticket_promedio = obtener_valor_unico(f"""
    SELECT ROUND(AVG(v.total_venta),2) 
    FROM ventas v
    JOIN tiendas t ON v.tienda_id = t.tienda_id
    {condicion}
""")

# Métrica 3: Productos (Total general)
productos_vendidos = obtener_valor_unico("SELECT SUM(cantidad) FROM detalle_ventas")

col1, col2 = st.columns(2)

with col1:
    st.metric(label="Total Vendido", value=f"${total_ventas:,.0f}") 
    st.subheader("Ventas Totales por Ciudad")
    # AÑADIMOS LA 'f' ANTES DE LAS COMILLAS
    query_ciudades = f"""
    SELECT t.ciudad, SUM(v.total_venta) as total
    FROM ventas as v
    JOIN tiendas as t ON v.tienda_id = t.tienda_id 
    {condicion}
    GROUP BY t.ciudad
    """
    df_ciudades = cargar_datos(query_ciudades)
    fig = px.bar(df_ciudades, x='ciudad', y='total', color='ciudad')
    st.plotly_chart(fig, use_container_width=True)
    st.divider()

with col2:
    st.metric(label="Ticket Promedio", value=f"${ticket_promedio:,.0f}")
    st.subheader("Promedios de ticket por ciudad")
    # AÑADIMOS LA 'f' ANTES DE LAS COMILLAS
    query_promedios = f"""
    SELECT t.ciudad, ROUND(AVG(v.total_venta),2) AS "ticket promedio"
    FROM ventas as v
    join tiendas as t
    on v.tienda_id = t.tienda_id 
    {condicion}
    group by (t.ciudad);
    """
    df_promedios = cargar_datos(query_promedios)
    fig = px.bar(df_promedios, x='ciudad', y='ticket promedio', color='ciudad')
    st.plotly_chart(fig, use_container_width=True)

st.metric(label="Productos Registrados", value=f"{productos_vendidos:,.0f}") 
st.subheader("Total venta de productos")
query_productos = """
    select p.nombre, sum(dv.cantidad) as "Total ventas"
    from detalle_ventas as dv
    join productos as p
    on dv.producto_id = p.producto_id
    group by (p.nombre);
    """
df_productos = cargar_datos(query_productos)
fig = px.bar(df_productos, x='Total ventas', y='nombre', color='nombre', orientation='h')
st.plotly_chart(fig, use_container_width=True)