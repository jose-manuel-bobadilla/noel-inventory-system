# 🍪 Noel Inventory System

**Noel Inventory System** es una aplicación web de gestión de datos para la
distribución mayorista de galletas Noel. Construida con **Streamlit** y
**MySQL**, permite consultar el inventario, administrar tiendas y clientes,
registrar y modificar datos, y analizar la información mediante gráficas
interactivas, todo desde una interfaz limpia y multipágina.

El proyecto está pensado como una herramienta interna sencilla y mantenible:
las credenciales nunca se exponen en el código (se gestionan con variables de
entorno), la navegación está modularizada y el esquema de base de datos es
relacional y normalizado.

---

## ✨ Features principales

- 📦 **Gestión de inventario** — Consulta en tiempo real del stock y precios de
  los productos por categoría (Galletas Dulces, Saladas, Wafer, Saludable).
- 🏪 **Control de tiendas mayoristas** — Directorio de tiendas distribuidoras
  con ciudad, dirección y teléfono de contacto.
- 🧘 **Directorio de clientes** — Registro de clientes con identificación y
  correo únicos.
- ⚙️ **Administración de datos** — Alta y baja de registros desde la propia
  interfaz, sin necesidad de tocar la base de datos manualmente.
- 📶 **Análisis visual** — Gráficas interactivas con Plotly a partir de
  diferentes consultas de negocio.
- 🔐 **Seguridad** — Credenciales gestionadas con `.env` y nunca versionadas.
- 🧭 **Navegación multipágina** — Menú lateral organizado por secciones
  temáticas mediante `st.navigation`.

---

## 🛠️ Tech stack

| Tecnología               | Versión   | Uso en el proyecto                          |
| ------------------------ | --------- | ------------------------------------------- |
| Python                   | 3.10+     | Lenguaje principal                          |
| Streamlit                | 1.28.1    | Framework de la interfaz web                |
| Pandas                   | 2.0.3     | Manipulación y carga de datos en DataFrames |
| Plotly                   | 5.16.1    | Gráficas interactivas de análisis           |
| mysql-connector-python   | 8.0.33    | Conector con la base de datos MySQL         |
| python-dotenv            | 1.0.0     | Carga de variables de entorno desde `.env`  |
| MySQL                    | 8.0+      | Motor de base de datos relacional           |

---

## 🚀 Quick start

Sigue estos pasos para poner en marcha el proyecto en tu máquina local.

### 1. Clonar el repositorio

```bash
git clone https://github.com/<tu-usuario>/noel-inventory-system.git
cd noel-inventory-system
```

### 2. Crear y activar un entorno virtual

```bash
# Crear el entorno virtual
python -m venv venv

# Activar en Windows (PowerShell)
venv\Scripts\Activate.ps1

# Activar en macOS / Linux
source venv/bin/activate
```

### 3. Instalar las dependencias

```bash
pip install -r requirements.txt
```

### 4. Configurar las variables de entorno

Copia la plantilla `.env.example` a `.env` y rellena tus credenciales reales:

```bash
# Windows
copy .env.example .env

# macOS / Linux
cp .env.example .env
```

Edita el archivo `.env`:

```env
DB_HOST=127.0.0.1
DB_USER=root
DB_PASSWORD=tu_contraseña_real
DB_NAME=noel_gestion_datos
```

> ⚠️ El archivo `.env` está incluido en `.gitignore` y **nunca** se sube al
> repositorio.

### 5. Crear la base de datos

Importa el esquema desde el script SQL incluido:

```bash
mysql -u root -p < script_noel.sql
```

### 6. Probar la conexión (opcional)

```bash
python modelos/sql_conect.py
```

Si todo está correcto verás un mensaje de **conexión exitosa**.

### 7. Ejecutar la aplicación

```bash
streamlit run navegacion.py
```

La aplicación se abrirá automáticamente en tu navegador
(`http://localhost:8501`).

---

## 📂 Project structure

```
Noel aplicacion/
│
├── modelos/
│   ├── __init__.py
│   └── sql_conect.py        # Conexión a MySQL (lee credenciales del .env)
│
├── navegacion.py            # Punto de entrada: navegación multipágina
├── inventario.py            # Página: inventario de productos
├── tienda.py                # Página: tiendas mayoristas
├── clientes.py              # Página: directorio de clientes
├── gestion.py               # Página: alta y baja de datos
├── analisis.py              # Página: gráficas de análisis
├── app_noel.py              # Vista simple alternativa (selectbox)
│
├── script_noel.sql          # Script de creación de la base de datos
├── requirements.txt         # Dependencias del proyecto
├── .env.example             # Plantilla de variables de entorno
├── .env                     # Credenciales reales (NO versionado)
├── .gitignore               # Archivos y carpetas ignorados por git
└── README.md                # Este archivo
```

