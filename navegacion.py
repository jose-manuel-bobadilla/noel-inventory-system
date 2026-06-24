"""
Punto de entrada de la aplicación Noel Inventory System.

Este módulo construye la navegación multipágina de Streamlit para la suite
de gestión de datos de distribución de Noel. La lógica está organizada en
funciones independientes para facilitar su lectura y mantenimiento:

    - configure_page()              -> Configura la página de Streamlit.
    - create_navigation_structure() -> Define las secciones y páginas.
    - render_header()               -> Muestra el título principal.
    - main()                        -> Orquesta el arranque de la app.

Ejecución:
    streamlit run navegacion.py
"""

import streamlit as st


def configure_page():
    """
    Configura los ajustes globales de la página de Streamlit.

    Debe invocarse una sola vez y antes de renderizar cualquier elemento.
    Define el título de la pestaña del navegador y el diseño ancho ("wide")
    para aprovechar mejor el espacio en pantalla.
    """
    st.set_page_config(
        page_title="Noel Data Suite",
        layout="wide",
    )


def create_navigation_structure():
    """
    Crea la estructura de navegación de la aplicación.

    Agrupa las distintas páginas (.py) en secciones temáticas que se
    mostrarán en el menú lateral de Streamlit.

    Returns:
        dict: diccionario donde cada clave es el nombre de una sección y
        cada valor es la lista de páginas (st.Page) que la componen.
    """
    pages = {
        # Sección para consultar el inventario de productos.
        "Ver inventario": [
            st.Page(
                "inventario.py",  # archivo .py que contiene la página
                title="Inventario",
                icon="📦",
            ),
        ],

        # Sección para administrar tiendas mayoristas y clientes.
        "Control de tiendas y usuarios": [
            # Página de tiendas mayoristas.
            st.Page(
                "tienda.py",
                title="Tiendas",
                icon="🏪",
            ),
            # Página del directorio de clientes.
            st.Page(
                "clientes.py",
                title="Clientes",
                icon="🧘",
            ),
        ],

        # Sección de administración (alta y baja de datos).
        "Administración": [
            st.Page("gestion.py", title="Modificar Datos", icon="⚙️"),
        ],

        # Sección de análisis y visualización de datos.
        "Analisis": [
            st.Page(
                "analisis.py",
                title="Graficas de diferentes consultas",
                icon="📶",
            ),
        ],
    }
    return pages


def render_header():
    """
    Renderiza el encabezado principal de la aplicación.

    Muestra el título visible en la parte superior de la interfaz.
    """
    st.title("🍪 Noel: Gestión de Datos de Distribución")


def main():
    """
    Función principal que orquesta el arranque de la aplicación.

    Configura la página, muestra el encabezado, construye la navegación
    y ejecuta la página seleccionada por el usuario.
    """
    # 1. Configuración global de la página.
    configure_page()

    # 2. Encabezado visible de la aplicación.
    render_header()

    # 3. Construcción de la estructura de navegación.
    pages = create_navigation_structure()

    # 4. Inicialización del menú de navegación y ejecución de la página activa.
    pg = st.navigation(pages)
    pg.run()


# Entry point: ejecuta la aplicación cuando se lanza con `streamlit run`.
if __name__ == "__main__":
    main()
