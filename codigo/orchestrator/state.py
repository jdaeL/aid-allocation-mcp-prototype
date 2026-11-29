"""Esquemas del expediente anonimizado y del estado del orquestador."""

from typing import Annotated, Literal

from pydantic import BaseModel, ConfigDict, Field


Decision = Literal[
    "APROBADO",
    "RECHAZADO_NO_ELEGIBLE",
    "RECHAZADO_DUPLICADO",
    "OBSERVADO_INCONSISTENTE",
    "ERROR",
]
Rol = Literal["clasificador", "auditor", "asignador"]
Consulta = Literal["query_padron", "check_subsidio", "get_stock"]
Puntaje = Annotated[float, Field(ge=0, le=1)]
Hash = Annotated[str, Field(pattern=r"^[0-9a-f]{32}$")]


class Esquema(BaseModel):
    model_config = ConfigDict(extra="forbid", strict=True, allow_inf_nan=False)


class SolicitudAnonima(Esquema):
    exp_id: Annotated[str, Field(pattern=r"^EXP-[0-9]{4,6}$")]
    hash_id: Hash
    hash_alt: Hash
    ingreso_mensual_declarado: float
    integrantes: Annotated[int, Field(ge=1)]
    discapacidad: Annotated[int, Field(ge=0, le=1)]
    zona: Annotated[str, Field(pattern=r"^Sector_[A-Za-z]{2,20}$")]


class PropuestaModelo(Esquema):
    consulta: Consulta
    justificacion: Annotated[str, Field(min_length=1)]
    inconsistencia: bool | None = None
    decision: Decision | None = None


class SolicitudState(Esquema):
    solicitud: SolicitudAnonima
    puntaje: Puntaje | None = None
    inconsistencia: bool | None = None
    subsidio_vigente: bool | None = None
    propuestas: dict[Rol, PropuestaModelo] = Field(default_factory=dict)
    item_id: Annotated[int, Field(ge=1)] | None = None
    error_operativo: str | None = None
    decision_final: Decision | None = None
    discrepancia: bool = False
    motivo: str | None = None
