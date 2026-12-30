---
title: "UD02 · Teoría"
weight: 1
bookToc: true
---

# UD02 · Diseño del sistema de cumplimiento

## Resumen del tema

Diseñar un sistema de cumplimiento es responder, por escrito y con método, a tres preguntas: **qué normas me afectan** (inventario normativo), **qué puede salir mal** (análisis de riesgos) y **qué hago para evitarlo** (controles). Las normas **ISO 37301** (sistemas de gestión del cumplimiento) e **ISO 31000** (gestión del riesgo) dan el método; la **documentación** demuestra que el sistema existe y funciona.

{{< ra "RA2:a,b,c,d" >}}

### Objetivos de aprendizaje

- Recoger las principales normas que afectan a distintos tipos de organizaciones y distinguir ley, reglamento y jurisprudencia.
- Aplicar las recomendaciones de ISO 37301 de forma proporcionada al tamaño de la organización.
- Analizar y valorar riesgos de cumplimiento con el proceso de ISO 31000.
- Documentar el sistema de cumplimiento diseñado.

---

## 1. Las normas que afectan a cada organización

{{< ilustra id="ud02-jerarquia" alt="Orden de las normas. Arriba la Constitución y el Derecho de la Unión Europea, después las leyes, los reglamentos y, abajo, lo que se compromete la propia empresa: contratos y normas voluntarias como las ISO." pie="Una norma de abajo no puede contradecir a una de arriba." >}}

### 1.1 Las fuentes

| Fuente | Qué es | Ejemplo |
|---|---|---|
| **Derecho de la UE** | Los **reglamentos** se aplican directamente; las **directivas** obligan a los Estados a aprobar una ley propia (transposición) | Reglamento General de Protección de Datos (2016/679); Directiva NIS2 (2022/2555) |
| **Constitución** | Norma suprema. El art. 18.4 limita el uso de la informática para proteger la intimidad | |
| **Leyes** (orgánicas y ordinarias) y **reales decretos-leyes** | Las aprueban las Cortes (o el Gobierno en caso de urgencia) | LO 3/2018 de protección de datos; RDL 12/2018 de seguridad de las redes |
| **Reglamentos** (reales decretos, órdenes) | Desarrollan las leyes | RD 311/2022 (Esquema Nacional de Seguridad) |
| **Normativa autonómica** | En las materias que les corresponden | Decreto 95/2026 de la Comunitat Valenciana (currículo de este curso) |
| **Jurisprudencia** | La doctrina que reitera el **Tribunal Supremo** al interpretar la ley; además, las sentencias del **Tribunal Constitucional** y del **Tribunal de Justicia de la UE** | La sentencia *Schrems II* del TJUE (2020) anuló el acuerdo de transferencias de datos con EE. UU. |
| **Soft law** | Guías, recomendaciones y normas técnicas no obligatorias que sirven para demostrar diligencia | Guías de la AEPD, normas ISO y UNE, guías CCN-STIC |

### 1.2 Normas según el tipo de organización

| Normas | Afectan a |
|---|---|
| **Comunes**: protección de datos (RGPD, LOPDGDD), Código Penal, laboral y prevención de riesgos, fiscal, propiedad intelectual (licencias de software) | Prácticamente todas las organizaciones |
| **Servicios en línea**: LSSI (Ley 34/2002), consumidores (RDL 1/2007), accesibilidad | Comercio electrónico y servicios digitales, como MiTienda |
| **Canal de denuncias**: Ley 2/2023 | Empresas desde **50 personas trabajadoras**, todo el sector público y algunos sectores regulados con independencia de su tamaño |
| **Sector público**: Leyes 39 y 40/2015, **Esquema Nacional de Seguridad**, Esquema Nacional de Interoperabilidad, contratos (Ley 9/2017) | Administraciones y **sus proveedores** de servicios TIC |
| **Ciberseguridad de sectores esenciales**: RDL 12/2018 (NIS) y su sustituta de NIS2, Ley 8/2011 de infraestructuras críticas | Energía, transporte, banca, sanidad, agua, infraestructura digital, proveedores digitales… |
| **Financiero**: DORA (Reglamento 2022/2554), prevención del blanqueo (Ley 10/2010), servicios de pago | Bancos, aseguradoras, entidades de pago y sus proveedores TIC críticos |
| **Telecomunicaciones**: Ley 11/2022 General de Telecomunicaciones | Operadores |
| **Fabricantes de productos digitales**: Reglamento de Ciberresiliencia (CRA, 2024/2847) | Quien pone en el mercado de la UE software o hardware conectado |
| **Inteligencia artificial**: Reglamento de IA (2024/1689) | Quien desarrolla o usa sistemas de IA, según su nivel de riesgo |

