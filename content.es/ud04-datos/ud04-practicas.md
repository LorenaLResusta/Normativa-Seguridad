---
title: "UD04 · Prácticas"
weight: 2
bookToc: true
---

# UD04 · Prácticas

{{< ra "RA4:a,b,c,d,e,f,g" >}}

| Práctica | Tipo | Nivel | Horas | CE principales |
|---|---|---|--:|---|
| [4.1 Registro de actividades de tratamiento](#práctica-41--registro-de-actividades-de-tratamiento) | Guiada | ●●○ | 1,5 | RA4: a, b |
| [4.2 Privacidad desde el diseño de una nueva función](#práctica-42--privacidad-desde-el-diseño-de-una-nueva-función) | Proyecto | ●●○ | 1 | RA4: c |
| [4.3 Nextcloud con privacidad por defecto](#práctica-43--nextcloud-con-privacidad-por-defecto) | Guiada | ●●○ | 1,5 | RA4: d |
| [4.4 Análisis de riesgos y EIPD](#práctica-44--análisis-de-riesgos-y-eipd) | Proyecto | ●●● | 1,5 | RA4: e, f |
| [4.5 El delegado de protección de datos](#práctica-45--el-delegado-de-protección-de-datos) | Autónoma | ●○○ | 0,5 | RA4: g |
| **Total** | | | **6 h** | |

Plantillas y ficheros de la unidad:

{{< descarga "recursos/ud04/plantillas-datos.md" >}}
{{< descarga "recursos/ud04/nextcloud/compose.yaml" >}}
{{< descarga "recursos/ud04/nextcloud/env.ejemplo" >}}
{{< descarga "recursos/ud04/nextcloud/privacidad-por-defecto.sh" >}}

---

## Práctica 4.1 · Registro de actividades de tratamiento

{{< practica num="4.1" tipo="Guiada" duracion="1,5 h" nivel="2" ra="RA4: a, b" entorno="RGPD · LOPDGDD · Facilita RGPD o Gestiona RGPD (AEPD)" entrega="04-datos/rat.md" >}}

{{< ilustra id="ud04-p-registro" alt="Las preguntas de cada fila del registro de actividades: qué datos, de quién, para qué, con qué base legal, a quién se dan y cuánto tiempo se guardan." pie="Seis preguntas por cada tratamiento." >}}

#### Objetivo

Elaborar el registro de actividades de tratamiento (RAT) de MiTienda, identificando la base legal de cada tratamiento y las transferencias internacionales.

#### Desarrollo

1. **Fuentes.** Abre el RGPD en EUR-Lex y la LOPDGDD en el BOE (texto consolidado). Anota en el documento la fecha de la versión consultada y localiza los artículos 5, 6, 9, 13, 28, 30 y 44 a 49 del RGPD y 7, 34 y 87 a 91 de la LOPDGDD.
2. **Identifica los tratamientos** de MiTienda. Como mínimo: clientes y pedidos, boletín comercial, atención al cliente, videovigilancia del almacén, nóminas y gestión de la plantilla, selección de personal, canal interno de información y la tienda del Ayuntamiento (aquí MiTienda es **encargada**).
3. Para cada uno, completa la ficha del RAT con la plantilla: finalidad, **base de legitimación** (art. 6 y, si hay categorías especiales, art. 9), categorías de personas y de datos, destinatarios, **transferencias internacionales** y su garantía, plazo de conservación y medidas de seguridad.
4. **Transferencias.** La herramienta de correo masivo de la agencia de marketing es estadounidense. Averigua en la web del [Data Privacy Framework](https://www.dataprivacyframework.gov/list) si una empresa de este tipo podría estar adherida y qué garantía usarías si no lo está.
5. Opcional: introduce dos tratamientos en **Facilita RGPD** o en **Gestiona RGPD** y compara su resultado con tu ficha.

#### Comprobación

- [ ] Ningún tratamiento usa el consentimiento cuando la base real es el contrato o una obligación legal.
- [ ] Los plazos de conservación están justificados (por ejemplo, la normativa fiscal obliga a conservar facturas).
- [ ] El tratamiento del Ayuntamiento está en un apartado propio de **encargado** (art. 30.2).

#### Errores habituales

- Poner «consentimiento» en todo: si la persona retira el consentimiento para los datos de su pedido, ¿se cancela el envío? Entonces la base era el contrato.
- Olvidar que la **IP** y las imágenes de las cámaras también son datos personales.

---

## Práctica 4.2 · Privacidad desde el diseño de una nueva función

{{< practica num="4.2" tipo="Proyecto" duracion="1 h" nivel="2" ra="RA4: c" entorno="Markdown · Mermaid" entrega="04-datos/pbd-recomendaciones.md" >}}

#### Objetivo

Establecer los requisitos de privacidad de una nueva funcionalidad antes de desarrollarla.

#### Enunciado

Marketing quiere lanzar «**Tu entrenador**»: a partir del historial de compras y de la información que el cliente dé voluntariamente (deportes que practica, nivel, objetivos, **lesiones**), la tienda recomendará productos y enviará planes de entrenamiento.

1. Dibuja el **flujo de datos** en Mermaid: qué datos entran, dónde se guardan, quién accede, a qué proveedores salen y cuándo se borran.
2. Identifica los **problemas**: ¿hay categorías especiales? ¿qué base de legitimación usarías para cada dato? ¿se elaboran perfiles?
3. Aplica las **ocho estrategias** de la AEPD: al menos un requisito concreto y verificable por estrategia (por ejemplo, «Separar: los datos de lesiones se guardan en una tabla distinta, cifrada, accesible solo por el servicio de recomendaciones»).
4. Define la **configuración por defecto** de la función para un cliente nuevo.
5. Decide si «Tu entrenador» necesita **EIPD** (lo harás en la 4.4) y justifícalo con la lista de la AEPD.

#### Comprobación

- [ ] Cada requisito se puede comprobar en una prueba (no vale «se protegerán los datos»).
- [ ] La función funciona sin pedir datos de salud; pedirlos es opcional y con consentimiento explícito.

---

## Práctica 4.3 · Nextcloud con privacidad por defecto

{{< practica num="4.3" tipo="Guiada" duracion="1,5 h" nivel="2" ra="RA4: d" entorno="Debian 13 · Docker Compose · Nextcloud 35 (imagen stable) · MariaDB LTS" entrega="04-datos/nextcloud.md + evidencias" >}}

#### Objetivo

Configurar una herramienta corporativa para que cumpla, por defecto, los principios de minimización, limitación del plazo e integridad y confidencialidad.

#### Desarrollo

1. En una máquina con Docker (la `web` del laboratorio de Incidentes sirve), crea una carpeta con los tres ficheros descargables y prepara las variables:

   ```bash
   mkdir nextcloud && cd nextcloud
   # copia aquí compose.yaml, env.ejemplo y privacidad-por-defecto.sh
   cp env.ejemplo .env
   nano .env            # cambia las tres contraseñas y añade la IP de la máquina
   docker compose up -d
   docker compose logs -f app   # espera a «apache2 -D FOREGROUND» (1-2 minutos)
   ```

2. Entra en `http://IP:8080` con el usuario administrador y comprueba la **configuración de fábrica**: crea un usuario `ana`, comparte un fichero con un enlace público y fíjate en que el enlace **no caduca** y **no tiene contraseña**, y en que al compartir aparecen los nombres de todos los usuarios.
3. Lee el script `privacidad-por-defecto.sh`: cada ajuste lleva su motivo. Relaciona cada uno con un principio del art. 5 o con el art. 25 del RGPD.
4. Aplícalo y guarda la salida como evidencia:

   ```bash
   chmod +x privacidad-por-defecto.sh
   ./privacidad-por-defecto.sh | tee evidencias/nextcloud-config.txt
   ```

   Si la máquina no tiene salida a Internet, la instalación del segundo factor fallará: el script lo indica y continúa.
5. Repite la prueba del paso 2: el enlace nuevo debe exigir **contraseña** y **caducar en 7 días** como máximo, y el diálogo de compartir no debe sugerir usuarios.

   También puedes comprobarlo con la API de Nextcloud. Intentar crear un enlace público (`shareType=3`) sin contraseña debe fallar:

   ```bash
   curl -s -u admin -H "OCS-APIRequest: true" -X POST \
     "http://IP:8080/ocs/v2.php/apps/files_sharing/api/v1/shares?format=json" \
     -d path=/Readme.md -d shareType=3
   # {"ocs":{"meta":{"status":"failure","statuscode":403,"message":"Passwords are enforced for link and mail shares"} ...
   ```
6. En `nextcloud.md`, escribe una tabla con: ajuste, valor de fábrica, valor aplicado, principio del RGPD y cómo lo has comprobado.

#### Comprobación

- [ ] Un enlace público sin contraseña ya no se puede crear.
- [ ] La papelera y las versiones tienen plazo de borrado.
- [ ] La evidencia no contiene ninguna contraseña.

#### Errores habituales

- Al activar el **cifrado en el servidor** (aplicación *encryption*) sin entenderlo se pueden perder ficheros: protege frente a un almacenamiento externo comprometido, no frente a quien administra el servidor. En esta práctica no se activa; explica en tu documento por qué.
- `Trusted domain error` al entrar: falta la IP en `NC_DOMAINS` del `.env`. Corrígelo con `docker compose exec -u www-data app php occ config:system:set trusted_domains 1 --value=IP`.

#### Ampliación

Configura el mismo principio en otra herramienta corporativa que conozcas (Microsoft 365, Google Workspace, Mattermost…): plazos de retención, enlaces externos y perfiles. Haz la misma tabla.

---

## Práctica 4.4 · Análisis de riesgos y EIPD

{{< practica num="4.4" tipo="Proyecto" duracion="1,5 h" nivel="3" ra="RA4: e, f" entorno="Gestiona RGPD (AEPD) o plantilla · Python 3 (riesgos.py de la UD02)" entrega="04-datos/riesgos.md · 04-datos/eipd-entrenador.md" >}}

#### Objetivo

Analizar los riesgos para las personas de los tratamientos de MiTienda, hacer la EIPD de «Tu entrenador» y definir las medidas.

#### Enunciado

1. **Análisis de riesgos** de tres tratamientos del RAT (clientes y pedidos, videovigilancia y boletín). Para cada uno, identifica al menos cuatro amenazas para las personas, valóralas con el `riesgos.py` de la [UD02](/ud02-sistema/ud02-practicas/) y propón medidas.
2. **EIPD de «Tu entrenador»** con la estructura de la plantilla:
   - Descripción sistemática del tratamiento (usa el flujo de la 4.2).
   - Necesidad y proporcionalidad: ¿se podría conseguir lo mismo con menos datos?
   - Riesgos para los derechos y libertades: inherentes y residuales.
   - Medidas técnicas y organizativas, con responsable y plazo.
   - Conclusión: ¿se puede tratar? ¿hay que consultar a la AEPD (art. 36)?
3. Las medidas deben **implantarse** en el resto del proyecto: añade las organizativas al manual (UD02) y las técnicas a la lista de requisitos de la 4.2.

#### Comprobación

- [ ] El riesgo se mide para las **personas**, no para MiTienda.
- [ ] Cada riesgo alto tiene medidas, y el residual está recalculado.
- [ ] La conclusión de la EIPD es coherente con el riesgo residual.

---

## Práctica 4.5 · El delegado de protección de datos

{{< practica num="4.5" tipo="Autónoma" duracion="0,5 h" nivel="1" ra="RA4: g" entorno="LOPDGDD · Markdown" entrega="04-datos/dpd.md" >}}

#### Objetivo

Describir las funciones del DPD y decidir si MiTienda está obligada a nombrarlo.

#### Enunciado

1. Lee el art. 37 del RGPD y el art. 34 de la LOPDGDD y decide si MiTienda **está obligada** a tener DPD. Ten en cuenta «Tu entrenador»: ¿cambia la respuesta si se lanza y hace perfiles de 90 000 clientes?
2. Redacta la **ficha del puesto** (aunque no sea obligatorio, MiTienda decide nombrarlo): funciones, dependencia, garantías, incompatibilidades y si será interno o externo. Explica por qué no puede serlo el responsable de sistemas ni el director de marketing.
3. Describe cómo se **comunica** el nombramiento a la AEPD y dónde se publican sus datos de contacto.
4. Haz una tabla de diferencias entre el **DPD**, el **responsable de cumplimiento** (UD01) y el **responsable de la seguridad de la información** (UD05).

#### Comprobación

- [ ] La decisión sobre la obligatoriedad cita los artículos aplicados.
- [ ] La ficha incluye las garantías del art. 38 del RGPD.
