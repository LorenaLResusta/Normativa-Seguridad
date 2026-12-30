---
title: "UD05 · Teoría"
weight: 1
bookToc: true
---

# UD05 · Normativa de ciberseguridad y vigilancia normativa

## Resumen del tema

La ciberseguridad tiene su propio cuerpo de normas: el **Esquema Nacional de Seguridad** para el sector público y sus proveedores, las directivas **NIS** y **NIS2** para los sectores esenciales, la normativa de **infraestructuras críticas**, reglamentos europeos recientes como el de **Ciberresiliencia** o **DORA** y normas técnicas como **ISO 27001** e **ISO 22301**. Es un terreno que **cambia cada año**: por eso la segunda mitad de la unidad trata de cómo **vigilar** la normativa, decidir si una norma nueva aplica y convertirla en **controles**.

{{< ra "RA5:a,b,c,d,e" >}}

### Objetivos de aprendizaje

- Situar las principales normas de ciberseguridad nacionales e internacionales y a quién afectan.
- Aplicar el ENS y NIS2 a una organización concreta.
- Establecer un plan de revisiones normativas y consultar las bases de datos jurídicas.
- Analizar si una norma nueva aplica y actualizar el plan.
- Determinar e implantar controles para cumplirla.

> [!IMPORTANT]
> Esta unidad describe la situación a **diciembre de 2026**. Antes de usarla, comprueba en el BOE y en EUR-Lex si algo ha cambiado: precisamente es lo que aprenderás a hacer en la práctica 5.2.

---

## 1. El mapa normativo