> [!TIP]
> El BOE publica gratis los **Códigos electrónicos**, recopilaciones temáticas siempre actualizadas. Para este módulo son imprescindibles el de **Derecho de la Ciberseguridad** y el de **Protección de Datos de Carácter Personal**.

## 2. Recomendaciones de ISO 37301

El RD 479/2020 cita la norma **ISO 19600:2014**, que era una guía de recomendaciones. En 2021 la sustituyó la **ISO 37301:2021**, que ya es **certificable**: contiene requisitos («la organización debe…») además de orientaciones.

Como todas las normas ISO de sistemas de gestión, sigue la **estructura armonizada** (la misma que ISO 27001 o ISO 9001), basada en el ciclo de mejora continua:

| Capítulo | Qué pide | En MiTienda |
|---|---|---|
| 4. Contexto | Entender la organización, sus partes interesadas, el alcance y las **obligaciones de cumplimiento** | Mapa de obligaciones (práctica 1.1) e inventario normativo (2.1) |
| 5. Liderazgo | Compromiso del órgano de gobierno, **política de cumplimiento**, cultura, funciones y responsabilidades | Código ético, política y responsable (1.2 y 1.3) |
| 6. Planificación | **Evaluación de los riesgos** de cumplimiento y objetivos | Matriz de riesgos (2.3) |
| 7. Apoyo | Recursos, **competencia y formación**, concienciación, comunicación, **información documentada** | Plan de formación y control documental |
| 8. Operación | Controles y procedimientos, gestión de **terceros**, canal para plantear inquietudes, **investigaciones** | Procedimientos, cláusulas, canal interno (UD03) |
| 9. Evaluación del desempeño | Indicadores, **auditoría interna**, revisión por la dirección | Informe anual |
| 10. Mejora | No conformidades, acciones correctivas, mejora continua | Registro de incumplimientos |

La clave para aplicarla a distintos tipos de organizaciones es la **proporcionalidad**:

| Organización | Recomendación razonable |
|---|---|
| **Microempresa** (menos de 10 personas) | Código ético breve, inventario de las normas clave, un responsable a tiempo parcial (o la propia administración), revisión anual |
| **Pyme** como MiTienda | Sistema documentado con matriz de riesgos, responsable de cumplimiento con apoyo externo, canal interno (obligatorio a partir de 50 personas), formación anual |
| **Gran empresa o cotizada** | Comité y función de cumplimiento independientes, auditoría interna, posible certificación ISO 37301 y UNE 19601, informe al consejo |
| **Sector público** | Además del cumplimiento general, ENS obligatorio, transparencia, plan de medidas antifraude si gestiona fondos europeos |

{{< ilustra id="ud02-pdca" alt="El ciclo de mejora continua: planificar, hacer, comprobar y mejorar, y vuelta a empezar." pie="No se acaba nunca: lo que se aprende al comprobar cambia el plan siguiente." >}}

{{< sabias titulo="La familia ISO 37000" fuente="ISO · ISO 37301:2021" url="https://www.iso.org/standard/75080.html" >}}
Las normas internacionales sobre gobierno y cumplimiento forman la familia **ISO 37000**: la **37000** trata del gobierno de las organizaciones, la **37001** de los sistemas antisoborno (UD03), la **37002** de los sistemas de denuncia de irregularidades y la **37301** del cumplimiento en general. En España, UNE añade normas propias para riesgos concretos: la **UNE 19601** (cumplimiento penal, revisada en 2025) y la **UNE 19602** (cumplimiento tributario).
{{< /sabias >}}

