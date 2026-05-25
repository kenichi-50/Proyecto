from fastapi import APIRouter, HTTPException
from app.database import ejecutar_consulta, DB_HOST, DB_NAME


router = APIRouter(
    prefix="/sistema",
    tags=["Sistema"]
)


@router.get("/")
def inicio():
    return {
        "correcto": True,
        "mensaje": "API Clínica Médica con Citus funcionando correctamente",
        "conexion": "coordinator",
        "host": DB_HOST,
        "base_datos": DB_NAME,
        "documentacion": "http://localhost:8000/docs"
    }


@router.get("/salud")
def verificar_salud():
    try:
        respuesta = ejecutar_consulta("SELECT NOW() AS fecha_servidor")
        return {
            "correcto": True,
            "mensaje": "Conexión exitosa con la base de datos distribuida",
            "host": DB_HOST,
            "base_datos": DB_NAME,
            "tiempo_ms": respuesta["tiempo_ms"],
            "datos": respuesta["datos"]
        }
    except Exception as error:
        raise HTTPException(status_code=500, detail=str(error))


@router.get("/estado-nodos")
def estado_nodos():
    try:
        return ejecutar_consulta(
            """
            SELECT 
                nodeid,
                nodename,
                nodeport,
                isactive
            FROM pg_dist_node
            ORDER BY nodeid
            """
        )
    except Exception as error:
        raise HTTPException(status_code=500, detail=str(error))