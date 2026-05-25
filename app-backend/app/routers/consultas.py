from fastapi import APIRouter, HTTPException
from app.database import ejecutar_consulta


router = APIRouter(
    prefix="/consultas",
    tags=["Consultas distribuidas"]
)


@router.get("/totales")
def consultar_totales():
    try:
        return ejecutar_consulta(
            """
            SELECT 
                (SELECT COUNT(*) FROM pacientes) AS total_pacientes,
                (SELECT COUNT(*) FROM medicos) AS total_medicos,
                (SELECT COUNT(*) FROM citas) AS total_citas,
                (SELECT COUNT(*) FROM pagos) AS total_pagos,
                (
                    (SELECT COUNT(*) FROM pacientes) +
                    (SELECT COUNT(*) FROM medicos) +
                    (SELECT COUNT(*) FROM citas) +
                    (SELECT COUNT(*) FROM pagos)
                ) AS total_registros
            """
        )
    except Exception as error:
        raise HTTPException(status_code=500, detail=str(error))


@router.get("/join-general")
def consulta_join_general():
    try:
        return ejecutar_consulta(
            """
            SELECT 
                c.ciudad,
                c.cita_id,
                p.nombre AS paciente,
                m.nombre AS medico,
                m.especialidad,
                c.fecha_cita,
                c.estado,
                pg.monto,
                pg.metodo_pago
            FROM citas c
            JOIN pacientes p
                ON c.ciudad = p.ciudad
               AND c.paciente_id = p.paciente_id
            JOIN medicos m
                ON c.ciudad = m.ciudad
               AND c.medico_id = m.medico_id
            JOIN pagos pg
                ON c.ciudad = pg.ciudad
               AND c.cita_id = pg.cita_id
            ORDER BY c.ciudad, c.cita_id
            LIMIT 100
            """
        )
    except Exception as error:
        raise HTTPException(status_code=500, detail=str(error))


@router.get("/shards")
def consultar_shards():
    try:
        return ejecutar_consulta(
            """
            SELECT 
                s.logicalrelid AS tabla,
                s.shardid,
                p.nodename,
                p.nodeport
            FROM pg_dist_shard s
            JOIN pg_dist_shard_placement p
                ON s.shardid = p.shardid
            ORDER BY s.logicalrelid, s.shardid, p.nodename
            """
        )
    except Exception as error:
        raise HTTPException(status_code=500, detail=str(error))


@router.get("/replicas")
def consultar_replicas():
    try:
        return ejecutar_consulta(
            """
            SELECT 
                s.logicalrelid AS tabla,
                s.shardid,
                COUNT(p.placementid) AS copias
            FROM pg_dist_shard s
            JOIN pg_dist_shard_placement p
                ON s.shardid = p.shardid
            GROUP BY s.logicalrelid, s.shardid
            ORDER BY s.logicalrelid, s.shardid
            """
        )
    except Exception as error:
        raise HTTPException(status_code=500, detail=str(error))