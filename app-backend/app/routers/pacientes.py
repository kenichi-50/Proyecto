from fastapi import APIRouter, HTTPException
from app.database import ejecutar_consulta
from app.schemas import PacienteEntrada


router = APIRouter(
    prefix="/pacientes",
    tags=["Pacientes"]
)


@router.post("/insertar")
def insertar_paciente(paciente: PacienteEntrada):
    try:
        return ejecutar_consulta(
            """
            INSERT INTO pacientes(ciudad, paciente_id, nombre, cedula, telefono)
            VALUES (%s, %s, %s, %s, %s)
            RETURNING *
            """,
            [
                paciente.ciudad,
                paciente.paciente_id,
                paciente.nombre,
                paciente.cedula,
                paciente.telefono
            ]
        )
    except Exception as error:
        raise HTTPException(status_code=500, detail=str(error))


@router.get("/ciudad/{ciudad}")
def consultar_pacientes_por_ciudad(ciudad: str):
    try:
        return ejecutar_consulta(
            """
            SELECT *
            FROM pacientes
            WHERE ciudad = %s
            ORDER BY paciente_id
            LIMIT 100
            """,
            [ciudad]
        )
    except Exception as error:
        raise HTTPException(status_code=500, detail=str(error))


@router.get("/conteo-por-ciudad")
def contar_pacientes_por_ciudad():
    try:
        return ejecutar_consulta(
            """
            SELECT ciudad, COUNT(*) AS total_pacientes
            FROM pacientes
            GROUP BY ciudad
            ORDER BY ciudad
            """
        )
    except Exception as error:
        raise HTTPException(status_code=500, detail=str(error))