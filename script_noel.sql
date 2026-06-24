-- Creación de la base de datos

CREATE DATABASE IF NOT EXISTS noel_gestion_datos;
USE noel_gestion_datos;

-- 1. Tabla de Productos
CREATE TABLE productos (
    producto_id INT AUTO_INCREMENT PRIMARY KEY,
    nombre VARCHAR(100) NOT NULL,
    categoria ENUM('Galletas Dulces', 'Galletas Saladas', 'Wafer', 'Saludable') NOT NULL,
    precio_unitario DECIMAL(10, 2) NOT NULL,
    stock_actual INT DEFAULT 0
);

-- 2. Tabla de Tiendas Mayoristas (Distribución)
CREATE TABLE tiendas (
    tienda_id INT AUTO_INCREMENT PRIMARY KEY,
    nombre_comercial VARCHAR(150) NOT NULL,
    ciudad VARCHAR(100) NOT NULL,
    direccion VARCHAR(255) NOT NULL,
    telefono VARCHAR(20) NOT NULL
);

-- 3. Tabla de Clientes (Contacto clientes)
CREATE TABLE clientes (
    cliente_id INT AUTO_INCREMENT PRIMARY KEY,
    nombre_completo VARCHAR(150) NOT NULL,
    correo VARCHAR(100) UNIQUE NOT NULL,
    identificacion VARCHAR(20) UNIQUE NOT NULL
);

-- 4. Tabla de Ventas 
CREATE TABLE ventas (
    venta_id INT AUTO_INCREMENT PRIMARY KEY,
    fecha DATETIME DEFAULT CURRENT_TIMESTAMP,
    tienda_id INT,
    cliente_id INT,
    total_venta DECIMAL(15, 2) DEFAULT 0,
    FOREIGN KEY (tienda_id) REFERENCES tiendas(tienda_id),
    FOREIGN KEY (cliente_id) REFERENCES clientes(cliente_id)
    );