---

## 📖 Guía de uso

Una vez ejecutada la aplicación, utiliza el **menú lateral** para navegar entre
las secciones:

- **📦 Inventario** — Muestra todos los productos con su categoría, precio
  unitario y stock actual.
- **🏪 Tiendas** — Lista las tiendas mayoristas registradas con su ubicación y
  datos de contacto.
- **🧘 Clientes** — Presenta el directorio de clientes con su identificación y
  correo.
- **⚙️ Modificar Datos** — Permite agregar nuevos registros o eliminar
  existentes directamente desde la interfaz.
- **📶 Graficas** — Genera visualizaciones interactivas a partir de distintas
  consultas (ventas, inventario, etc.).

---

## 🗄️ Database schema

La base de datos `noel_gestion_datos` está compuesta por cuatro tablas
relacionadas:

### `productos`
| Columna           | Tipo            | Descripción                                |
| ----------------- | --------------- | ------------------------------------------ |
| producto_id       | INT (PK, AI)    | Identificador único del producto           |
| nombre            | VARCHAR(100)    | Nombre del producto                        |
| categoria         | ENUM            | Dulces / Saladas / Wafer / Saludable       |
| precio_unitario   | DECIMAL(10,2)   | Precio por unidad                          |
| stock_actual      | INT             | Unidades disponibles (por defecto 0)       |

### `tiendas`
| Columna           | Tipo            | Descripción                                |
| ----------------- | --------------- | ------------------------------------------ |
| tienda_id         | INT (PK, AI)    | Identificador único de la tienda           |
| nombre_comercial  | VARCHAR(150)    | Nombre comercial de la tienda              |
| ciudad            | VARCHAR(100)    | Ciudad donde opera                         |
| direccion         | VARCHAR(255)    | Dirección física                           |
| telefono          | VARCHAR(20)     | Teléfono de contacto                       |

### `clientes`
| Columna           | Tipo            | Descripción                                |
| ----------------- | --------------- | ------------------------------------------ |
| cliente_id        | INT (PK, AI)    | Identificador único del cliente            |
| nombre_completo   | VARCHAR(150)    | Nombre completo del cliente                |
| correo            | VARCHAR(100)    | Correo electrónico (único)                 |
| identificacion    | VARCHAR(20)     | Documento de identidad (único)             |

### `ventas`
| Columna           | Tipo            | Descripción                                |
| ----------------- | --------------- | ------------------------------------------ |
| venta_id          | INT (PK, AI)    | Identificador único de la venta            |
| fecha             | DATETIME        | Fecha y hora (por defecto la actual)       |
| tienda_id         | INT (FK)        | Referencia a `tiendas.tienda_id`           |
| cliente_id        | INT (FK)        | Referencia a `clientes.cliente_id`         |
| total_venta       | DECIMAL(15,2)   | Importe total de la venta                  |

**Relaciones:** cada venta está asociada a una tienda (`tienda_id`) y a un
cliente (`cliente_id`) mediante claves foráneas.

---

## 🔐 Security

La seguridad de las credenciales es una prioridad de este proyecto:

- Las credenciales de la base de datos **no están hardcodeadas** en el código.
- Se cargan en tiempo de ejecución desde el archivo `.env` con `python-dotenv`.
- El archivo `.env` está listado en `.gitignore`, por lo que **nunca** se sube
  al repositorio.
- Se incluye `.env.example` como plantilla pública (sin datos sensibles) para
  que otros desarrolladores sepan qué variables configurar.

> **Buenas prácticas:** nunca compartas tu archivo `.env` ni publiques tus
> contraseñas. Si una credencial se filtra, cámbiala de inmediato.

---

## 🧯 Troubleshooting

**`Access denied for user 'root'@'localhost'`**
La contraseña en `.env` es incorrecta. Verifica el valor de `DB_PASSWORD`.

**`Unknown database 'noel_gestion_datos'`**
La base de datos no existe. Ejecuta `mysql -u root -p < script_noel.sql`.

**`Can't connect to MySQL server on '127.0.0.1'`**
El servidor MySQL no está en ejecución. Inícialo (servicio MySQL / XAMPP /
Workbench) y vuelve a intentarlo.

**`ModuleNotFoundError: No module named 'streamlit'`**
Las dependencias no están instaladas o el entorno virtual no está activo.
Activa el `venv` y ejecuta `pip install -r requirements.txt`.

**La página queda en blanco o no carga datos**
Comprueba la conexión ejecutando `python modelos/sql_conect.py` para aislar si
el problema es de base de datos o de la interfaz.

---

## 👤 Author

**Jose Manuel Bobadilla**

Proyecto desarrollado como sistema de gestión de inventario y distribución para
Noel.

---

> Hecho con 🍪 y Python.
