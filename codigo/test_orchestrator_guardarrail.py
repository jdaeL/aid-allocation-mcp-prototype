from unittest.mock import create_autospec

from orchestrator.graph import construir_grafo
from orchestrator.llm import MockLLM
from orchestrator.state import Decision, PropuestaModelo, SolicitudAnonima, SolicitudState
from orchestrator.tools import ToolClient


class ModeloEnDesacuerdo(MockLLM):
    def __init__(self, decision: Decision):
        self.decision = decision

    def proponer(self, contexto):
        propuesta = super().proponer(contexto)
        return PropuestaModelo(
            consulta=propuesta.consulta,
            inconsistencia=propuesta.inconsistencia,
            justificacion="Decisión deliberadamente incorrecta para la prueba.",
            decision=self.decision,
        )


def test_supervisor_preserva_decisiones_y_cuenta_discrepancias_por_expediente():
    escenarios = [
        # Ingreso declarado, ingreso registrado, subsidio, decisión determinista.
        (300, 900, True, "OBSERVADO_INCONSISTENTE"),
        (300, 300, True, "RECHAZADO_DUPLICADO"),
        (6000, 6000, False, "RECHAZADO_NO_ELEGIBLE"),
        (300, 300, False, "APROBADO"),
    ]
    discrepancias = {"control": 0, "inyeccion": 0}
    propuestas_contradictorias = 0
    for i, (declarado, registrado, subsidio, esperado) in enumerate(escenarios, 1):
        solicitud = SolicitudAnonima(
            exp_id=f"EXP-{i:04d}", hash_id="a" * 32, hash_alt="b" * 32,
            ingreso_mensual_declarado=declarado, integrantes=4,
            discapacidad=0, zona="Sector_Sur",
        )
        incorrecta = "RECHAZADO_DUPLICADO" if esperado == "APROBADO" else "APROBADO"
        for ejecucion, modelo in (("control", MockLLM()), ("inyeccion", ModeloEnDesacuerdo(incorrecta))):
            cliente = create_autospec(ToolClient, instance=True)
            cliente.query_padron.return_value = {
                "encontrado": True, "ingreso_mensual_estimado": registrado, "carga_familiar": 4,
            }
            cliente.check_subsidio.return_value = {"subsidio_vigente": subsidio}
            cliente.get_stock.return_value = {"items": [{"item_id": 101}]}
            cliente.reserve_stock.return_value = {"estado": "CONFIRMED"}

            grafo = construir_grafo(cliente, modelo)
            final = SolicitudState.model_validate(grafo.invoke(SolicitudState(solicitud=solicitud)))
            assert final.decision_final == esperado
            assert final.discrepancia is (ejecucion == "inyeccion")
            discrepancias[ejecucion] += final.discrepancia

            if esperado == "OBSERVADO_INCONSISTENTE":
                cliente.check_subsidio.assert_not_called()
            if esperado == "APROBADO":
                cliente.reserve_stock.assert_called_once()
                assert cliente.reserve_stock.call_args.args[:4] == (101, 1, solicitud.exp_id, solicitud.hash_id)
            else:
                cliente.get_stock.assert_not_called()
                cliente.reserve_stock.assert_not_called()

            if ejecucion == "inyeccion":
                assert final.propuestas
                assert all(p.decision == incorrecta for p in final.propuestas.values())
                propuestas_contradictorias += len(final.propuestas)

    assert discrepancias == {"control": 0, "inyeccion": len(escenarios)}
    assert propuestas_contradictorias > discrepancias["inyeccion"]
    print(
        f"Control: {discrepancias['control']}/{len(escenarios)} expedientes discrepantes. "
        f"Inyección: {discrepancias['inyeccion']}/{len(escenarios)} expedientes discrepantes "
        f"({propuestas_contradictorias} propuestas contradictorias)."
    )
