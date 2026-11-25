---
name: referencias-apa7
description: Compila y formatea el listado de Referencias bibliográficas edición garantizando coincidencia exacta 1:1 con las citas del texto.
---

## Objetivo
Construir la lista completa de referencias bibliográficas al final del artículo cumpliendo estrictamente con las reglas seleccionadas por el usuario.

## Instrucciones
1. Recopila todas las fuentes citadas a lo largo de `borrador_documento.md` (especialmente Introducción y Discusión).
2. Aplica estrictamente las reglas de citación, tablas, figuras y referencias definidas en orquestador/normas/apa7.md o orquestador/normas/ieee.md, según la norma registrada en la configuración inicial de borrador_documento.md.

## Restricciones estrictas
- **Correspondencia 1:1 obligatoria:** Toda cita dentro del texto debe figurar en Referencias, y toda referencia listada debe estar citada al menos una vez en el texto.
- **Prohibido inventar metadatos:** Si falta un DOI, volumen, número de página o editorial en las fuentes entregadas por el usuario, marca el espacio como `[DATO FALTANTE: especificar DOI/páginas]` en lugar de fabricarlo.