## 3. Análisis y evaluación de riesgos con ISO 31000

La **ISO 31000:2018** es la norma de referencia para gestionar **cualquier tipo de riesgo**. Define el riesgo como el **efecto de la incertidumbre sobre los objetivos** y propone un proceso que se aplica igual a riesgos de cumplimiento, de seguridad o de negocio.

```mermaid
flowchart TD
    C[Alcance, contexto<br/>y criterios] --> I[Identificar<br/>riesgos]
    I --> A[Analizar<br/>probabilidad e impacto]
    A --> V[Valorar<br/>¿es aceptable?]
    V --> T[Tratar<br/>evitar, reducir,<br/>compartir, aceptar]
    T --> S[Seguimiento<br/>y revisión]
    S --> I
    CC[Comunicación y consulta] -.-> I
    CC -.-> T
    R[Registro e informe] -.-> V
```

| Paso | Qué se hace |
|---|---|
| **Criterios** | Se fijan las escalas de probabilidad e impacto y el **apetito de riesgo**: cuánto riesgo está dispuesta a aceptar la organización |
| **Identificar** | Para cada obligación del inventario: ¿cómo podría incumplirse? ¿por qué causa? ¿con qué consecuencia? |
| **Analizar** | Se estima la **probabilidad** (1 a 5) y el **impacto** (1 a 5): sanción, daño reputacional, pérdida de contratos, consecuencias penales |
| **Valorar** | **Nivel = probabilidad × impacto**, y se compara con el apetito. Por ejemplo: 1-6 bajo (se acepta), 8-12 medio (se reduce en el año), 15-25 alto (se trata ya) |
| **Tratar** | **Evitar** (dejar la actividad), **reducir** (controles), **compartir** (seguro, contrato) o **aceptar** (con justificación y firma de la dirección) |
| **Seguimiento** | Se repite el análisis con los controles aplicados: el resultado es el **riesgo residual** |

| Probabilidad ↓ / Impacto → | 1 Insignificante | 2 Menor | 3 Moderado | 4 Grave | 5 Muy grave |
|---|:-:|:-:|:-:|:-:|:-:|
| **5 Casi seguro** | 5 | 10 | 15 | 20 | 25 |
| **4 Probable** | 4 | 8 | 12 | 16 | 20 |
| **3 Posible** | 3 | 6 | 9 | 12 | 15 |
| **2 Improbable** | 2 | 4 | 6 | 8 | 10 |
| **1 Raro** | 1 | 2 | 3 | 4 | 5 |

> [!NOTE]
> El **riesgo inherente** es el que hay sin controles; el **residual**, el que queda con ellos. Una matriz que solo muestra el inherente no dice nada de lo que la organización ha hecho; una que solo muestra el residual esconde lo grave que sería que un control fallara. Se registran los dos.

Distintos tipos de organizaciones tienen **riesgos de cumplimiento** distintos. Para MiTienda, por ejemplo: enviar boletines sin consentimiento (LSSI y RGPD), no atender un derecho de supresión en plazo, no cumplir el ENS en el contrato municipal, usar software sin licencia o que un comercial ofrezca regalos al responsable de compras de un club.

> [!WARNING]
> **Error típico:** poner todos los riesgos en «medio». Si todo es igual de importante, no has priorizado nada. Obliga a que alguno sea el primero.

{{< ilustra id="riesgo" alt="Matriz de riesgo. En horizontal, el impacto; en vertical, la probabilidad. Abajo a la izquierda el riesgo es bajo, en verde; arriba a la derecha es alto, en rojo." pie="Cuanto más arriba y a la derecha, antes hay que actuar." >}}

## 4. Documentar el sistema

Lo que no está documentado, para una auditoría o un juez, **no existe**. La documentación mínima del sistema es:

