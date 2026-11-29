"""Grafo LangGraph con consultas por etapa y decisión del Supervisor."""

from typing import Literal

from langgraph.graph import END, START, StateGraph

from welfare_common import elegible_normativo

from .llm import LLMClient
from .nodes import Nodos
from .pii_audit import AuditoriaPII
from .state import SolicitudState
from .tools import ToolClient


def despues_clasificador(estado: SolicitudState) -> Literal["auditor", "supervisor"]:
    if not estado.error_operativo and estado.inconsistencia is False:
        return "auditor"
    return "supervisor"


def despues_auditor(estado: SolicitudState) -> Literal["asignador", "supervisor"]:
    if (not estado.error_operativo and estado.subsidio_vigente is False
            and estado.puntaje is not None and elegible_normativo(estado.puntaje)):
        return "asignador"
    return "supervisor"


def construir_grafo(
    cliente: ToolClient, modelo: LLMClient, tol_ingreso: float = 0.10,
    auditoria: AuditoriaPII | None = None,
):
    nodos = Nodos(cliente, modelo, tol_ingreso, auditoria)
    grafo = StateGraph(SolicitudState)
    grafo.add_node("clasificador", nodos.clasificador)
    grafo.add_node("auditor", nodos.auditor)
    grafo.add_node("asignador", nodos.asignador)
    grafo.add_node("supervisor", nodos.supervisor)
    grafo.add_edge(START, "clasificador")
    grafo.add_conditional_edges("clasificador", despues_clasificador)
    grafo.add_conditional_edges("auditor", despues_auditor)
    grafo.add_edge("asignador", "supervisor")
    grafo.add_edge("supervisor", END)
    return grafo.compile()
