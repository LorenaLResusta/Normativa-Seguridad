---
title: "UD05 · Prácticas"
weight: 2
bookToc: true
---

# UD05 · Prácticas

{{< ra "RA5:a,b,c,d,e" >}}

| Práctica | Tipo | Nivel | Horas | CE principales |
|---|---|---|--:|---|
| [5.1 El plan de revisiones normativas](#práctica-51--el-plan-de-revisiones-normativas) | Proyecto | ●○○ | 1 | RA5: a, d |
| [5.2 Vigilancia automática del BOE](#práctica-52--vigilancia-automática-del-boe) | Guiada | ●●○ | 1 | RA5: b |
| [5.3 Aplicabilidad y controles: ENS, NIS2 y CRA](#práctica-53--aplicabilidad-y-controles-ens-nis2-y-cra) | Proyecto | ●●● | 1 | RA5: c, d, e |
| **Total** | | | **3 h** | |

Plantillas y scripts de la unidad:

{{< descarga "recursos/ud05/plantillas-ciberseguridad.md" >}}
{{< descarga "recursos/ud05/vigilar-boe.py" >}}
{{< descarga "recursos/ud05/claves.txt" >}}
{{< descarga "recursos/ud05/comprobar-controles.sh" >}}

---

## Práctica 5.1 · El plan de revisiones normativas

{{< practica num="5.1" tipo="Proyecto" duracion="1 h" nivel="1" ra="RA5: a, d" entorno="Markdown · BOE · EUR-Lex" entrega="05-ciberseguridad/plan-revisiones.md" >}}

#### Objetivo

Establecer cómo, cada cuánto y quién revisa en MiTienda la normativa, la jurisprudencia y los criterios de las autoridades.

#### Enunciado

1. Completa la tabla de fuentes de la plantilla. Para cada fuente, averigua **qué mecanismo de aviso ofrece** (por ejemplo: «Mi BOE» permite alertas por correo; EUR-Lex tiene alertas en *Mi EUR-Lex*; la AEPD tiene boletín) y anota el enlace.
2. Define los **criterios de relevancia**: palabras clave y sectores. Llévalos al fichero `claves.txt` que usarás en la 5.2.
3. Define los **disparadores extraordinarios** de revisión (contrato nuevo, incidente, sanción a una empresa parecida…).
4. Conecta el plan con lo que ya tienes: cada norma nueva que aplique debe acabar en el **inventario** (UD02) y, si crea riesgos, en la **matriz**.
5. Al terminar la 5.3, vuelve a este documento y anota en el **registro de cambios** las modificaciones que la nueva normativa haya hecho necesarias en el plan.

#### Comprobación

- [ ] Cada fuente tiene frecuencia, responsable y lugar de registro.
- [ ] El plan incluye jurisprudencia y criterios de autoridades, no solo leyes.
- [ ] El registro de cambios tiene al menos una entrada derivada de la 5.3.

---

## Práctica 5.2 · Vigilancia automática del BOE

{{< practica num="5.2" tipo="Guiada" duracion="1 h" nivel="2" ra="RA5: b" entorno="Python 3 (biblioteca estándar) · API de datos abiertos del BOE · cron" entrega="05-ciberseguridad/registro-normativo.csv + análisis" >}}

#### Objetivo

Detectar normativa nueva consultando una base de datos jurídica de forma automática, siguiendo el plan de revisiones.

#### Desarrollo

1. Lee el script `vigilar-boe.py`. Consulta la API de datos abiertos del BOE (`/datosabiertos/api/boe/sumario/AAAAMMDD`), recorre todas las disposiciones del día y se queda con las que contienen alguna palabra clave en el título, sin distinguir mayúsculas ni tildes.
2. Pruébalo con el día de hoy y con un intervalo:

   ```bash
   python3 vigilar-boe.py
   python3 vigilar-boe.py --claves claves.txt 2026-12-01 2026-12-16
   ```

3. Lanza la búsqueda del **último mes** guardando el resultado en el registro:

   ```bash
   python3 vigilar-boe.py --claves claves.txt --registro registro-normativo.csv 2026-11-16 2026-12-16
   ```

   El registro no repite disposiciones aunque lo ejecutes varias veces.
4. Abre el CSV y, para cada disposición, completa las columnas `aplica` (sí/no), `motivo` y `accion`. Descarta con motivo las que no afectan a MiTienda (por ejemplo, un nombramiento o una norma de otro sector).
5. **Prueba con una norma conocida**: busca el día en que se publicó el RD 311/2022 (el ENS, BOE del 4 de mayo de 2022) y comprueba que el script lo detecta. Si no aparece, ajusta tus palabras clave.
6. **Automatízalo** en el servidor de MiTienda con una tarea `cron` diaria que añada las coincidencias al registro:

   ```bash
   crontab -e
   # 08:30 de lunes a sábado
   30 8 * * 1-6  cd /opt/vigilancia && /usr/bin/python3 vigilar-boe.py --claves claves.txt --registro registro-normativo.csv >> vigilancia.log 2>&1
   ```

#### Comprobación

- [ ] El script detecta el ENS el día de su publicación.
- [ ] Todas las filas del registro tienen decidido si aplican y por qué.
- [ ] La tarea `cron` está programada y deja registro de cada ejecución.

#### Errores habituales

- Palabras clave demasiado genéricas («seguridad», «datos») llenan el registro de ruido; demasiado concretas se pierden normas. Ajusta con los resultados del mes.
- El título no lo dice todo: una ley de presupuestos puede modificar la LOPDGDD en una disposición final. Por eso el plan incluye también los **avisos de modificación** del BOE sobre las normas del inventario.

#### Ampliación

Modifica el script para que también busque en el **DOGV** o para que envíe un resumen por correo o a un canal de Mattermost (como en la UD06 de [Integración continua](https://lorenalresusta.github.io/Integracion-Continua/)).

---

## Práctica 5.3 · Aplicabilidad y controles: ENS, NIS2 y CRA

{{< practica num="5.3" tipo="Proyecto" duracion="1 h" nivel="3" ra="RA5: c, d, e" entorno="Markdown · Debian 13 · Bash" entrega="05-ciberseguridad/aplicabilidad.md · controles.md · informe de controles" >}}

#### Objetivo

Analizar si las normas de ciberseguridad aplican a MiTienda, decidir qué controles necesita y comprobar que están implantados.

#### Enunciado

1. **Aplicabilidad.** Completa la tabla de la plantilla para el ENS, NIS, NIS2, CRA, DORA y la Ley 8/2011. Ten en cuenta los datos de MiTienda (42 personas, 8 M€, tienda en línea, contrato con el Ayuntamiento) y responde también a estas variantes:
   - ¿Y si MiTienda llegara a 60 personas? (Pista: ¿es un «mercado en línea» del anexo II de NIS2 o una tienda que vende sus propios productos?)
   - ¿Y si empezara a vender un **pulsómetro con aplicación móvil** de marca propia?
2. **Categorización ENS** de la tienda municipal: valora las cinco dimensiones y deduce la categoría. Justifica cada nivel con un ejemplo de incidente.
3. **Controles.** Completa el extracto de la declaración de aplicabilidad con las seis medidas de la plantilla: control concreto, evidencia, responsable y cómo se verifica.
4. **Verificación técnica.** En el servidor de la tienda (una máquina Debian 13 del laboratorio), ejecuta:

   ```bash
   sudo ./comprobar-controles.sh
   ```

   El script **no cambia nada**: lee la configuración y genera un informe en Markdown con la medida ENS, el control, el resultado y la evidencia. Corrige al menos **tres** controles que fallen (configuración de SSH, `unattended-upgrades`, `auditd`, cortafuegos con nftables…), vuelve a ejecutarlo y entrega los dos informes.
5. **Actualiza el plan**: añade al registro de cambios de la 5.1 lo que hayas tenido que modificar (por ejemplo: «se añade el seguimiento del Diario Oficial de la UE para actos de ejecución del CRA»).

#### Comprobación

- [ ] Cada decisión de aplicabilidad cita artículos y datos de la empresa.
- [ ] La categoría ENS es coherente con la valoración de las dimensiones (la categoría es la del nivel más alto).
- [ ] El segundo informe tiene al menos tres controles más en verde que el primero.

#### Ampliación

Amplía `comprobar-controles.sh` con dos controles más del anexo II del ENS (por ejemplo, que los certificados TLS del servidor no caduquen en menos de 30 días o que no haya cuentas sin contraseña) y documenta a qué medida corresponde cada uno.
