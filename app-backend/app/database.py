import os
import time
import psycopg2
from psycopg2.extras import RealDictCursor


DB_HOST = os.getenv("DB_HOST", "coordinator")
DB_PORT = os.getenv("DB_PORT", "5432")
DB_NAME = os.getenv("DB_NAME", "clinica")
DB_USER = os.getenv("DB_USER", "postgres")
DB_PASSWORD = os.getenv("DB_PASSWORD", "postgres")


def obtener_conexion():
    return psycopg2.connect(
        host=DB_HOST,
        port=DB_PORT,
        database=DB_NAME,
        user=DB_USER,
        password=DB_PASSWORD,
        cursor_factory=RealDictCursor
    )


def ejecutar_consulta(sql, parametros=None):
    if parametros is None:
        parametros = []

    inicio = time.perf_counter()
    conexion = obtener_conexion()
    cursor = conexion.cursor()

    try:
        cursor.execute(sql, parametros)

        if cursor.description:
            datos = cursor.fetchall()
        else:
            datos = []

        conexion.commit()
        fin = time.perf_counter()

        return {
            "correcto": True,
            "mensaje": "Consulta ejecutada correctamente",
            "tiempo_ms": round((fin - inicio) * 1000, 3),
            "filas": cursor.rowcount,
            "datos": datos
        }

    except Exception as error:
        conexion.rollback()
        raise error

    finally:
        cursor.close()
        conexion.close()