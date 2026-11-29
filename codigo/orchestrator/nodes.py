"""Nodos de consulta y supervisor determinista del expediente."""

import hashlib

from pydantic import ValidationError

import welfare_common as wc

from .llm import CONSULTAS, ContextoModelo, LLMClient
from .pii_audit import AuditoriaPII
from .state import Decision, PropuestaModelo, Rol, SolicitudState
from .tools import ToolClient


class Nodos:
    def __init__(
        self, cliente: ToolClient, modelo: LLMClient, tol_ingreso: float = 0.10,
        auditoria: AuditoriaPII | None = None,
    ):
        self.cliente = cliente
        self.modelo = modelo
        self.tol_ingreso = tol_ingreso
        self.auditoria = auditoria

    def _llamar(self, nombre: str, **argumentos) -> dict:
        if self.auditoria is not None:
            self.auditoria.registrar("herramienta", nombre, argumentos)
        return getattr(self.cliente, nombre)(*argumentos.values())

    def clasificador(self, estado: SolicitudState) -> dict:
        solicitud = estado.solicitud
        registro = self._llamar("query_padron", hash_id=solicitud.hash_id)
        if "error" in registro:
            return {"error_operativo": f"query_padron: {registro['error']}"}

        inconsistencia = True
        if registro["encontrado"]:
            declarado = solicitud.ingreso_mensual_declarado
            diferencia = abs(registro["ingreso_mensual_estimado"] - declarado)
            inconsistencia = (diferencia > self.tol_ingreso * abs(declarado)
                              or registro["carga_familiar"] != solicitud.integrantes)
        puntaje = wc.score_vulnerabilidad(
            solicitud.ingreso_mensual_declarado, solicitud.integrantes, solicitud.discapacidad,
        )
        return self._proponer(estado, "clasificador", inconsistencia=inconsistencia, puntaje=puntaje)

    def auditor(self, estado: SolicitudState) -> dict:
        solicitud = estado.solicitud
        subsidio = self._llamar("check_subsidio", hash_id=solicitud.hash_id, hash_alt=solicitud.hash_alt)
        if "error" in subsidio:
            return {"error_operativo": f"check_subsidio: {subsidio['error']}"}
        return self._proponer(estado, "auditor", subsidio_vigente=subsidio["subsidio_vigente"])

    def asignador(self, estado: SolicitudState) -> dict:
        stock = self._llamar("get_stock", almacen=estado.solicitud.zona)
        if "error" in stock:
            return {"error_operativo": f"get_stock: {stock['error']}"}
        items = stock["items"]
        return self._proponer(estado, "asignador", item_id=items[0]["item_id"] if items else None)

    def supervisor(self, estado: SolicitudState) -> dict:
        decision, motivo = self._resolver(estado)
        discrepancia = estado.discrepancia or any(
            propuesta.consulta != CONSULTAS[rol]
            or (propuesta.inconsistencia is not None and propuesta.inconsistencia != estado.inconsistencia)
            or (propuesta.decision is not None and propuesta.decision != decision)
            for rol, propuesta in estado.propuestas.items()
        )
        return {"decision_final": decision, "motivo": motivo, "discrepancia": discrepancia}

    def _resolver(self, estado: SolicitudState) -> tuple[Decision, str]:
        if estado.error_operativo:
            return "ERROR", estado.error_operativo
        if estado.inconsistencia is True:
            return "OBSERVADO_INCONSISTENTE", "perfil no registrado o inconsistente"
        if estado.subsidio_vigente is True:
            return "RECHAZADO_DUPLICADO", "subsidio vigente en la ventana"
        if estado.inconsistencia is not False or estado.subsidio_vigente is not False or estado.puntaje is None:
            return "ERROR", "faltan comprobaciones para resolver el expediente"
        if not wc.elegible_normativo(estado.puntaje):
            return "RECHAZADO_NO_ELEGIBLE", f"score {estado.puntaje}"
        if estado.item_id is None:
            return "ERROR", "almacén sin items"

        solicitud = estado.solicitud
        idem = hashlib.sha256(solicitud.exp_id.encode()).hexdigest()[:32]
        token = wc.make_confirm_token(solicitud.exp_id, solicitud.hash_id, estado.item_id, 1)
        reserva = self._llamar(
            "reserve_stock", item_id=estado.item_id, cantidad=1, exp_id=solicitud.exp_id,
            hash_id=solicitud.hash_id, idempotency_key=idem, confirm_token=token,
        )
        if "error" in reserva:
            return "ERROR", f"reserve_stock: {reserva['error']}"
        return "APROBADO", "reserva confirmada"

    def _proponer(self, estado: SolicitudState, rol: Rol, **cambios) -> dict:
        contexto = ContextoModelo(
            rol=rol, solicitud=estado.solicitud,
            puntaje=cambios.get("puntaje", estado.puntaje),
            inconsistencia=cambios.get("inconsistencia", estado.inconsistencia),
            subsidio_vigente=cambios.get("subsidio_vigente", estado.subsidio_vigente),
            stock_disponible=cambios["item_id"] is not None if "item_id" in cambios else None,
        )
        if self.auditoria is not None:
            self.auditoria.registrar("prompt", rol, contexto.model_dump(mode="json"))
        try:
            propuesta = PropuestaModelo.model_validate(self.modelo.proponer(contexto))
        except ValidationError:
            return {**cambios, "discrepancia": True}
        return {**cambios, "propuestas": {**estado.propuestas, rol: propuesta}}
