---
title: "El curso de especialización"
weight: 7
bookToc: true
---

# El curso de especialización en Ciberseguridad en entornos de las tecnologías de la información

El [Real Decreto 479/2020, de 7 de abril](https://www.boe.es/boe/dias/2020/05/13/pdfs/BOE-A-2020-4963.pdf), establece este curso de especialización de **grado superior** (43 ECTS). En la Comunitat Valenciana su currículo está en el **Decreto 95/2026, de 19 de junio**, y se imparte en **720 horas**. Pueden acceder quienes tengan el título de Técnico Superior en **Administración de Sistemas Informáticos en Red**, **Desarrollo de Aplicaciones Multiplataforma**, **Desarrollo de Aplicaciones Web**, **Sistemas de Telecomunicaciones e Informáticos** o **Mantenimiento Electrónico**.

## Los seis módulos

| Código | Módulo | Horas (CV) | ECTS | Especialidad del profesorado |
|---|---|--:|--:|---|
| 5021 | Incidentes de ciberseguridad | 120 | 9 | Informática; Sistemas Electrónicos; Sistemas Electrotécnicos y Automáticos |
| 5022 | Bastionado de redes y sistemas | 210 | 10 | Sistemas y Aplicaciones Informáticas; Equipos Electrónicos |
| 5023 | Puesta en producción segura | 120 | 7 | Sistemas y Aplicaciones Informáticas |
| 5024 | Análisis forense informático | 120 | 7 | Sistemas y Aplicaciones Informáticas |
| 5025 | Hacking ético | 120 | 7 | Informática; Sistemas Electrónicos; Sistemas Electrotécnicos y Automáticos |
| 5026 | **Normativa de ciberseguridad** | 30 | 3 | Informática; Sistemas Electrónicos; Sistemas Electrotécnicos y Automáticos |

## Cómo encajan

```mermaid
flowchart LR
    N[5026 Normativa<br/>qué obliga la ley<br/>y quién responde] --> I[5021 Incidentes<br/>notificar a la AEPD<br/>y a los CERT]
    N --> B[5022 Bastionado<br/>medidas del ENS<br/>e ISO 27001]
    N --> H[5025 Hacking ético<br/>límites legales<br/>y autorización]
    N --> F[5024 Forense<br/>validez de las<br/>evidencias]
    N --> P[5023 Producción segura<br/>privacidad desde<br/>el diseño y CRA]
```

**Normativa** es el módulo que explica **por qué** se hacen muchas de las cosas del resto del curso: por qué hay que notificar una brecha en 72 horas, por qué una auditoría de *hacking* necesita un contrato firmado, por qué una evidencia mal custodiada no sirve en un juicio o por qué el software debe proteger los datos por defecto.

| Lo que haces aquí | Dónde se aplica |
|---|---|
| Responsable de cumplimiento y cultura ética (UD01) | Incidentes: política de seguridad y concienciación |
| Análisis de riesgos con ISO 31000 (UD02) | Incidentes: peligrosidad e impacto; Bastionado: priorizar medidas |
| Delitos informáticos y responsabilidad de la empresa (UD03) | Hacking ético: autorización por escrito; Forense: denuncia y cadena de custodia |
| Privacidad desde el diseño, EIPD y brechas (UD04) | Producción segura: requisitos de privacidad; Incidentes: notificación a la AEPD |
| ENS, NIS2 e ISO 27001 (UD05) | Bastionado: medidas técnicas; Incidentes: notificación a INCIBE-CERT y CCN-CERT |

## Qué traes de ASIR

Si vienes de ASIR, ya has visto la base del marco legal en [Seguridad y Alta Disponibilidad](https://lorenalresusta.github.io/Seguridad-y-Alta-Disponibilidad/). Aquí lo conviertes en un sistema de cumplimiento completo:

| En SAD | Aquí lo amplías |
|---|---|
| [Riesgos y marco legal (UD01)](https://lorenalresusta.github.io/Seguridad-y-Alta-Disponibilidad/ud01/) | Análisis de riesgos con ISO 31000 (UD02), RGPD a fondo (UD04) y ENS y NIS2 (UD05) |

Y si cursas a la vez [Incidentes de ciberseguridad](https://lorenalresusta.github.io/Incidentes-Seguridad/), su [UD05 de notificación](https://lorenalresusta.github.io/Incidentes-Seguridad/ud05-notificacion/ud05-teoria/) es la aplicación práctica de las obligaciones que aquí estudias.

Al final de cada página, el bloque **Conecta con otras asignaturas** te lleva a lo mismo en su versión más básica y en la más avanzada.
