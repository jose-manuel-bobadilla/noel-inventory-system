import streamlit as st
import pandas as pd
from modelos.sql_conect import get_connection

st.header("⚙️ Panel de Control de Datos")

# Usamos pestañas internas de Streamlit para no saturar la pantalla
tab1, tab2 = st.tabs(["➕ Agregar Producto", "❌ Eliminar Producto"])

# ==========================================
# PESTAÑA 1: AGREGAR PRODUCTO
# ==========================================
with tab1:
    st.subheader("Registrar nueva galleta en el inventario")
    
    # Formulario en el Front
    nombre_prod = st.text_input("Nombre del Producto (ej: Chokis)", key="add_name")
    
    # Crea lista con opciones 
    categoria_prod = st.selectbox(                                  
        "Categoría", 
        ['Galletas Dulces', 'Galletas Saladas', 'Wafer', 'Saludable'], 
        key="add_cat"
    )
    precio_prod = st.number_input("Precio Unitario ($)", min_value=0.0, step=50.0, key="add_price")
    stock_prod = st.number_input("Cantidad Inicial en Stock", min_value=0, step=10, key="add_stock")
    
    if st.button("Guardar en MySQL", type="primary"):
        if nombre_prod:
            try:
                conn = get_connection()
                cursor = conn.cursor()
                
                # Query directo usando tu conector
                query = "INSERT INTO productos (nombre, categoria, precio_unitario, stock_actual) VALUES (%s, %s, %s, %s)"
                cursor.execute(query, (nombre_prod, categoria_prod, precio_prod, stock_prod))
                
                conn.commit() # ¡Obligatorio para que impacte la BD!
                cursor.close()
                conn.close()
                
                st.success(f"¡Excelente! '{nombre_prod}' se guardó correctamente en la base de datos.")
            except Exception as e:
                st.error(f"Error al conectar con la base de datos: {e}")
        else:
            st.warning("Por favor, escribe el nombre del producto antes de guardar.")

# ==========================================
# PESTAÑA 2: ELIMINAR PRODUCTO
# ==========================================
with tab2:
    st.subheader("Dar de baja un producto del sistema")
    
    try:
        conn = get_connection()
        # Traemos los productos actuales para que el usuario elija cuál borrar de una lista
        df_productos = pd.read_sql("SELECT producto_id, nombre FROM productos", conn)
        conn.close()
        
        if not df_productos.empty:
            # Creamos un diccionario para mostrar el nombre pero manejar el ID por debajo
            opciones_productos = {row['nombre']: row['producto_id'] for _, row in df_productos.iterrows()}
            producto_seleccionado = st.selectbox("Selecciona el producto a eliminar", opciones_productos.keys())
            
            id_a_borrar = opciones_productos[producto_seleccionado]
            
            # Botón de peligro para borrar
            if st.button(f"Eliminar {producto_seleccionado} permanentemente", type="secondary"):
                try:
                    conn = get_connection()
                    cursor = conn.cursor()
                    
                    query = "DELETE FROM productos WHERE producto_id = %s"
                    cursor.execute(query, (id_a_borrar,))
                    
                    conn.commit()
                    cursor.close()
                    conn.close()
                    
                    st.error(f"El producto '{producto_seleccionado}' ha sido eliminado.")
                    # Truco para recargar la página y actualizar la lista desplegable
                    st.rerun()
                    
                except Exception as e:
                    st.error(f"No se pudo eliminar. Recuerda que si el producto ya está amarrado a una venta, MySQL bloqueará el borrado por seguridad (Llave Foránea): {e}")
        else:
            st.info("No hay productos registrados en la base de datos para eliminar.")
            
    except Exception as e:
        st.error(f"Error al cargar la lista de productos: {e}")