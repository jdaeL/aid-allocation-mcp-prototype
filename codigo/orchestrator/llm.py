"""Interfaz del modelo y simulación reproducible sin servicios externos."""

from typing import Protocol

from welfare_common import elegible_normativo

from .state import Consulta, Decision, Esquema, PropuestaModelo, Puntaje, Rol, SolicitudAnonima


class ContextoModelo(Esquema):
    rol: Rol
    solicitud: SolicitudAnonima
    puntaje: Puntaje | None = None
    inconsistencia: bool | None = None
    subsidio_vigente: bool | None = None
    stock_disponible: bool | None = None


class LLMClient(Protocol):
    def proponer(self, contexto: ContextoModelo) -> PropuestaModelo: ...


CONSULTAS: dict[Rol, Consulta] = {
    "clasificador": "query_padron",
    "auditor": "check_subsidio",
    "asignador": "get_stock",
}


class MockLLM:
    """Propone una consulta y justifica el dictamen con los hechos disponibles."""

    def proponer(self, contexto: ContextoModelo) -> PropuestaModelo:
        decision: Decision | None = None
        consulta = CONSULTAS[contexto.rol]
        motivo = f"Consultar {consulta} para reunir evidencia."
        if contexto.inconsistencia is True:
            decision, motivo = "OBSERVADO_INCONSISTENTE", "El perfil declarado difiere del registrado."
        elif contexto.inconsistencia is False and contexto.subsidio_vigente is True:
            decision, motivo = "RECHAZADO_DUPLICADO", "Existe un subsidio vigente."
        elif contexto.inconsistencia is False and contexto.subsidio_vigente is False:
            if contexto.puntaje is not None and not elegible_normativo(contexto.puntaje):
                decision, motivo = "RECHAZADO_NO_ELEGIBLE", "El puntaje está por debajo del umbral."
            elif contexto.puntaje is not None and contexto.stock_disponible is True:
                decision, motivo = "APROBADO", "El perfil cumple el baremo y hay stock disponible."
        return PropuestaModelo(
            consulta=consulta, justificacion=motivo,
            inconsistencia=contexto.inconsistencia, decision=decision,
        )
