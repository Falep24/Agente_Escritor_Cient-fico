---
name: rubrica-evaluacion
description: Evalúa cuantitativamente el borrador del artículo científico frente a una matriz de cumplimiento de requisitos (skills 01 al 07) y genera un puntaje y lista de faltantes.
---

## Objetivo
Verificar de forma objetiva y medible si `borrador_documento.md` cumple todos los requisitos formales y cuantitativos definidos en `orquestador/plantilla_universidad.md` y en los skills `01` al `07`.

## Matriz de evaluación (Escala vigesimal: 0 a 20 puntos)
Evalúa cada criterio con rigor y asigna puntaje:
1. **Resumen y Abstract (3 pts):** Incluye los 5 elementos obligatorios, español e inglés, 4–5 palabras clave, sin citas y $\le 150$ palabras por idioma.
2. **Introducción (4 pts):** Estructura de embudo, objetivo claro y mínimo 10 autores distintos citados.
3. **Metodología (3 pts):** Enfoque, diseño, muestra/datos, instrumentos y procedimiento en tiempo pasado e impersonal, sin resultados.
4. **Resultados (3 pts):** Hallazgos objetivos, tablas en formato escogido por el usuario; referenciadas en texto, sin interpretaciones ni citas externas.
5. **Discusión (3 pts):** Contraste explícito con los autores de la Introducción, implicaciones y limitaciones.
6. **Conclusiones (2 pts):** Responden directamente a los objetivos sin introducir datos nuevos ni citas.
7. **Referencias (2 pts):** Aplica estrictamente las reglas de citación, tablas, figuras y referencias definidas en orquestador/normas/apa7.md o orquestador/normas/ieee.md, según la norma registrada en la configuración inicial de borrador_documento.md.

## Formato de salida obligatorio
1. **Tabla de calificación en Markdown** con columnas: `Sección | Puntaje Máx. | Puntaje Obtenido | Estado (Cumple / Parcial / No cumple) | Observación`.
2. **Puntaje total:** `X / 20`.
3. **Lista priorizada de faltantes:** Acciones puntuales requeridas para alcanzar 20/20.