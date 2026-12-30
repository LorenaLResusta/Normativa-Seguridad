---
title: "UD01 · Teoría"
weight: 1
bookToc: true
---

# UD01 · Cumplimiento normativo y buen gobierno

## Resumen del tema

**Cumplimiento normativo** (*compliance*) es el conjunto de medidas con las que una organización se asegura de cumplir **las leyes que le afectan** y **los compromisos que ha asumido voluntariamente** (contratos, normas ISO, su propio código ético). No es un departamento que dice «no» a todo: es una forma de trabajar que empieza en la dirección, se reparte entre todas las áreas y se apoya en una persona o un órgano que vigila que funcione.

{{< ra "RA1:a,b,c,d,e" >}}

### Objetivos de aprendizaje

- Explicar qué es el cumplimiento normativo y cuáles son sus bases.
- Relacionar el buen gobierno de una organización con la ética profesional.
- Distinguir código ético, política, procedimiento y registro, y la estructura que los sostiene.
- Describir las funciones del responsable de cumplimiento.
- Trasladar las obligaciones de cumplimiento a los proveedores y otros terceros.

---

## 1. Las bases del cumplimiento normativo

Una organización tiene dos tipos de **obligaciones de cumplimiento**:

| Tipo | Ejemplos para una empresa informática |
|---|---|
| **Requisitos obligatorios** | Leyes y reglamentos: Código Penal, RGPD y LOPDGDD, Esquema Nacional de Seguridad si trabaja para la Administración, normativa fiscal, laboral y de consumo, LSSI si vende en línea |
| **Compromisos voluntarios** | Contratos con clientes y proveedores, certificaciones (ISO 27001), el propio código ético, acuerdos con la pasarela de pago, códigos de conducta del sector |

Incumplirlas tiene un **riesgo de cumplimiento**: sanciones administrativas, responsabilidad penal, indemnizaciones, pérdida de contratos y, casi siempre, daño a la **reputación**.

Todos los modelos de cumplimiento (la norma internacional **ISO 37301:2021**, la española **UNE 19601** para el ámbito penal o el **artículo 31 bis** del Código Penal) coinciden en las mismas **bases**:

```mermaid
flowchart LR
    A[Compromiso de<br/>la dirección] --> B[Identificar<br/>obligaciones<br/>y riesgos]
    B --> C[Políticas y<br/>controles]
    C --> D[Formación y<br/>comunicación]
    D --> E[Canal de<br/>denuncias]
    E --> F[Supervisión<br/>y auditoría]
    F --> G[Mejora<br/>continua]
    G --> B
```

| Base | Qué significa |
|---|---|
| **Compromiso de la dirección** (*tone at the top*) | La dirección aprueba la política, dedica recursos y da ejemplo. Si quien manda se salta las normas, nadie las cumplirá |
| **Análisis de obligaciones y riesgos** | Saber qué normas afectan y qué probabilidad e impacto tiene incumplirlas (UD02) |
| **Políticas, procedimientos y controles** | Reglas escritas y medidas concretas que reducen los riesgos |
| **Formación y comunicación** | Cada persona sabe qué se espera de ella en su puesto |
| **Canal de denuncias** | Cualquiera puede avisar de un incumplimiento sin miedo a represalias (UD03) |
| **Supervisión y mejora** | Se comprueba que los controles funcionan, se corrigen los fallos y se revisa el sistema |

> [!IMPORTANT]
> Un sistema de cumplimiento solo en papel no sirve. Los tribunales y las autoridades valoran si es **eficaz**: si se aplica, si se forma a la plantilla, si se investigan las denuncias y si se sanciona a quien incumple.

## 2. Buen gobierno y ética profesional

**Buen gobierno corporativo** son las reglas con las que se dirige y controla una organización para que actúe de forma responsable con sus socios, su plantilla, sus clientes y la sociedad. Para las sociedades cotizadas españolas hay un **Código de buen gobierno** de la CNMV (2015, revisado en 2020), de cumplimiento voluntario pero con la regla «**cumplir o explicar**»: quien no sigue una recomendación debe explicar por qué.

