from fastapi import APIRouter, HTTPException
from app.database import ejecutar_consulta
from app.schemas import CitaEntrada


router = APIRouter(
    prefix="/citas",
    tags=["Citas"]
)


@router.post("/insertar")
def insertar_cita(cita: CitaEntrada):
    try:
        return ejecutar_consulta(
            """
            INSERT INTO citas(ciudad, cita_id, paciente_id, medico_id, fecha_cita, estado)
            VALUES (%s, %s, %s, %s, %s, %s)
            RETURNING *
            """,
            [
                cita.ciudad,
                cita.cita_id,
                cita.paciente_id,
                cita.medico_id,
                cita.fecha_cita,
                cita.estado
            ]
        )
    except Exception as error:
        raise HTTPException(status_code=500, detail=str(error))


@router.get("/ciudad/{ciudad}")
def consultar_citas_por_ciudad(ciudad: str):
    try:
        return ejecutar_consulta(
            """
            SELECT *
            FROM citas
            WHERE ciudad = %s
            ORDER BY cita_id
            LIMIT 100
            """,
            [ciudad]
        )
    except Exception as error:
        raise HTTPException(status_code=500, detail=str(error))


@router.get("/estado")
def consultar_citas_por_estado():
    try:
        return ejecutar_consulta(
            """
            SELECT ciudad, estado, COUNT(*) AS total_citas
            FROM citas
            GROUP BY ciudad, estado
            ORDER BY ciudad, estado
            """
        )
    except Exception as error:
        raise HTTPException(status_code=500, detail=str(error))