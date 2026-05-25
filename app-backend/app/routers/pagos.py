from fastapi import APIRouter, HTTPException
from app.database import ejecutar_consulta
from app.schemas import PagoEntrada


router = APIRouter(
    prefix="/pagos",
    tags=["Pagos"]
)


@router.post("/insertar")
def insertar_pago(pago: PagoEntrada):
    try:
        return ejecutar_consulta(
            """
            INSERT INTO pagos(ciudad, pago_id, cita_id, monto, metodo_pago, fecha_pago)
            VALUES (%s, %s, %s, %s, %s, %s)
            RETURNING *
            """,
            [
                pago.ciudad,
                pago.pago_id,
                pago.cita_id,
                pago.monto,
                pago.metodo_pago,
                pago.fecha_pago
            ]
        )
    except Exception as error:
        raise HTTPException(status_code=500, detail=str(error))


@router.get("/ciudad/{ciudad}")
def consultar_pagos_por_ciudad(ciudad: str):
    try:
        return ejecutar_consulta(
            """
            SELECT *
            FROM pagos
            WHERE ciudad = %s
            ORDER BY pago_id
            LIMIT 100
            """,
            [ciudad]
        )
    except Exception as error:
        raise HTTPException(status_code=500, detail=str(error))


@router.get("/recaudacion")
def consultar_recaudacion():
    try:
        return ejecutar_consulta(
            """
            SELECT 
                ciudad,
                COUNT(*) AS total_pagos,
                SUM(monto) AS total_recaudado,
                ROUND(AVG(monto), 2) AS promedio_pago
            FROM pagos
            GROUP BY ciudad
            ORDER BY ciudad
            """
        )
    except Exception as error:
        raise HTTPException(status_code=500, detail=str(error))