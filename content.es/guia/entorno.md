---
title: "Herramientas y fuentes"
weight: 4
bookToc: true
---

# Herramientas y fuentes

Este módulo es sobre todo de **lectura, análisis y redacción**: la herramienta principal es el **texto de la norma**. Aun así, hay tres prácticas técnicas (configuración de una herramienta corporativa, vigilancia automática del BOE y comprobación de controles) y todo se entrega en un repositorio con **Markdown**.

## 1. Dónde se consulta la normativa

| Fuente | Qué contiene | Consejo |
|---|---|---|
| [BOE · Legislación consolidada](https://www.boe.es/buscar/legislacion.php) | Leyes y reglamentos españoles con **todas sus modificaciones** incorporadas | Cita siempre el texto **consolidado** y la fecha de la versión que lees |
| [BOE · Códigos electrónicos](https://www.boe.es/biblioteca_juridica/codigos/) | Recopilaciones temáticas gratuitas, entre ellas la de **Derecho de la Ciberseguridad** y la de **Protección de Datos** | Descargables en PDF y ePub; se actualizan con cada cambio |
| [BOE · Datos abiertos](https://www.boe.es/datosabiertos/) | API con el sumario diario del BOE | La usas en la [práctica 5.2](/ud05-ciberseguridad/ud05-practicas/) |
| [DOGV](https://dogv.gva.es/) | Diario Oficial de la Generalitat Valenciana | Normas autonómicas (por ejemplo, el currículo de este curso) |
| [EUR-Lex](https://eur-lex.europa.eu/) | Reglamentos y directivas de la UE, con versión consolidada | El RGPD es el Reglamento (UE) 2016/679 |
| [CENDOJ](https://www.poderjudicial.es/search/indexAN.jsp) | Buscador de sentencias de los tribunales españoles | Busca por número de resolución, por ejemplo «STS 154/2016» |
| [AEPD](https://www.aepd.es/) | Guías, resoluciones de sanciones, herramientas (Facilita RGPD, Gestiona RGPD) | Las resoluciones son públicas y son la mejor «jurisprudencia» práctica |
| [CCN · ENS](https://ens.ccn.cni.es/) | Esquema Nacional de Seguridad, guías CCN-STIC | La serie 800 trata del ENS |
| [INCIBE · Empresas](https://www.incibe.es/empresas) | Guías de cumplimiento para pymes y la línea 017 | Muy útil para organizaciones pequeñas |

> [!IMPORTANT]
> Las normas se modifican con frecuencia. Antes de citar un artículo, comprueba en el BOE la fecha de la **última actualización** del texto consolidado y anótala en tu trabajo: «Ley Orgánica 3/2018, texto consolidado a fecha …».

## 2. Software

| Herramienta | Para qué | Unidad |
|---|---|---|
| **Git y un repositorio** (GitHub, GitLab o Gitea del centro) | Entregar los documentos del sistema de cumplimiento con historial de cambios | Todas |
| **Markdown y Mermaid** | Redactar políticas, procedimientos y diagramas | Todas |
| **Hoja de cálculo** (LibreOffice Calc) o **Python 3** | Matrices de riesgos | UD02, UD03, UD04 |
| **Docker Engine y Docker Compose** en una máquina Debian 13 | Desplegar Nextcloud y configurarlo con privacidad por defecto | UD04 |
| **Herramientas de la AEPD**: Facilita RGPD y Gestiona RGPD | Registro de actividades, análisis de riesgos y evaluación de impacto | UD04 |
| **Python 3** con la biblioteca estándar | Vigilar el BOE de forma automática | UD05 |

La máquina de la UD04 y la UD05 puede ser cualquier Debian 13 con 2 GB de RAM y Docker. Si haces el módulo junto con **Incidentes de ciberseguridad**, usa la máquina `web` (192.168.56.31) de su [laboratorio](https://lorenalresusta.github.io/Incidentes-Seguridad/guia/entorno/).

## 3. Normas de trabajo

- Los datos de MiTienda son **ficticios**. No uses datos personales reales en ninguna práctica, tampoco los tuyos.
- Cita la fuente de cada obligación: norma, artículo y fecha de la versión consultada.
- Los textos legales se **enlazan**, no se copian enteros: tu trabajo es explicar qué significan para la organización.