| Ámbito | Norma | A quién afecta | Situación (dic. 2026) |
|---|---|---|---|
| **Sector público** | [RD 311/2022](https://www.boe.es/buscar/act.php?id=BOE-A-2022-7191), **Esquema Nacional de Seguridad** (ENS) | Administraciones y **proveedores privados** que les prestan servicios o soluciones TIC | En vigor |
| **Servicios esenciales** | [RDL 12/2018](https://www.boe.es/buscar/act.php?id=BOE-A-2018-12257) y [RD 43/2021](https://www.boe.es/buscar/act.php?id=BOE-A-2021-1192) (transponen **NIS**) | Operadores de servicios esenciales y proveedores de servicios digitales | En vigor hasta que se transponga NIS2 |
| | Directiva (UE) 2022/2555, **NIS2** | Entidades **esenciales** e **importantes** de 18 sectores | Debía transponerse antes del 17/10/2024; en España **sin ley de transposición** (ver apartado 3) |
| **Infraestructuras críticas** | Ley 8/2011 de protección de infraestructuras críticas y RD 704/2011 | Operadores críticos designados | En vigor. La Directiva (UE) 2022/2557 (**CER**) sustituye a la de 2008 |
| **Productos digitales** | Reglamento (UE) 2024/2847, de **Ciberresiliencia** (CRA) | Fabricantes, importadores y distribuidores de productos con elementos digitales | Notificación de vulnerabilidades e incidentes **desde el 11/09/2026**; resto de obligaciones desde el 11/12/2027 |
| **Sector financiero** | Reglamento (UE) 2022/2554, **DORA** | Entidades financieras y sus proveedores TIC críticos | Aplicable desde el 17/01/2025 |
| **Certificación** | Reglamento (UE) 2019/881, **Cybersecurity Act** | ENISA y esquemas europeos de certificación | En vigor |
| **Telecomunicaciones** | Ley 11/2022 General de Telecomunicaciones | Operadores | En vigor |
| **Normas técnicas** (voluntarias) | **ISO/IEC 27001:2022**, ISO/IEC 27002, **ISO 22301:2019** | Cualquier organización que quiera certificarse o seguir buenas prácticas | Vigentes |

> [!TIP]
> El BOE mantiene un código electrónico gratuito, **Derecho de la Ciberseguridad**, con todas estas normas consolidadas y actualizadas. Es el primer sitio donde buscar.

## 2. El Esquema Nacional de Seguridad

El **ENS** (Real Decreto 311/2022) fija la política de seguridad que deben aplicar los sistemas de información del sector público. Se aplica también a los **proveedores del sector privado** que prestan servicios o suministran soluciones a las administraciones: los pliegos de contratación exigen que acrediten el cumplimiento. Es el caso de MiTienda con la tienda del Ayuntamiento.

| Elemento | En qué consiste |
|---|---|
| **Categorización** | Se valora el impacto de un incidente en cinco **dimensiones** (confidencialidad, integridad, trazabilidad, autenticidad y disponibilidad) y el sistema se clasifica en categoría **BÁSICA**, **MEDIA** o **ALTA** |
| **Medidas** (anexo II) | Organizadas en **marco organizativo** (política, normativa, procedimientos), **marco operacional** (planificación, control de acceso, explotación, servicios externos, continuidad, monitorización) y **medidas de protección** (instalaciones, personal, equipos, comunicaciones, soportes, aplicaciones, información, servicios). Cuántas y con qué refuerzos depende de la categoría |
| **Declaración de aplicabilidad** | Documento que lista las medidas que se aplican y justifica las que no |
| **Roles** | Responsable de la información, del servicio, de la **seguridad** y del **sistema**: la persona responsable de la seguridad debe ser distinta de la del sistema |
| **Conformidad** | Categoría BÁSICA: **autoevaluación** y declaración de conformidad. MEDIA y ALTA: **auditoría** al menos cada dos años y **certificación** por una entidad acreditada |
| **Incidentes** | Notificación al **CCN-CERT** (plataforma LUCIA) |
| **Estado de la seguridad** | Las administraciones informan cada año con la herramienta **INES** |

{{< ilustra id="ud05-ens" alt="Cinco dimensiones valoradas en un sistema de ejemplo: confidencialidad media, integridad media, trazabilidad baja, autenticidad media y disponibilidad alta. La categoría del sistema es la de la más alta: ALTA." pie="La más alta manda: con una sola dimensión en alto, el sistema es de categoría ALTA." >}}

{{< caso titulo="El ransomware que dejó sin servicio al SEPE" fuente="Wikipedia · Servicio Público de Empleo Estatal" url="https://es.wikipedia.org/wiki/Servicio_P%C3%BAblico_de_Empleo_Estatal" >}}
En **marzo de 2021**, un ataque de **ransomware** (atribuido a Ryuk) paralizó los sistemas del **Servicio Público de Empleo Estatal**. Durante varios días, cientos de oficinas trabajaron sin sus aplicaciones y se retrasaron miles de citas y trámites de prestaciones en plena crisis de la pandemia. El caso aceleró la revisión del ENS, que se publicó renovado en 2022 con más peso en la **monitorización continua**, la **gestión de vulnerabilidades** y la **ciberresiliencia**, y con nuevas obligaciones para los proveedores del sector público.
{{< /caso >}}

## 3. NIS y NIS2

La **Directiva NIS** (2016) fue la primera norma europea de ciberseguridad para sectores esenciales; España la transpuso con el **RDL 12/2018**. La **Directiva NIS2** (2022/2555) la sustituye y amplía mucho su alcance:

| Aspecto | NIS2 |
|---|---|
| **Sectores** | 11 de **alta criticidad** (anexo I: energía, transporte, banca, infraestructuras de mercados financieros, sanidad, agua potable y residual, **infraestructura digital**, gestión de servicios TIC entre empresas, administración pública, espacio) y 7 **críticos** (anexo II: postales, residuos, química, alimentación, fabricación de productos clave, **proveedores digitales** como mercados en línea, buscadores y redes sociales, investigación) |
| **Tamaño** | Por regla general, **medianas y grandes** empresas (desde 50 personas o más de 10 M€ de volumen de negocio); algunas entidades, sin importar su tamaño |
| **Clases** | Entidades **esenciales** (supervisión previa) e **importantes** (supervisión posterior) |
| **Gobernanza** (art. 20) | Los **órganos de dirección** aprueban las medidas, supervisan su aplicación, reciben formación y **responden** de los incumplimientos |
| **Medidas** (art. 21) | Análisis de riesgos y políticas de seguridad; gestión de incidentes; continuidad y copias; **seguridad de la cadena de suministro**; seguridad en la adquisición, desarrollo y mantenimiento (incluida la gestión de vulnerabilidades); evaluación de la eficacia; ciberhigiene y formación; criptografía; seguridad de los recursos humanos, control de acceso y gestión de activos; **autenticación multifactor** y comunicaciones seguras |
| **Notificación** (art. 23) | **Alerta temprana en 24 h**, notificación en **72 h** e informe final en **un mes** |
| **Sanciones** | Hasta **10 M€ o el 2 %** de la facturación mundial (esenciales) y **7 M€ o el 1,4 %** (importantes) |

{{< sabias titulo="NIS2 cumplió dos años de retraso en España" fuente="Flu Project · Ley de Coordinación y Gobernanza de la Ciberseguridad (dic. 2026)" url="https://www.flu-project.com/2026/12/ley-coordinacion-gobernanza-ciberseguridad-nis2.html" >}}
El plazo para transponer NIS2 terminó el **17 de octubre de 2024**. El Gobierno aprobó en **enero de 2025** el anteproyecto de **Ley de Coordinación y Gobernanza de la Ciberseguridad**, pero nunca llegó a enviarse a las Cortes como proyecto de ley. En **julio de 2026** la Comisión Europea llevó a España ante el **Tribunal de Justicia de la UE** por no transponerla, y en octubre se disolvieron las Cortes para las elecciones del **29 de noviembre de 2026**: la nueva ley tendrá que empezar de nuevo con el próximo Gobierno. Mientras tanto sigue vigente el RDL 12/2018. Es un ejemplo perfecto de por qué un sistema de cumplimiento necesita **vigilar** la normativa: una empresa que se prepare para NIS2 no sabe todavía qué autoridad la supervisará ni qué plazos tendrá.
{{< /sabias >}}

## 4. Infraestructuras críticas

La **Ley 8/2011** de protección de las infraestructuras críticas (PIC) y su reglamento (RD 704/2011) crean un sistema en el que el Ministerio del Interior, a través del **CNPIC**, designa a los **operadores críticos**: los que gestionan servicios esenciales cuya interrupción tendría un impacto grave y no tienen alternativa (energía, agua, transporte, sistema financiero, salud…). Los operadores deben tener un plan de seguridad del operador, planes de protección específicos de cada infraestructura y un **responsable de seguridad y enlace**. La **Directiva CER** (2022/2557) refuerza la resiliencia física de estas entidades y se coordina con NIS2 para la parte digital.

## 5. Normas técnicas: ISO 27001 e ISO 22301

| Norma | Qué es | Claves |
|---|---|---|
| **ISO/IEC 27001:2022** | Requisitos de un **sistema de gestión de seguridad de la información** (SGSI), certificable | Estructura armonizada (como ISO 37301), análisis de riesgos, **declaración de aplicabilidad** y **93 controles** en el anexo A, agrupados en 4 temas: organizativos (37), de personas (8), físicos (14) y tecnológicos (34) |
| **ISO/IEC 27002:2022** | Guía para aplicar esos 93 controles | Explica cada control con su propósito y orientaciones |
| **ISO 22301:2019** | Requisitos de un sistema de gestión de la **continuidad del negocio** | Análisis de impacto en el negocio (BIA), **RTO** (tiempo máximo de recuperación) y **RPO** (pérdida máxima de datos aceptable), estrategias, planes y pruebas |

Las normas ISO son **voluntarias**, pero sirven para cumplir las obligatorias: el CCN publica correspondencias entre las medidas del ENS y los controles de ISO 27001, y una certificación ISO 27001 es una buena forma de demostrar las medidas de NIS2.

## 6. La vigilancia normativa

La normativa cambia continuamente: nuevas leyes, modificaciones, guías de las autoridades, sentencias, sanciones que aclaran cómo se interpreta una obligación. El **plan de revisiones** asegura que la organización se entera a tiempo y reacciona.

```mermaid
flowchart LR
    V[Vigilar<br/>fuentes y alertas] --> D[Detectar<br/>norma nueva<br/>o modificada]
    D --> A{¿Aplica a<br/>la organización?}
    A -- No --> R[Registrar y<br/>archivar motivado]
    A -- Sí --> I[Analizar impacto<br/>análisis de diferencias]
    I --> P[Plan de adaptación<br/>controles, plazos,<br/>responsables]
    P --> C[Implantar<br/>y verificar]
    C --> U[Actualizar inventario<br/>y matriz de riesgos]
    U --> V
```

| Elemento del plan | Ejemplo para MiTienda |
|---|---|
| **Fuentes** | BOE (sumario diario y alertas «Mi BOE»), EUR-Lex (DOUE), DOGV, AEPD (resoluciones, guías y boletín), CCN-CERT y ENS, INCIBE, ENISA, CENDOJ, asesoría externa |
| **Frecuencia** | Diaria y automática para el BOE; semanal para AEPD y CCN; mensual para EUR-Lex y jurisprudencia; anual para la revisión completa del inventario |
| **Responsable** | Responsable de cumplimiento, con apoyo de sistemas para la vigilancia automática |
| **Criterios de relevancia** | Palabras clave (ciberseguridad, datos personales, comercio electrónico, consumidores, ENS…) y sectores |
| **Registro** | Cada norma detectada: fecha, fuente, resumen, ¿aplica?, motivo, acciones y su estado |
| **Disparadores extraordinarios** | Una sanción a una empresa del sector, un incidente propio, un contrato nuevo (como el del Ayuntamiento) |

Las **bases de datos jurídicas** gratuitas más útiles son el buscador de **legislación consolidada del BOE** (con avisos de modificación de cada norma), **EUR-Lex** (con alertas por correo en *Mi EUR-Lex*), el **CENDOJ** para sentencias y el buscador de **resoluciones de la AEPD**. El BOE ofrece además una **API de datos abiertos** con el sumario de cada día, que permite automatizar la vigilancia (práctica 5.2).

## 7. De la norma al control

Cuando una norma nueva aplica, hay que convertir sus obligaciones en **controles**: medidas concretas, con responsable, evidencia y frecuencia de revisión.

{{< ilustra id="ud05-norma-control" alt="De la norma al control en cuatro pasos: el RGPD pide seguridad adecuada, se traduce en la política de accesos, después en un control concreto, doble factor, y por último en una prueba, el registro de la configuración." pie="Una obligación sin prueba no se puede demostrar." >}}

| Obligación (fuente) | Control | Tipo | Evidencia | Responsable |
|---|---|---|---|---|
| ENS, medida op.acc.6 (mecanismo de autenticación de usuarios de la organización) | MFA obligatorio en el panel de administración de la tienda municipal | Técnico, preventivo | Configuración exportada y prueba de acceso | Responsable del sistema |
| ENS, medida op.exp.8 (registro de la actividad) | Registros de acceso centralizados y conservados 2 años | Técnico, detectivo | Consulta en el SIEM | Responsable del sistema |
| ENS, marco organizativo (política de seguridad) | Política de seguridad aprobada por la dirección | Organizativo | Acta de aprobación | Responsable de seguridad |
| CRA, art. 14 (si MiTienda fabricara un producto conectado) | Procedimiento de notificación de vulnerabilidades explotadas en 24 h | Organizativo | Procedimiento y registro de pruebas | Responsable de producto |

El conjunto se recoge en una **declaración de aplicabilidad** y se **verifica**: con auditorías, y en lo técnico también con comprobaciones automáticas que se repiten periódicamente (práctica 5.3).

{{< sabias titulo="Desde septiembre de 2026, los fabricantes avisan a ENISA en 24 horas" fuente="ENISA · The CRA Single Reporting Platform is launched" url="https://www.enisa.europa.eu/news/the-cra-single-reporting-platform-is-launched" >}}
El **11 de septiembre de 2026** empezó a aplicarse la primera obligación del **Reglamento de Ciberresiliencia**: los fabricantes de productos con elementos digitales que se vendan en la UE (desde un router hasta una aplicación) deben notificar las **vulnerabilidades explotadas activamente** y los **incidentes graves** que afecten a la seguridad de sus productos. Para ello ENISA puso en marcha ese mismo día la **plataforma única de notificación** (SRP). El primer aviso se envía en **24 horas**. Es una obligación nueva que afecta a cualquier empresa que desarrolle software, también a las pequeñas.
{{< /sabias >}}

> [!TIP]
> **Ponte a prueba.** ¿Has terminado la unidad? Intenta ganar la medalla en el [juego](/ud05-ciberseguridad/ud05-juego/): quiz, parejas y caza de errores.

> [!WARNING]
> **Error típico:** guardar la norma y olvidar la prueba. En una auditoría cuenta lo que puedes enseñar: un informe, un registro o un acta con fecha.

## Para saber más

{{< recurso tipo="Docs" titulo="Esquema Nacional de Seguridad" autor="CCN" url="https://ens.ccn.cni.es/" desc="Portal del ENS: normativa, guías CCN-STIC de la serie 800, certificación y herramientas." >}}
{{< recurso tipo="Docs" titulo="Directiva NIS2 (texto oficial)" autor="EUR-Lex" url="https://eur-lex.europa.eu/legal-content/ES/TXT/?uri=CELEX:32022L2555" desc="Directiva (UE) 2022/2555 relativa a las medidas destinadas a garantizar un elevado nivel común de ciberseguridad." >}}
{{< recurso tipo="Docs" titulo="Cyber Resilience Act" autor="Comisión Europea" url="https://digital-strategy.ec.europa.eu/en/policies/cra-reporting" desc="Obligaciones de notificación del Reglamento de Ciberresiliencia." >}}
{{< recurso tipo="Docs" titulo="Datos abiertos del BOE" autor="Agencia Estatal BOE" url="https://www.boe.es/datosabiertos/" desc="API del sumario diario y de la legislación consolidada." >}}

## Autoevaluación

{{< quiz >}}
- q: "MiTienda, empresa privada, gestiona la tienda en línea de un ayuntamiento. ¿Le afecta el ENS?"
  options: ["No, solo afecta a las administraciones", "Sí, en los sistemas con los que presta ese servicio al sector público", "Solo si tiene más de 250 personas", "Solo si lo decide voluntariamente"]
  answer: 1
  explain: "El RD 311/2022 se aplica también a los proveedores privados que prestan servicios o soluciones al sector público."
- q: "En el ENS, un sistema de categoría MEDIA debe…"
  options: ["Solo hacer una autoevaluación", "Pasar una auditoría al menos cada dos años y certificarse", "No necesita nada", "Notificar sus incidentes a la AEPD"]
  answer: 1
  explain: "La autoevaluación basta para la categoría BÁSICA; MEDIA y ALTA requieren auditoría y certificación."
- q: "Según NIS2, ¿en qué plazo se envía la alerta temprana de un incidente significativo?"
  options: ["24 horas", "72 horas", "Un mes", "No hay plazo"]
  answer: 0
  explain: "Alerta temprana en 24 h, notificación en 72 h e informe final en un mes."
- q: "A diciembre de 2026, ¿qué norma española regula la seguridad de las redes de los operadores de servicios esenciales?"
  options: ["La Ley de Coordinación y Gobernanza de la Ciberseguridad", "El RDL 12/2018 (transposición de NIS) y el RD 43/2021", "La LOPD de 1999", "El RGPD"]
  answer: 1
  explain: "La ley de transposición de NIS2 sigue siendo un anteproyecto; el RDL 12/2018 continúa vigente."
- q: "¿Cuántos controles tiene el anexo A de ISO/IEC 27001:2022?"
  options: ["114", "93", "73", "14"]
  answer: 1
  explain: "93 controles en 4 temas. La versión de 2013 tenía 114."
{{< /quiz >}}
