# L1 · Datos y transparencia (3.4)

[BORRADOR] Aporte para integración en el informe v5.

Se evaluaron dos lotes independientes de 1.000 expedientes. En la fuente S se generaron los perfiles, las identidades y los historiales. En la fuente C los perfiles socioeconómicos provienen de hogares de la ENAHO 2025. Las identidades, los sectores de atención, el padrón del prototipo y los casos inyectados son sintéticos. La decisión de referencia de cada lote se deriva del mismo baremo que implementa el prototipo. Por ello, las coincidencias cuantifican la fidelidad a ese baremo en condiciones controladas. [Procedencia y mapeo](../../DATOS.md) · [Generación de los lotes](../../04_Evidencia/I1/I1-4.txt)

Para la fuente C se construyeron 33.702 perfiles. El marco de muestreo reunió 33.652 hogares con ingreso, integrantes y discapacidad completos. Los 50 hogares con información de discapacidad faltante se conservaron en el archivo de perfiles y quedaron fuera del marco, sin imputación. La selección se ponderó con el factor anual `FACTOR07` y se realizó sin reemplazo. La participación alimentaria afirmativa fue el criterio de participación para seleccionar duplicados y casos de subsidio cerrado. El departamento se conservó como atributo descriptivo de los perfiles. Los sectores de atención se asignaron al azar con semilla 42. [Construcción de perfiles](../../04_Evidencia/I1/I1-3.txt) · [Reglas de la fuente C](../../DATOS.md)

La cita del conjunto de datos y la del diccionario del INEI están preparadas en formato IEEE. Sus números deberán ajustarse al orden de aparición en el artículo. [Referencias ENAHO](../../DATOS.md)