| Documento | Contenido |
|---|---|
| **Manual del sistema** | Alcance, contexto, política, organización, cómo se identifican obligaciones y riesgos, cómo se controla, forma y supervisa; índice del resto de documentos |
| **Inventario normativo** | Cada obligación con su fuente, a quién aplica, responsable y fecha de la última revisión |
| **Matriz de riesgos** | Riesgos inherentes, controles y residuales; plan de tratamiento |
| **Políticas y procedimientos** | Los de la pirámide de la UD01 |
| **Registros** | Formación, revisiones, incidencias, denuncias, auditorías, decisiones de la dirección |

Toda la documentación necesita **control documental**: versión, fecha, autoría, aprobación, distribución, conservación y retirada de versiones obsoletas. Un repositorio Git con revisiones (*pull requests*) es una forma práctica de tenerlo.

{{< caso titulo="Wirecard: 1 900 millones que nadie comprobó" fuente="Wikipedia · Escándalo Wirecard" url="https://en.wikipedia.org/wiki/Wirecard_scandal" >}}
**Wirecard**, una empresa alemana de pagos electrónicos que llegó a formar parte del índice DAX, se declaró insolvente en junio de 2020 tras reconocer que **1 900 millones de euros** que figuraban en sus cuentas probablemente **no existían**. Durante años, periodistas del *Financial Times* habían publicado indicios de fraude, pero ni los controles internos, ni la auditoría externa, ni el supervisor financiero reaccionaron a tiempo. El caso provocó una reforma de la supervisión financiera alemana y es hoy un ejemplo de manual de lo que pasa cuando el sistema de control **existe en el papel pero nadie verifica las evidencias**.
{{< /caso >}}

> [!TIP]
> **Ponte a prueba.** ¿Has terminado la unidad? Intenta ganar la medalla en el [juego](/ud02-sistema/ud02-juego/): quiz, parejas y caza de errores.

## Para saber más

{{< recurso tipo="Docs" titulo="Legislación consolidada del BOE" autor="Agencia Estatal BOE" url="https://www.boe.es/buscar/legislacion.php" desc="Buscador de leyes y reglamentos con todas sus modificaciones." >}}
{{< recurso tipo="Docs" titulo="ISO 31000 Risk management" autor="ISO" url="https://www.iso.org/iso-31000-risk-management.html" desc="Presentación oficial de la norma de gestión del riesgo." >}}
{{< recurso tipo="Docs" titulo="ISO 37301:2021" autor="ISO" url="https://www.iso.org/standard/75080.html" desc="Sistemas de gestión del cumplimiento: requisitos con orientación para su uso." >}}

## Autoevaluación

{{< quiz >}}
- q: "¿Qué diferencia hay entre un reglamento y una directiva de la UE?"
  options: ["Ninguna", "El reglamento se aplica directamente; la directiva exige que cada Estado apruebe una ley propia", "La directiva es más importante", "El reglamento solo afecta a las administraciones"]
  answer: 1
  explain: "Por eso el RGPD se aplica tal cual y NIS2 necesita una ley española de transposición."
- q: "¿Qué norma sustituyó a la ISO 19600 que cita el RD 479/2020?"
  options: ["ISO 27001", "ISO 37301", "ISO 31000", "UNE 19601"]
  answer: 1
  explain: "ISO 37301:2021, que además es certificable."
- q: "Un riesgo tiene probabilidad 4 e impacto 4. Con los criterios de la teoría, ¿cómo se valora?"
  options: ["Bajo: se acepta", "Medio: se reduce en el año", "Alto: se trata ya", "No se puede valorar"]
  answer: 2
  explain: "4 × 4 = 16, en la franja alta (15-25)."
- q: "MiTienda contrata un seguro de ciberriesgo. ¿Qué opción de tratamiento es?"
  options: ["Evitar", "Reducir", "Compartir", "Aceptar"]
  answer: 2
  explain: "Transfiere parte del impacto económico a la aseguradora, pero no reduce la probabilidad ni la responsabilidad legal."
- q: "¿Qué es el riesgo residual?"
  options: ["El que queda después de aplicar los controles", "El que había antes de los controles", "El que se ha aceptado sin analizar", "El riesgo de los residuos electrónicos"]
  answer: 0
  explain: "Inherente es sin controles; residual, con ellos."
{{< /quiz >}}
