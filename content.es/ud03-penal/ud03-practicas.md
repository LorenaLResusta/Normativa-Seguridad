---
title: "UD03 · Prácticas"
weight: 2
bookToc: true
---

# UD03 · Prácticas

{{< ra "RA3:a,b,c,d" >}}

| Práctica | Tipo | Nivel | Horas | CE principales |
|---|---|---|--:|---|
| [3.1 Mapa de riesgos penales](#práctica-31--mapa-de-riesgos-penales) | Guiada | ●●○ | 1,5 | RA3: a |
| [3.2 Controles y protocolos](#práctica-32--controles-y-protocolos) | Proyecto | ●●○ | 1 | RA3: b |
| [3.3 El canal interno de información](#práctica-33--el-canal-interno-de-información) | Autónoma | ●●○ | 1 | RA3: c |
| [3.4 Política antisoborno](#práctica-34--política-antisoborno) | Autónoma | ●○○ | 0,5 | RA3: d |
| **Total** | | | **4 h** | |

Plantillas de la unidad:

{{< descarga "recursos/ud03/plantillas-penal.md" >}}

---

## Práctica 3.1 · Mapa de riesgos penales

{{< practica num="3.1" tipo="Guiada" duracion="1,5 h" nivel="2" ra="RA3: a" entorno="BOE (Código Penal consolidado) · Markdown" entrega="03-penal/mapa-riesgos-penales.md" >}}

#### Objetivo

Identificar los delitos que podrían atribuirse a MiTienda y en qué actividades podrían cometerse.

#### Desarrollo

1. Abre el **Código Penal consolidado** en el BOE y busca la expresión «persona jurídica»: cada artículo que la menciona para un delito concreto abre una puerta a la responsabilidad de la empresa. Haz la lista completa (unos 30 grupos de delitos).
2. **Descarta** los que no tienen relación con la actividad de MiTienda (por ejemplo, tráfico de órganos o delitos urbanísticos) y escribe por qué en una línea.
3. Para cada delito que queda, describe un **escenario concreto** en MiTienda: quién, en qué área, cómo y por qué beneficiaría a la empresa. Usa la tabla de la teoría como punto de partida, pero no la copies.
4. Valora probabilidad e impacto con los criterios de la [práctica 2.3](/ud02-sistema/ud02-practicas/) y ordena el mapa por nivel.
5. Incluye al menos estos tres escenarios informáticos: un acceso no autorizado a los sistemas de un tercero, un uso masivo de software sin licencia y una filtración de datos de clientes.

#### Comprobación

- [ ] Cada fila cita el artículo del delito y el que lo atribuye a la persona jurídica.
- [ ] Los escenarios suponen un **beneficio** para MiTienda (si no, no se cumple el art. 31 bis).
- [ ] La lista de descartes está justificada.

---

## Práctica 3.2 · Controles y protocolos

{{< practica num="3.2" tipo="Proyecto" duracion="1 h" nivel="2" ra="RA3: b" entorno="Markdown" entrega="03-penal/controles.md" >}}

#### Objetivo

Implantar medidas que eliminen o reduzcan los riesgos penales identificados.

#### Enunciado

1. Para los **cinco riesgos de mayor nivel**, define al menos dos controles cada uno, de tipos distintos. Indica qué **requisito del art. 31 bis.5** cubre cada control y qué **evidencia** genera (sin evidencia, el control no se puede demostrar ante un juez).
2. Redacta completo el **protocolo de acceso a los buzones y equipos de la plantilla**: es el control que evita que el área de sistemas cometa un delito contra la intimidad mientras «investiga». Ten en cuenta el art. 87 de la LOPDGDD (uso de dispositivos digitales en el ámbito laboral).
3. Redacta el **régimen disciplinario** en cinco líneas: qué conductas son faltas leves, graves y muy graves respecto del modelo de prevención.
4. Actualiza la valoración: ¿cuál es el riesgo **residual** de cada uno de los cinco riesgos?

#### Comprobación

- [ ] Los seis requisitos del art. 31 bis.5 quedan cubiertos por al menos un control.
- [ ] El protocolo de acceso a buzones exige autorización, proporcionalidad y registro.

---

## Práctica 3.3 · El canal interno de información

{{< practica num="3.3" tipo="Autónoma" duracion="1 h" nivel="2" ra="RA3: c" entorno="Markdown · Mermaid" entrega="03-penal/canal-interno.md" >}}

#### Objetivo

Diseñar el sistema interno de información de MiTienda conforme a la Ley 2/2023 y a UNE 19601, como pieza del sistema de cumplimiento penal.

#### Enunciado

1. Decide si MiTienda está **obligada** por la Ley 2/2023 y justifica por qué, aun así, le conviene tenerlo (art. 31 bis.5.4.º).
2. Redacta el procedimiento con la estructura de la plantilla y un diagrama de tramitación con los plazos.
3. **Elige la herramienta**: compara tres opciones (un buzón de correo compartido, un formulario en la intranet y un servicio externo especializado) en confidencialidad, anonimato, trazabilidad, coste y cumplimiento. Justifica tu elección.
4. **Caso**: el lunes llega una comunicación anónima que dice que el responsable de sistemas instaló hace meses un programa que copia el correo de la dirección. Describe, día a día, qué hace el responsable del sistema durante las dos primeras semanas.

#### Comprobación

- [ ] Se puede comunicar de forma anónima y el procedimiento explica cómo se protege la identidad.
- [ ] Se respetan los plazos de 7 días y 3 meses.
- [ ] En el caso, quien investiga no es la persona denunciada ni alguien que dependa de ella.

---

## Práctica 3.4 · Política antisoborno

{{< practica num="3.4" tipo="Autónoma" duracion="0,5 h" nivel="1" ra="RA3: d" entorno="Markdown" entrega="03-penal/antisoborno.md" >}}

#### Objetivo

Determinar los principios antisoborno de MiTienda según ISO 37001.

#### Enunciado

1. Redacta la política antisoborno con la estructura de la plantilla (máximo dos páginas).
2. Fija **límites de valor** para regalos y hospitalidad y una regla especial para la relación con el Ayuntamiento de Paterna y para los periodos de licitación.
3. Resuelve estos tres casos según tu política: (a) un proveedor de cajas de cartón envía una cesta de Navidad de 60 € al jefe de almacén; (b) el presidente de un club ofrece a un comercial una entrada para un partido de Champions si le hace un descuento especial; (c) un técnico municipal pide a MiTienda que patrocine el torneo de fútbol de su hijo mientras se renueva el contrato.

#### Comprobación

- [ ] La política distingue soborno público y privado.
- [ ] Los tres casos se resuelven con la política, citando el apartado aplicado.
