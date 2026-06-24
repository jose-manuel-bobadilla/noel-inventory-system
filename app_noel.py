


# Menú lateral
opcion = st.sidebar.selectbox("Selecciona una opción", ["Ver Inventario", "Ver Tiendas", "Ver Clientes"])

try:
    conn = get_connection()
    
    if opcion == "Ver Inventario":
        st.header("📦 Inventario Actual de Galletas")
        df = pd.read_sql("SELECT * FROM productos", conn)
        st.dataframe(df, use_container_width=True)

    elif opcion == "Ver Tiendas":
        st.header("🏪 Tiendas Mayoristas Registradas")
        df = pd.read_sql("SELECT * FROM tiendas", conn)
        st.dataframe(df, use_container_width=True)

    elif opcion == "Ver Clientes":
        st.header("👥 Directorio de Clientes")
        df = pd.read_sql("SELECT * FROM clientes", conn)
        st.dataframe(df, use_container_width=True)
        
    conn.close()

except Exception as e:
    st.error(f"Error de conexión: {e}")
    st.info("Asegúrate de que MySQL esté corriendo y la contraseña sea correcta.")

