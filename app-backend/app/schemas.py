from pydantic import BaseModel, Field


class PacienteEntrada(BaseModel):
    ciudad: str = Field(..., example="Loja")
    paciente_id: int = Field(..., example=900001)
    nombre: str = Field(..., example="Paciente Backend")
    cedula: int = Field(..., example=1190000001)
    telefono: int | None = Field(None, example=999000001)


class CitaEntrada(BaseModel):
    ciudad: str = Field(..., example="Loja")
    cita_id: int = Field(..., example=900001)
    paciente_id: int = Field(..., example=900001)
    medico_id: int = Field(..., example=2)
    fecha_cita: str = Field(..., example="2025-05-24 10:00:00")
    estado: str = Field(..., example="Pendiente")


class PagoEntrada(BaseModel):
    ciudad: str = Field(..., example="Loja")
    pago_id: int = Field(..., example=900001)
    cita_id: int = Field(..., example=900001)
    monto: float = Field(..., example=35.50)
    metodo_pago: str = Field(..., example="Efectivo")
    fecha_pago: str = Field(..., example="2025-05-24 10:30:00")