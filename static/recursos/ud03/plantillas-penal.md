# Plantillas de la UD03 · Normativa de ciberseguridad (5026)

Datos ficticios. Copia cada bloque en su fichero del repositorio `cumplimiento-mitienda`.

---

## 03-penal/mapa-riesgos-penales.md

| Id | Delito (art. CP y art. que lo atribuye a la empresa) | Actividad o área donde podría cometerse | Escenario concreto | Probabilidad (1-5) | Impacto (1-5) | Nivel | Controles existentes |
|---|---|---|---|---|---|---|---|
| P01 | Descubrimiento y revelación de secretos (197 y 197 quinquies) | Sistemas, atención al cliente | | | | | |

Delitos descartados (no aplican a la actividad de MiTienda) y por qué:

---

## 03-penal/controles.md

| Riesgo | Control | Tipo (preventivo / detectivo / correctivo) | Requisito del 31 bis.5 que cubre (1-6) | Responsable | Evidencia que genera | Frecuencia |
|---|---|---|---|---|---|---|

### Protocolo de acceso a los buzones y equipos de la plantilla
1. Quién puede pedirlo y por qué motivos
2. Quién lo autoriza
3. Cómo se hace (presencia, alcance mínimo, registro)
4. Qué se informa a la persona afectada

---

## 03-penal/canal-interno.md

1. Objeto y alcance (qué se puede comunicar y quién)
2. Cómo comunicar: canales (formulario web, correo, presencial), comunicaciones anónimas
3. Responsable del sistema y suplente
4. Tramitación: registro → acuse de recibo (7 días) → admisión → investigación → resolución (máx. 3 meses)
5. Garantías: confidencialidad, prohibición de represalias, presunción de inocencia y derecho a ser oído de la persona investigada
6. Protección de datos: quién accede, cuánto se conservan los datos
7. Canales externos (A.A.I.)
8. Libro-registro

```mermaid
flowchart LR
    R[Comunicación] --> A[Acuse<br/>≤ 7 días] --> AD{¿Se admite?}
    AD -- No --> AR[Archivo motivado]
    AD -- Sí --> I[Investigación] --> RES[Resolución<br/>≤ 3 meses]
```

---

## 03-penal/antisoborno.md

1. Compromiso y tolerancia cero
2. Definiciones (soborno público y privado, regalo, hospitalidad, pago de facilitación)
3. Regalos y hospitalidad

   | Valor | Qué hacer |
   |---|---|
   | Hasta … € | |
   | De … a … € | |
   | Más de … € | |
   | Durante una licitación o negociación | |

4. Relación con funcionarios y con el Ayuntamiento
5. Intermediarios y comerciales: diligencia debida
6. Controles financieros
7. Conflictos de interés: declaración anual
8. Formación y canal
9. Incumplimientos y sanciones
