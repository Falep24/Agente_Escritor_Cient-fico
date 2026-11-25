---
name: auditoria-integral
description: Realiza una auditoría integral de coherencia lógica, consistencia metodológica, trazabilidad de citas 1:1 y rigor académico sobre todo el artículo, emitiendo un dictamen final.
---

## Objetivo
Ejecutar una revisión cruzada de extremo a extremo sobre `borrador_documento.md` para detectar inconsistencias que una lista de verificación superficial no captura.

## Dimensiones de auditoría
1. **Matriz de coherencia interna:** Verifica alineación estricta entre *Título $\leftrightarrow$ Problema $\leftrightarrow$ Objetivos $\leftrightarrow$ Metodología $\leftrightarrow$ Resultados $\leftrightarrow$ Conclusiones*. Reporta si algún objetivo quedó sin respuesta o si alguna conclusión carece de sustento en Resultados.
2. **Auditoría de citas 1:1:** Cruza cada cita en el texto contra la sección de Referencias y reporta:
   - *Citas huérfanas* (aparecen en el texto, pero faltan en Referencias).
   - *Referencias fantasma* (aparecen en Referencias, pero nunca se citaron en el texto).
   Aplica estrictamente las reglas de citación, tablas, figuras y referencias definidas en orquestador/normas/apa7.md o orquestador/normas/ieee.md, según la norma registrada en la configuración inicial de borrador_documento.md.
3. **Consistencia numérica y terminológica:** Comprueba que las cifras del Resumen coincidan exactamente con las de Resultados y que las siglas se definan la primera vez que aparecen.
4. **Rigor académico y plantilla:** Verifica cumplimiento con `orquestador/plantilla_universidad.md`, tono impersonal y ausencia de contradicciones lógicas.
5. **Auditoría estilométrica (si existe `orquestador/guia_estilo.md`):** Verifica que el borrador respete la variación de longitud de oraciones y no contenga expresiones de la *Lista Negra Estricta*. Marca cada cliché de IA o párrafo monótono detectado como hallazgo menor (o crítico si es recurrente) indicando la línea exacta a reescribir.

## Formato de salida obligatorio
- **Dictamen final:** `APROBADO` (0 errores críticos) o `REQUIERE CORRECCIÓN`.
- **Hallazgos clasificados por severidad:**
  - **Críticos** (bloquean la aprobación; indican exactamente qué skill del `01` al `07` debe re-ejecutarse para corregirlo).
  - **Menores** (mejoras de redacción o estilo).
- **Instrucción al orquestador:** Si el dictamen es `REQUIERE CORRECCIÓN`, enumera los pasos exactos de corrección y solicita volver a ejecutar esta auditoría tras aplicarlos.