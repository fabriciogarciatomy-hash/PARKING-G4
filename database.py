
# =====================================================
# PROYECTO: SISTEMA DE GESTION DE ESTACIONAMIENTO
# GRUPO: G4
# ARCHIVO: database.py
# FUNCION: Crear y administrar la base de datos SQLite
# =====================================================

import sqlite3
from pathlib import Path

from config import RUTA_BD, CAPACIDAD_TOTAL


# Obtener la ubicacion absoluta del proyecto
BASE_DIR = Path(__file__).resolve().parent
RUTA_COMPLETA_BD = BASE_DIR / RUTA_BD


def conectar():
    """Establece una conexion con la base de datos."""

    RUTA_COMPLETA_BD.parent.mkdir(parents=True, exist_ok=True)

    conexion = sqlite3.connect(
        str(RUTA_COMPLETA_BD),
        timeout=10
    )

    conexion.row_factory = sqlite3.Row

    # Activar claves foraneas
    conexion.execute("PRAGMA foreign_keys = ON")

    # Configurar espera ante operaciones simultaneas
    conexion.execute("PRAGMA busy_timeout = 10000")

    return conexion


def crear_tablas():
    """Crea todas las tablas del sistema."""

    conexion = conectar()
    cursor = conexion.cursor()

    try:

        # ---------------------------------------------
        # TABLA 1: USUARIOS
        # ---------------------------------------------
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS usuarios (
                id_usuario INTEGER PRIMARY KEY AUTOINCREMENT,
                nombre_usuario TEXT NOT NULL UNIQUE,
                password_hash TEXT NOT NULL,
                rol TEXT NOT NULL DEFAULT 'operador',
                activo INTEGER NOT NULL DEFAULT 1,
                fecha_creacion TEXT DEFAULT CURRENT_TIMESTAMP
            )
        """)

        # ---------------------------------------------
        # TABLA 2: VEHICULOS
        # ---------------------------------------------
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS vehiculos (
                id_vehiculo INTEGER PRIMARY KEY AUTOINCREMENT,
                placa TEXT NOT NULL UNIQUE,
                propietario TEXT NOT NULL,
                tipo_vehiculo TEXT NOT NULL,
                telefono TEXT,
                fecha_registro TEXT DEFAULT CURRENT_TIMESTAMP
            )
        """)

        # ---------------------------------------------
        # TABLA 3: ESPACIOS
        # ---------------------------------------------
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS espacios (
                id_espacio INTEGER PRIMARY KEY AUTOINCREMENT,
                codigo TEXT NOT NULL UNIQUE,
                estado TEXT NOT NULL DEFAULT 'Disponible',
                tipo_espacio TEXT NOT NULL DEFAULT 'General'
            )
        """)

        # ---------------------------------------------
        # TABLA 4: MOVIMIENTOS
        # ---------------------------------------------
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS movimientos (
                id_movimiento INTEGER PRIMARY KEY AUTOINCREMENT,
                id_vehiculo INTEGER NOT NULL,
                id_espacio INTEGER NOT NULL,
                fecha_entrada TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP,
                fecha_salida TEXT,
                tarifa_total REAL NOT NULL DEFAULT 0,
                estado TEXT NOT NULL DEFAULT 'Activo',

                FOREIGN KEY (id_vehiculo)
                    REFERENCES vehiculos(id_vehiculo),

                FOREIGN KEY (id_espacio)
                    REFERENCES espacios(id_espacio)
            )
        """)

        # ---------------------------------------------
        # TABLA 5: HISTORIAL DE OPERACIONES
        # ---------------------------------------------
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS historial (
                id_historial INTEGER PRIMARY KEY AUTOINCREMENT,
                descripcion TEXT NOT NULL,
                fecha TEXT DEFAULT CURRENT_TIMESTAMP,
                tipo_operacion TEXT NOT NULL
            )
        """)

        # ---------------------------------------------
        # INDICES PARA EVITAR DUPLICADOS ACTIVOS
        # ---------------------------------------------
        cursor.execute("""
            CREATE UNIQUE INDEX IF NOT EXISTS
            idx_vehiculo_activo
            ON movimientos(id_vehiculo)
            WHERE estado = 'Activo'
        """)

        cursor.execute("""
            CREATE UNIQUE INDEX IF NOT EXISTS
            idx_espacio_activo
            ON movimientos(id_espacio)
            WHERE estado = 'Activo'
        """)

        conexion.commit()

        print("Tablas creadas correctamente.")

    except sqlite3.Error:
        conexion.rollback()
        raise

    finally:
        conexion.close()


def crear_espacios():
    """Registra los espacios iniciales del estacionamiento."""

    conexion = conectar()
    cursor = conexion.cursor()

    try:

        for numero in range(1, CAPACIDAD_TOTAL + 1):

            codigo = f"E-{numero:02d}"

            cursor.execute("""
                INSERT OR IGNORE INTO espacios (codigo, estado)
                VALUES (?, 'Disponible')
            """, (codigo,))

        conexion.commit()

        print(f"{CAPACIDAD_TOTAL} espacios inicializados.")

    except sqlite3.Error:
        conexion.rollback()
        raise

    finally:
        conexion.close()


def inicializar_base_datos():
    """Prepara la base de datos completa."""

    crear_tablas()
    crear_espacios()

    print("Base de datos inicializada correctamente.")
    print(f"Ubicacion: {RUTA_COMPLETA_BD}")


if __name__ == "__main__":
    inicializar_base_datos()
