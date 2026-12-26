---
title: "Normativa de ciberseguridad"
weight: 1
bookToc: true
---

# Normativa de ciberseguridad

Apuntes y prácticas del módulo **5026 · Normativa de ciberseguridad**, del curso de especialización de FP de grado superior en **Ciberseguridad en entornos de las tecnologías de la información** ([Real Decreto 479/2020](https://www.boe.es/boe/dias/2020/05/13/pdfs/BOE-A-2020-4963.pdf); currículo de la Comunitat Valenciana en el Decreto 95/2026). Curso **2026/27**.

Un cortafuegos bien configurado no sirve de mucho si la empresa no sabe **qué leyes debe cumplir**, quién responde cuando algo falla o qué hace con los datos de sus clientes. En este módulo aprendes a **cumplir la norma de forma organizada** (lo que las empresas llaman *compliance*): el buen gobierno y el responsable de cumplimiento, el diseño de un sistema de cumplimiento con análisis de riesgos, la **responsabilidad penal** de las empresas, la **protección de datos personales** y la **normativa de ciberseguridad** (ENS, NIS2, ISO 27001…), que cambia cada año y hay que vigilar.

| Característica | Valor |
|---|---|
| **Duración** | **30 horas** (1 h semanal; 3 ECTS) · ≈ 10 h de teoría y 20 h de prácticas |
| **Resultados de aprendizaje** | 5 (RA1 a RA5). Consulta la [guía](/guia/ra-ce/) |
| **Profesorado** | Especialidad de **Informática** |
| **Herramientas** | Markdown y Mermaid · hoja de cálculo · Python 3 · Docker (Nextcloud) · BOE y EUR-Lex · herramientas de la AEPD y del CCN |
| **Proyecto común** | [El sistema de cumplimiento de MiTienda](/guia/proyecto/) |

> [!WARNING]
> Estos apuntes explican la normativa con **fines docentes**. No son asesoramiento jurídico: las leyes cambian y cada caso tiene matices. Ante una situación real, lee siempre el **texto consolidado** en el [BOE](https://www.boe.es/) o en [EUR-Lex](https://eur-lex.europa.eu/) y consulta a un profesional del Derecho. Última revisión del contenido: **diciembre de 2026**.

## El hilo del módulo

```mermaid
flowchart LR
    A[Cumplir<br/>buen gobierno y<br/>compliance · UD01] --> B[Diseñar<br/>normas, ISO 37301<br/>y riesgos · UD02]
    B --> C[Prevenir delitos<br/>compliance penal<br/>y antisoborno · UD03]
    B --> D[Proteger datos<br/>RGPD, LOPDGDD,<br/>EIPD y DPD · UD04]
    C --> E[Vigilar y adaptar<br/>ENS, NIS2, ISO 27001<br/>y nuevas normas · UD05]
    D --> E
    E -. revisión anual .-> B
```

{{< sabias titulo="La palabra «compliance» viene de un escándalo de sobornos" fuente="Wikipedia · Foreign Corrupt Practices Act" url="https://en.wikipedia.org/wiki/Foreign_Corrupt_Practices_Act" >}}
A mediados de los años 70, las investigaciones del caso **Watergate** destaparon que cientos de empresas estadounidenses pagaban sobornos a gobiernos extranjeros; el más sonado fue el de **Lockheed**, que llegó a salpicar a gobiernos de Japón, Países Bajos e Italia. La respuesta fue la ley **FCPA** de 1977, que obligó a las empresas a llevar controles internos para prevenir la corrupción. De ahí nació la función de *compliance*: alguien dentro de la empresa cuyo trabajo es asegurar que se cumple la ley **antes** de que llegue el problema. En España, la idea se generalizó a partir de **2010**, cuando el Código Penal empezó a castigar también a las empresas.
{{< /sabias >}}

## Unidades didácticas

<div class="sad-cards">
  <div class="sad-card"><span class="sad-card-ra">RA1 · 5 h</span><h3>UD01 · Cumplimiento normativo y buen gobierno</h3><p>Qué es el compliance, buen gobierno y ética, políticas y cultura de cumplimiento, el responsable de cumplimiento y la relación con terceros.</p><div class="sad-card-links"><a href="ud01-cumplimiento/ud01-teoria/">Teoría</a> · <a href="ud01-cumplimiento/ud01-practicas/">Prácticas</a> · <a href="ud01-cumplimiento/ud01-juego/">Juego</a></div></div>
  <div class="sad-card"><span class="sad-card-ra">RA2 · 6 h</span><h3>UD02 · Diseño del sistema de cumplimiento</h3><p>Inventario de normas por tipo de organización, ISO 37301 (antes ISO 19600), análisis de riesgos con ISO 31000 y documentación del sistema.</p><div class="sad-card-links"><a href="ud02-sistema/ud02-teoria/">Teoría</a> · <a href="ud02-sistema/ud02-practicas/">Prácticas</a> · <a href="ud02-sistema/ud02-juego/">Juego</a></div></div>
  <div class="sad-card"><span class="sad-card-ra">RA3 · 6 h</span><h3>UD03 · Responsabilidad penal y antisoborno</h3><p>Artículo 31 bis del Código Penal, delitos informáticos de la empresa, modelo de prevención con UNE 19601, canal de denuncias e ISO 37001.</p><div class="sad-card-links"><a href="ud03-penal/ud03-teoria/">Teoría</a> · <a href="ud03-penal/ud03-practicas/">Prácticas</a> · <a href="ud03-penal/ud03-juego/">Juego</a></div></div>
  <div class="sad-card"><span class="sad-card-ra">RA4 · 8 h</span><h3>UD04 · Protección de datos personales</h3><p>RGPD y LOPDGDD, principios, privacidad desde el diseño y por defecto, registro de actividades, análisis de riesgos, EIPD y delegado de protección de datos.</p><div class="sad-card-links"><a href="ud04-datos/ud04-teoria/">Teoría</a> · <a href="ud04-datos/ud04-practicas/">Prácticas</a> · <a href="ud04-datos/ud04-juego/">Juego</a></div></div>
  <div class="sad-card"><span class="sad-card-ra">RA5 · 5 h</span><h3>UD05 · Normativa de ciberseguridad y vigilancia</h3><p>ENS, NIS y NIS2, infraestructuras críticas, ISO 27001 e ISO 22301, CRA y DORA, plan de revisiones, vigilancia del BOE y controles de cumplimiento.</p><div class="sad-card-links"><a href="ud05-ciberseguridad/ud05-teoria/">Teoría</a> · <a href="ud05-ciberseguridad/ud05-practicas/">Prácticas</a> · <a href="ud05-ciberseguridad/ud05-juego/">Juego</a></div></div>
</div>

## Tu progreso

Cada unidad tiene un **juego** con tres retos: quiz, parejas y caza de errores. Complétalos para ganar su medalla y subir de nivel. Las marcas se guardan solo en este navegador.

{{< progreso >}}

## Relación entre unidades y resultados de aprendizaje

| Unidad | RA1 | RA2 | RA3 | RA4 | RA5 | Horas |
|---|:-:|:-:|:-:|:-:|:-:|--:|
| UD01 Cumplimiento normativo y buen gobierno | ● | | | | | 5 |
| UD02 Diseño del sistema de cumplimiento | ○ | ● | | | | 6 |
| UD03 Responsabilidad penal y antisoborno | | ○ | ● | | | 6 |
| UD04 Protección de datos personales | | ○ | | ● | | 8 |
| UD05 Normativa de ciberseguridad y vigilancia | | ○ | | | ● | 5 |
| **Total** | | | | | | **30** |

● contribución principal · ○ contribución secundaria. El detalle por criterio está en [Resultados de aprendizaje y criterios de evaluación](/guia/ra-ce/).
