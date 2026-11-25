# Agente Académico: Redactor y Auditor de Artículos Científicos

Sistema agéntico modular diseñado para redactar, evaluar y auditar **artículos científicos** bajo la estructura **IMRyD** y normas **APA 7.ª edición**, utilizando **Google Antigravity** y arquitectura de **Agent Skills** con carga bajo demanda (*Progressive Disclosure*).

## Arquitectura del Sistema

El proyecto separa la lógica de control de las reglas de redacción siguiendo un diseño modular:

* **Orquestador (`GEMINI.md`):** Define el rol del agente, las reglas globales (como la política estricta anti-alucinación) y el orden de ejecución del *pipeline*.
* **Plantilla institucional (`orquestador/plantilla_universidad.md`):** Centraliza la estructura oficial exigida para el artículo científico.
* **9 Skills especializados (`.agents/skills/`):** Módulos independientes en Markdown que el agente carga únicamente cuando necesita ejecutar una sección específica.

### Estructura del repositorio

```text
proyecto-agente-academico/
├── GEMINI.md                                  # Agente orquestador y pipeline
├── README.md                                  # Documentación del proyecto
├── .gitignore                                 # Exclusiones de archivos temporales
├── orquestador/
│   └── plantilla_universidad.md               # Estructura oficial IMRyD / APA 7
└── .agents/
    └── skills/
        ├── 01-abstract-resumen/SKILL.md       # Resumen y Abstract (<= 150 palabras)
        ├── 02-introduccion/SKILL.md           # Introducción (mín. 10 autores APA 7)
        ├── 03-metodologia/SKILL.md            # Enfoque, diseño, muestra y proceso
        ├── 04-resultados/SKILL.md             # Hallazgos objetivos y tablas APA 7
        ├── 05-discusion/SKILL.md              # Contraste con antecedentes y límites
        ├── 06-conclusiones/SKILL.md           # Cierre alineado a objetivos
        ├── 07-referencias/SKILL.md            # Listado bibliográfico APA 7 (1:1)
        ├── 08-rubrica-evaluacion/SKILL.md     # Matriz de evaluación de requisitos
        └── 09-auditoria-documento/SKILL.md    # Auditoría integral y coherencia