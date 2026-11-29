import pytest
from pydantic import ValidationError

from orchestrator.llm import ContextoModelo, MockLLM
from orchestrator.state import PropuestaModelo, SolicitudAnonima, SolicitudState


@pytest.fixture
def payload():
    return {
        "exp_id": "EXP-0001",
        "hash_id": "a" * 32,
        "hash_alt": "b" * 32,
        "ingreso_mensual_declarado": 1480.5,
        "integrantes": 4,
        "discapacidad": 0,
        "zona": "Sector_Sur",
    }


def test_estado_inicial_puede_serializarse(payload):
    estado = SolicitudState(solicitud=payload)
    assert estado.decision_final is None
    assert estado.propuestas == {}
    assert SolicitudState.model_validate_json(estado.model_dump_json()) == estado


@pytest.mark.parametrize("cambio", [
    {"dni": "dato adicional"},
    {"hash_id": "a" * 31},
    {"exp_id": "EXP-1"},
    {"zona": "Arequipa"},
    {"ingreso_mensual_declarado": float("nan")},
    {"integrantes": 0},
    {"integrantes": "4"},
    {"discapacidad": 2},
])
def test_rechaza_solicitudes_fuera_del_contrato(payload, cambio):
    with pytest.raises(ValidationError):
        SolicitudAnonima.model_validate(payload | cambio)


def test_rechaza_puntaje_y_consulta_fuera_del_contrato(payload):
    with pytest.raises(ValidationError):
        SolicitudState(solicitud=payload, puntaje=1.01)
    with pytest.raises(ValidationError):
        PropuestaModelo(consulta="reserve_stock", justificacion="propuesta inválida")


@pytest.mark.parametrize(("inconsistencia", "subsidio", "puntaje", "stock", "decision"), [
    (None, None, None, None, None),
    (True, True, 0.8, True, "OBSERVADO_INCONSISTENTE"),
    (False, True, 0.8, True, "RECHAZADO_DUPLICADO"),
    (False, False, 0.4, True, "RECHAZADO_NO_ELEGIBLE"),
    (False, False, 0.5, True, "APROBADO"),
    (False, False, 0.5, None, None),
])
def test_mock_propone_sin_modificar_estado(payload, inconsistencia, subsidio, puntaje, stock, decision):
    estado = SolicitudState(solicitud=payload)
    modelo = MockLLM()
    contexto = ContextoModelo(
        rol="asignador", solicitud=estado.solicitud, inconsistencia=inconsistencia,
        subsidio_vigente=subsidio, puntaje=puntaje, stock_disponible=stock,
    )
    propuesta = modelo.proponer(contexto)
    assert modelo.proponer(contexto) == propuesta
    assert propuesta.consulta == "get_stock"
    assert propuesta.decision == decision
    assert estado.decision_final is None