| Principio | En la práctica |
|---|---|
| **Transparencia** | Se informa con veracidad de las cuentas, los riesgos y los incidentes |
| **Rendición de cuentas** | Cada decisión tiene responsable, y responde de ella |
| **Responsabilidad** | Se tienen en cuenta los efectos de las decisiones sobre las personas y el entorno |
| **Equidad** | Se trata igual a todas las partes interesadas; se gestionan los conflictos de interés |
| **Independencia del control** | Quien supervisa no depende de quien es supervisado |

La **ética profesional** es la parte personal: lo que hace cada profesional cuando nadie mira. En informática, el acceso privilegiado a sistemas y datos plantea dilemas constantes:

- Un técnico de sistemas puede leer el correo de cualquier empleado. ¿Debe hacerlo si se lo pide su jefe «por si acaso»?
- Una desarrolladora detecta que la aplicación guarda contraseñas en claro y el lanzamiento es mañana.
- Te ofrecen una entrada para la final de un torneo a cambio de elegir a un proveedor.

Las asociaciones profesionales tienen **códigos deontológicos**, como el [Código de ética de la ACM](https://www.acm.org/code-of-ethics) (2018), que empieza por «contribuir a la sociedad y al bienestar humano» y «evitar el daño». El **código ético** de una empresa traslada esos principios a sus propias situaciones.

{{< caso titulo="Wells Fargo: cuando los objetivos de venta rompen la ética" fuente="Wikipedia · Wells Fargo account fraud scandal" url="https://en.wikipedia.org/wiki/Wells_Fargo_cross-selling_scandal" >}}
En 2016 se supo que empleados del banco estadounidense **Wells Fargo** habían abierto **millones de cuentas y tarjetas a nombre de clientes sin su permiso**. El banco había fijado objetivos de venta casi imposibles y presionaba a la plantilla para alcanzarlos. Despidió a miles de empleados, pero las autoridades concluyeron que el problema era la **cultura** impuesta desde arriba: en 2020 el banco aceptó pagar **3 000 millones de dólares** para cerrar las investigaciones. Moraleja: los incentivos que pone la dirección pesan más que cualquier código ético colgado en la intranet.
{{< /caso >}}

> [!TIP]
> **La prueba de la portada.** ¿Te daría vergüenza verlo mañana en el periódico? Entonces puede ser legal, pero seguramente no es ético.

## 3. Políticas, procedimientos y estructura

La documentación del cumplimiento se organiza como una **pirámide**: arriba pocos documentos, muy estables y aprobados por la dirección; abajo muchos, detallados y que cambian a menudo.

{{< ilustra id="ud01-piramide" alt="Pirámide de documentos. Arriba el código ético, después las políticas, los procedimientos y, en la base, los registros. Arriba hay pocos y cambian poco; abajo hay muchos y cambian a menudo." pie="Arriba, pocos y estables; abajo, muchos y cambiantes." >}}

| Nivel | Documento | Ejemplo en MiTienda | Aprueba |
|---|---|---|---|
| 1 | **Código ético** | Valores y conductas esperadas de todas las personas | Órgano de administración |
| 2 | **Políticas** | Política de cumplimiento, de seguridad de la información, de protección de datos, antisoborno, de uso de los equipos | Órgano de administración o dirección |
| 3 | **Procedimientos** | Alta y baja de usuarios, gestión de proveedores, atención de derechos de protección de datos, canal de denuncias | Responsable del área con la función de cumplimiento |
| 4 | **Registros** | Actas de formación, evaluaciones de proveedores, tickets de solicitudes, informes de auditoría | Los genera la operación diaria |

La **estructura organizativa** asigna responsabilidades. Un modelo muy usado es el de las **tres líneas** del Instituto de Auditores Internos (2020):

| Línea | Quién | Qué hace |
|---|---|---|
| **Primera** | Las áreas de negocio y de operación (tienda, sistemas, logística) | Gestionan sus riesgos en el día a día y aplican los controles |
| **Segunda** | Funciones de cumplimiento, seguridad de la información, protección de datos | Diseñan el marco, asesoran y supervisan a la primera línea |
| **Tercera** | Auditoría interna (o externa en una pyme) | Comprueba de forma independiente que todo funciona |
| — | **Órgano de gobierno** | Fija el apetito de riesgo, aprueba las políticas y recibe los informes |

La **cultura de cumplimiento** existe cuando las personas cumplen porque lo consideran lo correcto, no por miedo a la sanción. Se construye con el ejemplo de la dirección, formación práctica, un canal de denuncias que funciona y coherencia: quien incumple asume consecuencias, sea quien sea.

## 4. El responsable de cumplimiento

El **responsable de cumplimiento** (*compliance officer*) es la persona u órgano que impulsa y supervisa el sistema. El artículo 31 bis del Código Penal exige que la supervisión del modelo de prevención la tenga un **órgano con poderes autónomos de iniciativa y control**; en las empresas pequeñas (las que pueden presentar la cuenta de pérdidas y ganancias abreviada) puede asumirla directamente el **órgano de administración**.

| Función | Ejemplos |
|---|---|
| **Identificar** obligaciones y riesgos | Mantener el inventario normativo y la matriz de riesgos |
| **Diseñar** y proponer políticas y controles | Redactar la política de cumplimiento y revisar procedimientos |
| **Formar y asesorar** | Plan de formación anual; resolver dudas de las áreas |
| **Gestionar el canal** de denuncias e investigar | Recibir comunicaciones, investigar con garantías, proponer medidas |
| **Supervisar** | Indicadores, revisiones, auditorías internas |
| **Informar** | Informe periódico al órgano de gobierno, con los incumplimientos detectados |

Para que su trabajo sea creíble necesita **independencia** (no puede depender de las áreas que supervisa), **recursos**, **acceso** a toda la información y **comunicación directa** con el órgano de gobierno.

> [!NOTE]
> El responsable de cumplimiento, el **delegado de protección de datos** (UD04) y el **responsable de la seguridad de la información** (UD05) son funciones distintas, aunque en una pyme puede haber una misma persona en más de una. Lo importante es que ninguna supervise su propio trabajo: el responsable de sistemas no debería ser el responsable de seguridad que lo controla.

{{< caso titulo="El jefe de seguridad que ocultó una brecha: Uber" fuente="Wikipedia · Joe Sullivan" url="https://en.wikipedia.org/wiki/Joe_Sullivan_(security_executive)" >}}
En 2016 unos atacantes robaron datos de unos **57 millones** de usuarios y conductores de **Uber** y pidieron dinero. El jefe de seguridad, **Joe Sullivan**, les pagó **100 000 dólares** presentándolo como una recompensa de su programa de *bug bounty* y les hizo firmar un acuerdo de confidencialidad. La brecha no se comunicó a la autoridad que en ese momento investigaba a Uber precisamente por otra brecha. En 2022 un jurado lo declaró **culpable de obstrucción a la justicia y encubrimiento**: fue la primera vez que un directivo de seguridad era condenado penalmente por cómo gestionó un incidente. La lección: el responsable de una función de control responde **personalmente** de lo que oculta.
{{< /caso >}}

## 5. Cumplimiento y terceros

Muchos riesgos entran por los **terceros**: proveedores, socios, intermediarios, agencias. Si la agencia de marketing filtra la lista de clientes o el proveedor de *hosting* sufre un ransomware, el problema es de MiTienda. Por eso el sistema de cumplimiento se extiende a la cadena de suministro:

| Momento | Medida |
|---|---|
| **Antes de contratar** | Diligencia debida (*due diligence*): quién es, qué certificaciones tiene, si ha tenido sanciones, cuestionario de seguridad |
| **En el contrato** | Cláusulas de cumplimiento: aceptación del código de conducta de proveedores, confidencialidad, protección de datos (contrato de encargo del **art. 28 del RGPD**), seguridad, notificación de incidentes, derecho de auditoría, subcontratación |
| **Durante la relación** | Seguimiento: revisión anual, certificados vigentes, incidentes notificados |
| **Al terminar** | Devolución o destrucción de datos, revocación de accesos |

La intensidad depende del **riesgo** del proveedor: no es lo mismo la empresa que reparte los pedidos que la que aloja la base de datos de clientes. La normativa de ciberseguridad más reciente (NIS2, DORA) obliga expresamente a gestionar la **seguridad de la cadena de suministro**.

{{< sabias titulo="La brecha de Target entró por el proveedor de climatización" fuente="Wikipedia · Target Corporation (2013 data breach)" url="https://en.wikipedia.org/wiki/Target_Corporation#2013_data_breach" >}}
En 2013 los atacantes que robaron los datos de unos **40 millones de tarjetas** de los clientes de la cadena estadounidense **Target** entraron con las credenciales de una pequeña empresa de **climatización** que tenía acceso a la red para gestionar facturas. Desde entonces, el acceso de terceros es uno de los primeros puntos que revisa cualquier auditoría de cumplimiento.
{{< /sabias >}}

> [!TIP]
> **Ponte a prueba.** ¿Has terminado la unidad? Intenta ganar la medalla en el [juego](/ud01-cumplimiento/ud01-juego/): quiz, parejas y caza de errores.

## Para saber más

{{< recurso tipo="Docs" titulo="ISO 37301:2021 Compliance management systems" autor="ISO" url="https://www.iso.org/standard/75080.html" desc="La norma internacional de sistemas de gestión del cumplimiento (sustituye a la ISO 19600)." >}}
{{< recurso tipo="Docs" titulo="Código de buen gobierno de las sociedades cotizadas" autor="CNMV" url="https://www.cnmv.es/portal/legislacion/cbg/cbg-2020.aspx" desc="Recomendaciones de buen gobierno con la regla cumplir o explicar." >}}
{{< recurso tipo="Docs" titulo="ACM Code of Ethics and Professional Conduct" autor="ACM" url="https://www.acm.org/code-of-ethics" desc="Código deontológico de referencia para profesionales de la informática." >}}

## Autoevaluación

{{< quiz >}}
- q: "¿Cuál de estos es un compromiso voluntario de cumplimiento, no un requisito legal?"
  options: ["El RGPD", "La certificación ISO 27001 que la empresa ha decidido obtener", "El Código Penal", "La LSSI para una tienda en línea"]
  answer: 1
  explain: "Certificarse es voluntario, pero una vez asumido el compromiso forma parte de las obligaciones de cumplimiento."
- q: "¿Qué significa la regla «cumplir o explicar» del Código de buen gobierno de la CNMV?"
  options: ["Que todas las recomendaciones son obligatorias", "Que quien no siga una recomendación debe explicar por qué", "Que solo se aplica a empresas públicas", "Que hay que explicar las sanciones"]
  answer: 1
  explain: "Es un código voluntario, pero la transparencia sobre su seguimiento sí se exige."
- q: "En el modelo de las tres líneas, ¿qué línea es la función de cumplimiento?"
  options: ["Primera", "Segunda", "Tercera", "Ninguna"]
  answer: 1
  explain: "La segunda línea diseña el marco, asesora y supervisa a las áreas que gestionan los riesgos."
- q: "¿Qué necesita el responsable de cumplimiento para que su trabajo sea creíble?"
  options: ["Depender del director comercial", "Independencia, recursos, acceso a la información y comunicación directa con el órgano de gobierno", "Ser abogado colegiado", "Firmar todos los contratos"]
  answer: 1
  explain: "Sin independencia ni recursos, la supervisión es solo aparente."
- q: "La agencia que envía los boletines de MiTienda tiene la lista de clientes. ¿Qué documento es imprescindible?"
  options: ["Ninguno, es un proveedor de confianza", "Un contrato de encargado de tratamiento (art. 28 RGPD)", "Una factura", "Un acuerdo verbal"]
  answer: 1
  explain: "El encargado trata datos por cuenta de MiTienda y el contrato debe fijar sus obligaciones."
{{< /quiz >}}
