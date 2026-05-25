from fastapi import FastAPI
from app.routers import sistema, pacientes, medicos, citas, pagos, consultas


app = FastAPI(
    title="API Clínica Médica con Citus",
    description="Backend en Python conectado al nodo coordinator de PostgreSQL distribuido con Citus",
    version="1.0.0"
)


app.include_router(sistema.router)
app.include_router(pacientes.router)
app.include_router(medicos.router)
app.include_router(citas.router)
app.include_router(pagos.router)
app.include_router(consultas.router)