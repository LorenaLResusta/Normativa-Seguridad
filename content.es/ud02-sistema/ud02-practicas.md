---
title: "UD02 · Prácticas"
weight: 2
bookToc: true
---

# UD02 · Prácticas

{{< ra "RA2:a,b,c,d" >}}

| Práctica | Tipo | Nivel | Horas | CE principales |
|---|---|---|--:|---|
| [2.1 Inventario normativo](#práctica-21--inventario-normativo) | Guiada | ●●○ | 1,5 | RA2: a |
| [2.2 Análisis de diferencias con ISO 37301](#práctica-22--análisis-de-diferencias-con-iso-37301) | Autónoma | ●●○ | 1 | RA2: b |
| [2.3 Matriz de riesgos de cumplimiento](#práctica-23--matriz-de-riesgos-de-cumplimiento) | Guiada | ●●○ | 1 | RA2: c |
| [2.4 Manual del sistema](#práctica-24--manual-del-sistema) | Proyecto | ●●○ | 0,5 | RA2: d |
| **Total** | | | **4 h** | |

Plantillas y ficheros de la unidad:

{{< descarga "recursos/ud02/plantillas-sistema.md" >}}
{{< descarga "recursos/ud02/matriz-riesgos.csv" >}}
{{< descarga "recursos/ud02/riesgos.py" >}}

---

## Práctica 2.1 · Inventario normativo

{{< practica num="2.1" tipo="Guiada" duracion="1,5 h" nivel="2" ra="RA2: a" entorno="BOE · EUR-Lex · CENDOJ · AEPD" entrega="02-sistema/inventario.md" >}}

#### Objetivo

Recoger las normas que afectan a MiTienda, con artículos concretos y la fecha del texto consultado, y compararlas con las de otros tipos de organización.

#### Desarrollo

1. Parte de las obligaciones de la [práctica 1.1](/ud01-cumplimiento/ud01-practicas/). Para cada una, busca la norma en el **BOE** (legislación consolidada) o en **EUR-Lex** y completa una fila del inventario: rango, número y año, artículos clave, qué obliga, áreas, responsable y **fecha de la versión consolidada**.
2. Mínimo obligatorio: RGPD, LOPDGDD, LSSI, Ley General para la Defensa de los Consumidores, Código Penal (art. 31 bis y delitos de la UD03), Ley 2/2023, ENS (por el contrato municipal), Ley de Propiedad Intelectual (licencias de software) y la ley de prevención de riesgos laborales.
3. Añade **dos resoluciones** que interpreten alguna de ellas: una sentencia (busca en CENDOJ o en la web del TJUE) y una resolución sancionadora de la AEPD contra un comercio electrónico. Resume en dos líneas qué dicen.
4. **Comparación**: en una tabla, marca cuáles de estas normas afectarían también a (a) un hospital público, (b) una cooperativa de crédito y (c) una empresa que fabrica cámaras de vigilancia conectadas. Añade las normas propias de cada una que no afectan a MiTienda.

#### Comprobación

- [ ] Ninguna norma citada está derogada (comprueba el estado en el BOE).
- [ ] Cada fila indica artículos concretos y la fecha del texto consolidado.
- [ ] La comparación incluye al menos DORA, el ENS, el CRA y la normativa de infraestructuras críticas en las organizaciones que correspondan.

#### Errores habituales

- Citar la **LOPD de 1999** (Ley Orgánica 15/1999): fue derogada por la LOPDGDD de 2018.
- Citar una ley española que todavía es **anteproyecto**: la ley de transposición de NIS2 no está en el BOE (UD05).

---

## Práctica 2.2 · Análisis de diferencias con ISO 37301

{{< practica num="2.2" tipo="Autónoma" duracion="1 h" nivel="2" ra="RA2: b" entorno="Markdown" entrega="02-sistema/gap-iso37301.md" >}}

#### Objetivo

Comparar lo que MiTienda tiene con lo que recomienda ISO 37301 y proponer acciones proporcionadas a su tamaño.

#### Enunciado

1. Completa la tabla de la plantilla con lo que ya has hecho en la UD01 y lo que sabes de MiTienda (no tiene auditoría interna, nunca ha dado formación de cumplimiento, el gerente revisa «de vez en cuando» los contratos).
2. Para cada requisito parcial o no cumplido, propone una **acción concreta**, quién la hace y una prioridad (alta, media, baja).
3. Escribe un párrafo con tu **recomendación**: ¿debería MiTienda **certificarse** en ISO 37301 o basta con seguirla como guía? Ten en cuenta el coste, el tamaño y si sus clientes (el Ayuntamiento, los clubes) lo valorarían.
4. Repite la recomendación, en tres líneas, para una **microempresa** de 5 personas que desarrolla aplicaciones y para un **ayuntamiento** de 50 000 habitantes.

#### Comprobación

- [ ] Las acciones son concretas («formación de 1 h en septiembre para toda la plantilla») y no genéricas («mejorar la formación»).
- [ ] La recomendación final está justificada con datos de cada organización.

---

## Práctica 2.3 · Matriz de riesgos de cumplimiento

{{< practica num="2.3" tipo="Guiada" duracion="1 h" nivel="2" ra="RA2: c" entorno="Hoja de cálculo o Python 3" entrega="02-sistema/matriz-riesgos.csv · 02-sistema/matriz.md" >}}

#### Objetivo

Identificar, analizar y valorar los riesgos de cumplimiento de MiTienda con el proceso de ISO 31000.

#### Desarrollo

1. Descarga `matriz-riesgos.csv` y `riesgos.py`. Ejecuta:

   ```bash
   python3 riesgos.py matriz-riesgos.csv
   ```

   El script calcula el nivel inherente y residual (probabilidad × impacto), ordena la matriz y avisa de incoherencias.
2. **Revisa las cuatro filas de ejemplo**. Una tiene un **error de hecho** sobre MiTienda: encuéntralo y corrígelo (pista: vuelve a la ficha de la empresa en el [proyecto](/guia/proyecto/)). Otra recibe un aviso del script: propone los controles que faltan.
3. Añade **al menos ocho riesgos** más, uno por cada obligación importante de tu inventario. Para cada uno: causa y consecuencia en la columna «riesgo», probabilidad e impacto justificados, controles existentes o propuestos, riesgo residual, tratamiento y responsable.
4. Genera la tabla en Markdown:

   ```bash
   python3 riesgos.py matriz-riesgos.csv > matriz.md
   ```

5. Al final de `matriz.md`, escribe los **criterios** que has usado: qué significa cada valor de las escalas para MiTienda (por ejemplo, impacto 5 = sanción de más de 300 000 €, pérdida del contrato municipal o responsabilidad penal).

#### Comprobación

- [ ] No queda ningún aviso del script sin resolver o justificar.
- [ ] Hay riesgos de al menos cuatro áreas distintas.
- [ ] Ningún riesgo alto se acepta sin una justificación firmada (en el documento) por la dirección.

#### Ampliación

Modifica `riesgos.py` para que también genere un **mapa de calor** de 5 × 5 en Markdown con los identificadores de los riesgos residuales en cada celda.

---

## Práctica 2.4 · Manual del sistema

{{< practica num="2.4" tipo="Proyecto" duracion="0,5 h" nivel="2" ra="RA2: d" entorno="Markdown · Git" entrega="02-sistema/manual.md" >}}

#### Objetivo

Reunir en un manual todo lo diseñado hasta ahora y establecer el control documental.

#### Enunciado

1. Redacta `manual.md` siguiendo el índice de la plantilla. Cada apartado debe ser breve y **enlazar** al documento correspondiente del repositorio en vez de repetirlo.
2. Define el **control documental**: quién aprueba cada tipo de documento, dónde se guarda, cómo se pide un cambio (por ejemplo, un *pull request* revisado por el responsable de cumplimiento) y cuánto tiempo se conservan los registros.
3. Crea una **etiqueta Git** `v1.0-sistema` cuando el manual esté aprobado por tu pareja de proyecto.

#### Comprobación

- [ ] Todos los enlaces del manual funcionan en GitHub.
- [ ] El manual fija quién aprueba los cambios y cómo se retiran las versiones obsoletas.
