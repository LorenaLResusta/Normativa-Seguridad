---
title: "UD04 · Teoría"
weight: 1
bookToc: true
---

# UD04 · Protección de datos personales

## Resumen del tema

La protección de datos es un **derecho fundamental**: cada persona decide quién trata sus datos y para qué. Para una organización se traduce en obligaciones muy concretas, la mayoría del **Reglamento General de Protección de Datos** (RGPD) y de la **Ley Orgánica 3/2018** (LOPDGDD). El enfoque es de **responsabilidad proactiva**: no basta con cumplir, hay que **poder demostrarlo**, y las medidas se eligen según el **riesgo** para las personas. Para un informático, eso significa diseñar y configurar los sistemas para que protejan los datos **desde el principio y por defecto**.

{{< ra "RA4:a,b,c,d,e,f,g" >}}

### Objetivos de aprendizaje

- Reconocer las fuentes del Derecho de protección de datos, europeas, españolas y jurisprudenciales.
- Aplicar los principios, las bases de legitimación y los derechos, también en tratamientos internacionales.
- Aplicar la privacidad desde el diseño y por defecto en sistemas y herramientas corporativas.
- Analizar los riesgos de un tratamiento, decidir si necesita una EIPD y elegir medidas.
- Describir las funciones del delegado de protección de datos.

---

## 1. Las fuentes del Derecho

