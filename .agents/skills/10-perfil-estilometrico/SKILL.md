---
name: perfil-estilometrico
description: Analiza artículos científicos históricos (anteriores a 2022) en corpus_estilo/ para extraer patrones reales de redacción humana y generar la guía accionable orquestador/guia_estilo.md.
---

## Objetivo
Extraer la huella estilométrica de textos académicos redactados por humanos antes del auge de los LLM (pre-2022) para que los skills de redacción (`01` al `06`) reproduzcan un ritmo natural, sobrio y técnico, reduciendo patrones sintéticos detectables por herramientas como Turnitin.

## Entrada requerida
- Lee todos los archivos `.txt` o `.md` ubicados en la carpeta `corpus_estilo/`.
- Si la carpeta está vacía o contiene menos de 2 textos, detente y solicita al usuario agregar entre 2 y 5 artículos (o fragmentos extensos) publicados antes de 2022 en formato `.txt` o `.md`.

## Dimensiones de análisis obligatorio
Analiza el corpus histórico y extrae reglas concretas en estas cinco áreas:

1. **Ritmo sintáctico y explosividad (*Burstiness*):**
   - Calcula la variación típica de longitud de oraciones en el corpus (ej. mezcla real de oraciones cortas de 8–14 palabras con oraciones compuestas de 22–35 palabras).
   - Define una regla explícita para evitar párrafos donde todas las oraciones tengan la misma extensión.
2. **Arquitectura de párrafos:**
   - Identifica cuántas oraciones suele tener cada párrafo y cómo abre las ideas (directo al dato o concepto, sin rodeos introductorios).
   - Prohíbe el patrón sintético de cerrar cada párrafo con una frase redundante de "auto-resumen" (ej. *"Esto demuestra la gran importancia de..."*).
3. **Conectores y transiciones reales:**
   - Extrae los conectores lógicos sobrios que predominan en el corpus (ej. *sin embargo*, *por consiguiente*, *en contraste*, *no obstante*, *dado que*).
   - Limita la densidad de conectores para evitar que cada oración empiece con un adverbio o transición forzada.
4. **Registro y cautela epistémica:**
   - Identifica la voz dominante (tercera persona impersonal, pasiva refleja) y los verbos académicos propios del área (*sugiere*, *evidencia*, *corrobora*, *difiere*, *indica*).
5. **Lista negra (*Anti-clichés de IA*):**
   - Incluye explícitamente expresiones y estructuras prohibidas durante la redacción:
     - Frases infladas o vacías (*"en el vertiginoso panorama actual"*, *"juega un papel crucial"*, *"es fundamental destacar"*, *"profundizar en"*, *"un testimonio de"*, *"un tapiz de"*, *"arroja luz sobre"*).
     - Tríadas simétricas repetitivas (*"eficiente, escalable y robusto"* en varios párrafos).
     - Abuso de listas con viñetas en secciones que requieren prosa académica continua (como Introducción o Discusión).
     - Uso excesivo de guiones largos (`—`) o dos puntos para explicar cada idea.

## Salida obligatoria
Crea o sobrescribe el archivo **`orquestador/guia_estilo.md`** con estas cuatro secciones breves y verificables:
1. `## Reglas de Ritmo y Sintaxis` (con rangos de palabras y variación obligatoria).
2. `## Registro y Conectores Preferidos` (extraídos del corpus).
3. `## Patrones de Párrafo` (cómo abrir, desarrollar y cerrar ideas).
4. `## Lista Negra Estricta (Prohibido usar)` (muletillas y estructuras sintéticas bloqueadas).

## Restricciones estrictas
- **Cero plagio temático:** Extrae únicamente forma, sintaxis y estilo. Queda estrictamente prohibido copiar oraciones, datos, resultados, citas o ideas de `corpus_estilo/` hacia `borrador_documento.md`.
- **Reglas medibles:** No escribas consejos vagos como *"escribe de forma natural"*; redacta restricciones concretas que los skills `01` al `06` puedan aplicar y `09-auditoria-documento` pueda verificar.