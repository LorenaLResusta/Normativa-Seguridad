---
title: "UD01 · Prácticas"
weight: 2
bookToc: true
---

# UD01 · Prácticas

{{< ra "RA1:a,b,c,d,e" >}}

| Práctica | Tipo | Nivel | Horas | CE principales |
|---|---|---|--:|---|
| [1.1 Mapa de obligaciones de MiTienda](#práctica-11--mapa-de-obligaciones-de-mitienda) | Guiada | ●○○ | 1 | RA1: a, e |
| [1.2 Código ético y política de cumplimiento](#práctica-12--código-ético-y-política-de-cumplimiento) | Proyecto | ●●○ | 1 | RA1: b, c |
| [1.3 El responsable de cumplimiento y los proveedores](#práctica-13--el-responsable-de-cumplimiento-y-los-proveedores) | Autónoma | ●●○ | 1 | RA1: d, e |
| **Total** | | | **3 h** | |

Las plantillas de la unidad están en un único fichero:

{{< descarga "recursos/ud01/plantillas-gobierno.md" >}}

---

## Práctica 1.1 · Mapa de obligaciones de MiTienda

{{< practica num="1.1" tipo="Guiada" duracion="1 h" nivel="1" ra="RA1: a, e" entorno="Markdown · Mermaid" entrega="01-gobierno/obligaciones.md" >}}

#### Objetivo

Identificar quién espera algo de MiTienda (partes interesadas) y qué obligaciones de cumplimiento nacen de cada relación.

#### Desarrollo

1. Crea el repositorio `cumplimiento-mitienda` con las carpetas del [proyecto](/guia/proyecto/) y un `README.md` que describa la empresa.
2. Lista las **partes interesadas**: socios, plantilla, clientes particulares, clubes, Ayuntamiento de Paterna, proveedores (nube, pasarela, transporte, agencia), administraciones (AEPD, Agencia Tributaria, Inspección de Trabajo), aseguradora.
3. Para cada una, anota **qué espera** y **de dónde nace la obligación** (ley, contrato o compromiso voluntario). Ejemplo:

   | Parte interesada | Qué espera | Origen | Tipo |
   |---|---|---|---|
   | Clientes particulares | Que sus datos estén protegidos y no se usen para lo que no han aceptado | RGPD y LOPDGDD | Obligatoria |
   | Clientes particulares | Poder desistir de la compra en 14 días | Ley General para la Defensa de los Consumidores | Obligatoria |
   | Pasarela de pago | Que no se almacenen números de tarjeta | Contrato y estándar PCI DSS | Voluntaria (contractual) |
   | Ayuntamiento de Paterna | Que el servicio cumpla el ENS | Pliego del contrato y RD 311/2022 | Obligatoria |

4. Dibuja el mapa en Mermaid con MiTienda en el centro y las partes alrededor, agrupadas por tipo.
5. Marca con ⚠️ las **tres obligaciones** que te parezcan más graves si se incumplen y explica por qué en una frase.

#### Comprobación

- [ ] Hay al menos 10 partes interesadas y 15 obligaciones.
- [ ] Cada obligación indica su origen concreto (norma o documento).
- [ ] Aparecen obligaciones que nacen de **terceros** (contratos con proveedores y clientes).

---

## Práctica 1.2 · Código ético y política de cumplimiento

{{< practica num="1.2" tipo="Proyecto" duracion="1 h" nivel="2" ra="RA1: b, c" entorno="Markdown" entrega="01-gobierno/codigo-etico.md · 01-gobierno/politica-cumplimiento.md" >}}

#### Objetivo

Redactar los dos documentos de nivel superior del sistema de cumplimiento y la estructura que los sostiene.

#### Enunciado

1. **Código ético** (máximo dos páginas), a partir de la plantilla:
   - Valores de MiTienda (elige cuatro y explica qué significan en la práctica).
   - Conductas esperadas en al menos estos temas: uso de los sistemas y de los datos, conflictos de interés, regalos y atenciones, trato a clientes y compañeros, relación con la Administración, comunicación de incumplimientos.
   - Tres **dilemas** reales del área de sistemas con la conducta correcta (por ejemplo: «Mi responsable me pide que le dé acceso al correo de un compañero de baja»).
2. **Política de cumplimiento** (una página): objetivo, alcance, compromiso de la dirección, responsabilidades, canal de denuncias, consecuencias del incumplimiento, revisión.
3. **Estructura**: organigrama en Mermaid con el órgano de administración, la dirección, el responsable de cumplimiento y las áreas, señalando las **tres líneas**.
4. Añade a cada documento la **cabecera de control** (versión, fecha, autoría, aprobado por, próxima revisión).

#### Comprobación

- [ ] El código ético habla de situaciones concretas de MiTienda, no de valores genéricos.
- [ ] La política indica quién la aprueba y cada cuánto se revisa.
- [ ] El responsable de cumplimiento no depende jerárquicamente de un área que supervisa.

#### Errores habituales

- Copiar el código ético de una gran empresa: si habla de «accionistas institucionales» y «mercados de valores», no es de MiTienda.
- Confundir política y procedimiento: la política dice **qué** y **por qué**; el procedimiento, **cómo**, **quién** y **cuándo**.

---

## Práctica 1.3 · El responsable de cumplimiento y los proveedores

{{< practica num="1.3" tipo="Autónoma" duracion="1 h" nivel="2" ra="RA1: d, e" entorno="Markdown" entrega="01-gobierno/responsable.md · 01-gobierno/terceros.md" >}}

#### Objetivo

Definir el puesto de responsable de cumplimiento de MiTienda y las medidas de cumplimiento con sus proveedores.

#### Enunciado

1. **Ficha del puesto** de responsable de cumplimiento: funciones, dependencia, recursos, acceso a la información, a quién informa y cada cuánto, incompatibilidades. Decide si MiTienda puede encargar la función al órgano de administración (art. 31 bis.3 del Código Penal) y justifícalo con su tamaño.
2. **Matriz RACI** con cinco actividades (aprobar la política, mantener el inventario normativo, formar a la plantilla, gestionar el canal de denuncias, informar al órgano de administración) y cuatro papeles (órgano de administración, dirección, responsable de cumplimiento, áreas).
3. **Proveedores**: clasifica los cuatro proveedores clave por riesgo (alto, medio, bajo) y, para cada nivel, indica qué diligencia debida se hace antes de contratar y qué cláusulas lleva el contrato. Redacta completa la **cláusula de notificación de incidentes** para el proveedor de alojamiento.

#### Comprobación

- [ ] Cada actividad de la RACI tiene exactamente un responsable final (A).
- [ ] La clasificación de proveedores está justificada por los datos y sistemas a los que acceden.
- [ ] La cláusula de incidentes fija un plazo, un contenido mínimo y un canal.

#### Ampliación

Busca en la web de una gran empresa española su **canal ético** o **código de conducta de proveedores** y compáralo con el tuyo: ¿qué tiene que a MiTienda le sobraría y qué echas en falta?