| Fuente | Qué aporta |
|---|---|
| **Constitución Española** (1978), art. 18.4 | «La ley limitará el uso de la informática para garantizar el honor y la intimidad personal y familiar de los ciudadanos» |
| **Convenio 108** del Consejo de Europa (1981, modernizado en 2018) | Primer tratado internacional sobre protección de datos |
| **Carta de los Derechos Fundamentales de la UE**, art. 8 | Reconoce la protección de datos como derecho propio, distinto de la intimidad |
| **[RGPD](https://eur-lex.europa.eu/legal-content/ES/TXT/?uri=CELEX:32016R0679)**, Reglamento (UE) 2016/679 | La norma principal. Se aplica directamente desde el **25 de mayo de 2018** |
| **[LOPDGDD](https://www.boe.es/buscar/act.php?id=BOE-A-2018-16673)**, Ley Orgánica 3/2018 | Adapta el RGPD a España (edad de consentimiento, DPD obligatorio, régimen sancionador) y añade los **derechos digitales** (desconexión digital, uso de dispositivos en el trabajo, videovigilancia, testamento digital…) |
| **LSSI** (Ley 34/2002), art. 21 y 22.2 | Comunicaciones comerciales electrónicas y **cookies** (traspone la Directiva *ePrivacy*) |
| **Jurisprudencia** | **STC 292/2000**: la protección de datos es un derecho fundamental autónomo. **TJUE *Google Spain*** (2014): «derecho al olvido» frente a los buscadores. **TJUE *Schrems II*** (2020): anuló el acuerdo de transferencias con EE. UU. |
| **Autoridades** | La **AEPD** (resoluciones, guías, informes jurídicos) y el **Comité Europeo de Protección de Datos** (directrices que interpretan el RGPD) |

{{< sabias titulo="La Constitución española ya hablaba de informática en 1978" fuente="BOE · Constitución Española, art. 18" url="https://www.boe.es/buscar/act.php?id=BOE-A-1978-31229#a18" >}}
Cuando se redactó la Constitución, en España había muy pocos ordenadores y casi todos en grandes organismos. Aun así, el artículo **18.4** ordenó que la ley **limitara el uso de la informática** para proteger la intimidad, inspirándose en la Constitución portuguesa de 1976. Fue de las primeras constituciones del mundo en hacerlo. Más de veinte años después, la sentencia del Tribunal Constitucional **292/2000** interpretó ese artículo como un derecho fundamental propio: el derecho a **controlar tus datos personales**, aunque no sean íntimos.
{{< /sabias >}}

## 2. Conceptos, principios y derechos

### 2.1 Conceptos clave

| Concepto | Definición | En MiTienda |
|---|---|---|
| **Dato personal** | Cualquier información sobre una persona física identificada o identificable | Nombre, correo, dirección, IP, historial de compras, imagen de una cámara |
| **Categorías especiales** (art. 9) | Salud, ideología, religión, origen étnico, orientación sexual, datos biométricos para identificar, genéticos… Prohibidas salvo excepciones | Datos de salud si se venden productos ortopédicos con receta |
| **Tratamiento** | Cualquier operación con datos: recoger, guardar, consultar, modificar, comunicar, borrar | Gestionar pedidos, enviar boletines, grabar el almacén |
| **Responsable** | Decide los fines y medios del tratamiento | MiTienda respecto de sus clientes |
| **Encargado** | Trata los datos por cuenta del responsable | La agencia de marketing, el proveedor de alojamiento; MiTienda respecto de los datos del Ayuntamiento |

{{< ilustra id="ud04-responsable-encargado" alt="Ana, la persona interesada, da sus datos a MiTienda, que es la responsable porque decide para qué se usan. MiTienda contrata a una empresa de mensajería, que es la encargada: trata los datos solo para lo que le mandan." pie="Quien decide para qué se usan los datos es el responsable; quien los trata por encargo, el encargado." >}}

### 2.2 Los principios (art. 5)

| Principio | Qué exige | Pregunta para el informático |
|---|---|---|
| **Licitud, lealtad y transparencia** | Tener una base legal e informar con claridad | ¿El formulario muestra la información de privacidad antes de enviar? |
| **Limitación de la finalidad** | Usar los datos solo para lo que se recogieron | ¿Se usan los datos de envío para hacer perfiles publicitarios? |
| **Minimización** | Solo los datos necesarios | ¿Hace falta la fecha de nacimiento para comprar unas zapatillas? |
| **Exactitud** | Datos correctos y actualizados | ¿Puede el cliente corregir su dirección? |
| **Limitación del plazo de conservación** | Borrar o anonimizar cuando ya no hacen falta | ¿Hay una tarea que borre las cuentas inactivas? |
| **Integridad y confidencialidad** | Seguridad adecuada | ¿Está cifrada la copia de seguridad? |
| **Responsabilidad proactiva** | Cumplir **y poder demostrarlo** | ¿Hay registro de actividades, análisis de riesgos, evidencias? |

### 2.3 Bases de legitimación (art. 6)

Todo tratamiento necesita **una** de estas bases: **consentimiento** (libre, específico, informado e inequívoco; en España, desde los **14 años**), **ejecución de un contrato**, **obligación legal**, **intereses vitales**, **interés público** o **interés legítimo** (ponderándolo con los derechos de la persona). Ejemplo: los datos de envío de un pedido se tratan por **contrato**; las facturas, por **obligación legal**; el boletín comercial, por **consentimiento** (o por interés legítimo si es un cliente y se ofrecen productos similares, como permite el art. 21.2 de la LSSI).

{{< ilustra id="ud04-bases" alt="Tres ejemplos de base legal. Enviar el pedido: contrato. Guardar la factura: obligación legal. Mandar publicidad: consentimiento." pie="El consentimiento no es la única base: cada uso necesita la suya." >}}

### 2.4 Los derechos

**Acceso**, **rectificación**, **supresión** («derecho al olvido»), **oposición**, **limitación del tratamiento**, **portabilidad** y a **no ser objeto de decisiones automatizadas** (incluida la elaboración de perfiles) con efectos jurídicos. Se responden en **un mes** (ampliable dos más en casos complejos), de forma gratuita y por un medio sencillo.

### 2.5 Ámbito internacional

| Situación | Qué dice el RGPD |
|---|---|
| Una empresa de fuera de la UE vende en línea a personas en la UE | **Se le aplica el RGPD** (art. 3.2) |
| MiTienda usa un servicio en la nube con servidores en EE. UU. | **Transferencia internacional**: solo es lícita con una **decisión de adecuación** (para EE. UU., el **Marco de Privacidad de Datos UE-EE. UU.** de 2023, si la empresa está adherida), **cláusulas contractuales tipo** de la Comisión o **normas corporativas vinculantes** |
| Clientes de Francia e Italia | El RGPD es el mismo; la **ventanilla única** hace que MiTienda trate con la AEPD como autoridad principal |

> [!TIP]
> **Para cada dato, pregunta «¿para qué?».** Si nadie sabe contestar en una frase, no lo pidas. Lo que no guardas no se puede filtrar.

## 3. Privacidad desde el diseño y por defecto

El **artículo 25 del RGPD** obliga a pensar en la protección de datos **antes** de construir un sistema y a configurarlo para que, **por defecto**, trate solo los datos necesarios.

{{< ilustra id="ud04-defecto" alt="Dos formularios de registro. En el primero las casillas de publicidad y de compartir datos vienen marcadas. En el segundo, privacidad por defecto, vienen sin marcar y solo se pide el dato necesario." pie="Por defecto, lo más privado: la persona marca si quiere." >}}

| Privacidad desde el diseño | Privacidad por defecto |
|---|---|
| Se aplica al **diseñar** un tratamiento, producto o servicio | Se aplica a la **configuración inicial** de lo que se entrega |
| Requisitos de privacidad junto a los funcionales desde el primer día | La opción más protectora es la predeterminada; ampliar exige una acción de la persona |
| Ejemplo: la nueva función de recomendaciones usa un identificador seudónimo, no el correo | Ejemplo: las casillas de publicidad vienen desmarcadas; los perfiles de usuario no son públicos |

La [Guía de privacidad desde el diseño](https://www.aepd.es/guias/guia-privacidad-desde-diseno.pdf) de la AEPD propone **ocho estrategias**:

| Estrategia | Ejemplo técnico |
|---|---|
| **Minimizar** | No pedir datos que no se usan; recortar la IP en los registros |
| **Ocultar** | Cifrado en tránsito y en reposo; seudonimización |
| **Separar** | Datos de pago en la pasarela, no en la base de datos de la tienda |
| **Abstraer** | Estadísticas agregadas por provincia en vez de por cliente |
| **Informar** | Información de privacidad por capas, en el momento de recoger los datos |
| **Controlar** | Panel donde el cliente gestiona sus preferencias y ejerce sus derechos |
| **Cumplir** | Políticas aplicadas en el código: plazos de borrado automáticos |
| **Demostrar** | Registros de consentimientos, de accesos y de cambios de configuración |

**Herramientas corporativas.** Configurar el cumplimiento por defecto en las herramientas que usa la plantilla (nube de documentos, correo, mensajería, CRM) es trabajo de sistemas: enlaces compartidos con caducidad y contraseña, sin enumeración de usuarios, papelera y versiones con plazo, registros de actividad con retención limitada, cifrado y autenticación multifactor. Lo practicas con Nextcloud en la [práctica 4.3](/ud04-datos/ud04-practicas/).

## 4. Análisis de riesgos y evaluación de impacto

### 4.1 El registro de actividades de tratamiento

El **registro de actividades de tratamiento** (RAT, art. 30) describe cada tratamiento: finalidad, base legal, categorías de personas y datos, destinatarios, transferencias, plazos de conservación y medidas de seguridad. La exención para empresas de menos de 250 personas casi nunca se aplica, porque no alcanza a los tratamientos que no son ocasionales: en la práctica **toda empresa con clientes o plantilla lo necesita**. Es el punto de partida del análisis de riesgos.

### 4.2 Análisis de riesgos

El riesgo en protección de datos se mide **para las personas** (no para la empresa): qué daño sufrirían si sus datos se pierden, se filtran o se usan mal. Se aplica el método de ISO 31000 de la UD02 a cada tratamiento del RAT, considerando amenazas como el acceso no autorizado, la pérdida de disponibilidad, la reutilización para otros fines o la imposibilidad de ejercer los derechos.

### 4.3 La evaluación de impacto (EIPD)

Cuando un tratamiento entraña **probablemente un alto riesgo**, hay que hacer una **evaluación de impacto relativa a la protección de datos** (EIPD, art. 35) **antes** de empezar. Orientan la decisión:

- Los supuestos del art. 35.3: elaboración de perfiles con efectos jurídicos, categorías especiales a gran escala, observación sistemática de zonas públicas a gran escala.
- La **lista de tratamientos que requieren EIPD** publicada por la AEPD; como regla práctica, si se cumplen **dos o más** de sus criterios (perfiles, datos sensibles, gran escala, personas vulnerables, nuevas tecnologías, cruce de datos…), hace falta EIPD.

Una EIPD describe el tratamiento, evalúa su **necesidad y proporcionalidad**, analiza los riesgos y define las **medidas** para reducirlos. Si el riesgo residual sigue siendo alto, hay que **consultar a la AEPD** antes de tratar (art. 36). La herramienta **Gestiona RGPD** de la AEPD guía el registro, el análisis de riesgos y la EIPD.

## 5. Medidas para reducir los riesgos

| Riesgo | Medidas |
|---|---|
| Acceso no autorizado | Control de acceso por perfiles, MFA, registro de accesos, cifrado |
| Filtración por un proveedor | Contrato de encargado (art. 28), evaluación del proveedor, auditoría |
| Conservación excesiva | Política de plazos y borrado automático |
| Reutilización para otros fines | Separación de bases de datos, seudonimización, formación |
| Pérdida de datos | Copias de seguridad cifradas y probadas |
| No atender derechos | Procedimiento con plazos y herramienta de tickets |
| Brecha de seguridad | Procedimiento de gestión: **notificar a la AEPD en 72 horas** (art. 33) y a las personas si hay **alto riesgo** (art. 34) |

> [!TIP]
> La gestión técnica de una brecha (detectar, contener, investigar y notificar) se practica en [Incidentes de ciberseguridad, UD05](https://lorenalresusta.github.io/Incidentes-Seguridad/ud05-notificacion/ud05-teoria/).

## 6. El delegado de protección de datos

El **delegado de protección de datos** (DPD, arts. 37 a 39 del RGPD y 34 a 37 de la LOPDGDD) es la figura que **asesora y supervisa** el cumplimiento en protección de datos.

| Aspecto | Qué establece |
|---|---|
| **Obligatorio** | En el sector público; cuando la actividad principal implica observación habitual y sistemática a gran escala o categorías especiales a gran escala; y en la lista del art. 34 de la LOPDGDD: centros docentes, entidades financieras y aseguradoras, operadores de telecomunicaciones, prestadores de servicios de la sociedad de la información que elaboren **perfiles a gran escala**, centros sanitarios, empresas de seguridad privada, distribuidoras de energía, publicidad y prospección comercial a gran escala… |
| **Funciones** | Informar y asesorar al responsable y a la plantilla; **supervisar** el cumplimiento (formación, auditorías); asesorar sobre las EIPD; **cooperar** con la AEPD y ser su punto de contacto; atender a las personas interesadas |
| **Garantías** | Independencia, no recibir instrucciones sobre sus funciones, no ser destituido por desempeñarlas, recursos suficientes, acceso a los datos, **sin conflicto de intereses** (no puede ser, por ejemplo, el responsable de sistemas que decide los tratamientos) |
| **Perfil** | Conocimientos de Derecho y de la práctica en protección de datos; puede ser interno o externo. La AEPD tiene un **esquema de certificación** de DPD |
| **Comunicación** | Su nombramiento se comunica a la AEPD y sus datos de contacto se publican |

## 7. Sanciones

Las multas del RGPD llegan a **20 millones de euros o el 4 % de la facturación mundial anual** (la cifra mayor) por infringir principios, bases o derechos, y a **10 millones o el 2 %** por otras obligaciones, como las de seguridad o el DPD. La AEPD publica todas sus resoluciones: son la mejor forma de aprender qué se sanciona.

{{< caso titulo="1 200 millones por enviar datos a Estados Unidos: Meta" fuente="Wikipedia · Max Schrems" url="https://en.wikipedia.org/wiki/Max_Schrems" >}}
En mayo de 2023 la autoridad irlandesa de protección de datos impuso a **Meta** (Facebook) la mayor multa de la historia del RGPD: **1 200 millones de euros**, por seguir transfiriendo datos de usuarios europeos a EE. UU. con cláusulas contractuales tipo cuando, tras la sentencia *Schrems II*, no podían garantizar una protección equivalente frente a la vigilancia estadounidense. Todo empezó con la denuncia de un estudiante de Derecho austriaco, **Max Schrems**, en 2013. Dos meses después de la multa, la UE aprobó el nuevo **Marco de Privacidad de Datos UE-EE. UU.**
{{< /caso >}}

{{< caso titulo="6 millones a un banco español por la información y el consentimiento" fuente="AEPD · Resoluciones (CaixaBank, 2021)" url="https://www.aepd.es/informes-y-resoluciones/resoluciones" >}}
En enero de 2021 la **AEPD** multó a **CaixaBank** con **6 millones de euros**, entonces la mayor sanción impuesta en España, por **no informar con claridad** a sus clientes de cómo trataba sus datos y por obtener consentimientos para hacer perfiles comerciales que **no eran válidos**. La lección para un informático: el texto de privacidad y las casillas del formulario no son «cosas de abogados»; si el sistema no las implementa bien, la base legal del tratamiento falla.
{{< /caso >}}

> [!TIP]
> **Ponte a prueba.** ¿Has terminado la unidad? Intenta ganar la medalla en el [juego](/ud04-datos/ud04-juego/): quiz, parejas y caza de errores.

## Para saber más

{{< recurso tipo="Docs" titulo="Guía para el cumplimiento del deber de informar y guías del RGPD" autor="AEPD" url="https://www.aepd.es/guias-y-herramientas/guias" desc="Todas las guías de la Agencia: responsables, encargados, cookies, videovigilancia, EIPD, privacidad desde el diseño." >}}
{{< recurso tipo="Docs" titulo="Gestiona RGPD" autor="AEPD" url="https://www.aepd.es/guias-y-herramientas/herramientas/gestiona2" desc="Herramienta para el registro de actividades, el análisis de riesgos y la EIPD." >}}
{{< recurso tipo="Docs" titulo="Directrices del Comité Europeo de Protección de Datos" autor="CEPD" url="https://www.edpb.europa.eu/our-work-tools/general-guidance/guidelines-recommendations-best-practices_es" desc="Interpretación común del RGPD en toda la UE." >}}

## Autoevaluación

{{< quiz >}}
- q: "¿Qué base de legitimación justifica tratar la dirección de envío de un pedido?"
  options: ["Consentimiento", "Ejecución de un contrato", "Interés vital", "Interés público"]
  answer: 1
  explain: "Sin la dirección no se puede cumplir el contrato de compraventa."
- q: "En el formulario de registro, la casilla «Quiero recibir ofertas» viene marcada. ¿Qué principio o artículo se incumple?"
  options: ["Exactitud", "Privacidad por defecto y consentimiento inequívoco", "Portabilidad", "Ninguno"]
  answer: 1
  explain: "El consentimiento requiere una acción afirmativa y la opción por defecto debe ser la más protectora."
- q: "¿Cuándo es obligatoria una EIPD?"
  options: ["Siempre", "Cuando el tratamiento entraña probablemente un alto riesgo para los derechos de las personas", "Solo en el sector público", "Solo si lo pide la AEPD"]
  answer: 1
  explain: "Art. 35 del RGPD y lista de la AEPD; se hace antes de empezar a tratar."
- q: "¿Puede el responsable de sistemas de MiTienda ser su delegado de protección de datos?"
  options: ["Sí, es lo más práctico", "No es recomendable: tendría conflicto de intereses al supervisar tratamientos que él mismo decide", "Solo si es abogado", "Solo en empresas públicas"]
  answer: 1
  explain: "El DPD no puede ocupar un puesto que le lleve a determinar los fines o medios del tratamiento."
- q: "MiTienda descubre una brecha de datos de clientes. ¿En qué plazo debe notificarla a la AEPD si supone un riesgo para las personas?"
  options: ["24 horas", "72 horas desde que tiene constancia", "Un mes", "No hay que notificar"]
  answer: 1
  explain: "Art. 33 del RGPD."
{{< /quiz >}}
