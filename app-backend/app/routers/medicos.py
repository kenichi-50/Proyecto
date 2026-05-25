from fastapi import APIRouter, HTTPException
from app.database import ejecutar_consulta


router = APIRouter(
    prefix="/medicos",
    tags=["Médicos"]
)


@router.get("/ciudad/{ciudad}")
def consultar_medicos_por_ciudad(ciudad: str):
    try:
        return ejecutar_consulta(
            """
            SELECT *
            FROM medicos
            WHERE ciudad = %s
            ORDER BY medico_id
            LIMIT 100
            """,
            [ciudad]
        )
    except Exception as error:
        raise HTTPException(status_code=500, detail=str(error))


@router.get("/especialidades")
def consultar_especialidades():
    try:
        return ejecutar_consulta(
            """
            SELECT ciudad, especialidad, COUNT(*) AS total_medicos
            FROM medicos
            GROUP BY ciudad, especialidad
            ORDER BY ciudad, especialidad
            """
        )
    except Exception as error:
        raise HTTPException(status_code=500, detail=str(error))