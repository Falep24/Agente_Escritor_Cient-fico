# Agente Académico: Redactor, Estilista y Auditor de Artículos Científicos

Sistema agéntico modular diseñado para redactar, adaptar estilísticamente, evaluar y auditar **artículos científicos** bajo la estructura **IMRyD**, con soporte seleccionable para normas **APA 7.ª edición** e **IEEE**, ejecutado en **Google Antigravity** mediante arquitectura de **Agent Skills** (*Progressive Disclosure*).

---

## Inicio Rápido en 3 Pasos (Modo Plug & Play)

1. **Descarga o clona el repositorio:**
   ```bash
   git clone https://github.com/Falep24/Agente_Escritor_Cient-fico.git
   ```
2. *(Opcional, solo para exportación nativa a `.docx`)* **Instala la dependencia de Word:**
   ```bash
   pip install -r requirements.txt
   ```
   > **¿No tienes Python instalado?** No hay problema. El agente cuenta con un respaldo automático (**Plan B**) que genera `articulo_final.html` con estilos académicos compatibles con Microsoft Word sin requerir dependencias externas.
3. **Ejecuta el agente:**
   * Abre la carpeta raíz del proyecto en **Google Antigravity App** (o VS Code con la extensión de Antigravity).
   * Escribe **`Iniciar`** en el chat. El agente desplegará un menú interactivo para elegir: norma (**APA 7 / IEEE**), fuente de datos (`insumos/` o ingreso manual), análisis estilométrico pre-IA (`corpus_estilo/`) y modo de exportación a Word.

---

## Arquitectura del Proyecto

```text
proyecto-agente-academico/
├── GEMINI.md                                  # Agente orquestador, menú interactivo y pipeline
├── README.md                                  # Documentación del proyecto
├── requirements.txt                           # Dependencia opcional (python-docx)
├── .gitignore                                 # Exclusiones de archivos temporales de raíz
├── corpus_estilo/                             # Artículos pre-2022 (.txt/.md) para estilo humano
├── insumos/                                   # Fuentes de verdad del usuario
│   ├── estado_del_arte.md                     # Antecedentes y referencias reales (Deep Research)
│   └── datos_proyecto.md                      # Metodología, métricas y resultados reales
├── orquestador/
│   ├── plantilla_universidad.md               # Estructura oficial IMRyD
│   ├── guia_estilo.md                         # Generada dinámicamente por el skill 10
│   └── normas/
│       ├── apa7.md                            # Reglas estrictas de APA 7.ª edición
│       └── ieee.md                            # Reglas estrictas de formato IEEE
├── scripts/
│   └── exportar_word.py                       # Conversor Markdown -> Word (.docx) académico
├── tests/                                     # Pruebas de estrés y muestras de salida
│   ├── test_document.md                       # Borrador con errores sembrados para validar 08 y 09
│   └── test_article.docx                      # Ejemplo exportado con formato académico
└── .agents/
    └── skills/
        ├── 01-abstract-resumen/SKILL.md
        ├── 02-introduccion/SKILL.md
        ├── 03-metodologia/SKILL.md
        ├── 04-resultados/SKILL.md
        ├── 05-discusion/SKILL.md
        ├── 06-conclusiones/SKILL.md
        ├── 07-referencias/SKILL.md
        ├── 08-rubrica-evaluacion/SKILL.md
        ├── 09-auditoria-documento/SKILL.md
        └── 10-perfil-estilometrico/SKILL.md
```

---

## Catálogo de Skills (10 Módulos)

| # | Skill | Responsabilidad principal | Restricción clave | Estado |
|---|---|---|---|---|
| **01** | `abstract-y-resumen` | Sintetizar objetivo, metodología, resultado, conclusiones y recomendación. | Máximo **150 palabras** (ES/EN), conteo exacto y 4–5 palabras clave. | Completado |
| **02** | `introduccion-apa` | Redactar introducción con estructura de embudo. | Mínimo **10 autores** (APA 7 o IEEE); política estricta anti-alucinación. | Completado |
| **03** | `metodologia-cientifica` | Detallar enfoque, diseño, muestra, instrumentos y procedimiento. | Tiempo pasado, voz impersonal y sin adelantar resultados. | Completado |
| **04** | `resultados-objetivos` | Presentar hallazgos cuantitativos/cualitativos y tablas. | Tablas según norma elegida; sin interpretaciones ni citas externas. | Completado |
| **05** | `discusion-cientifica` | Contrastar hallazgos con los antecedentes, implicaciones y limitaciones. | Cita solo autores trazables; tono analítico y prudente. | Completado |
| **06** | `conclusiones-cientificas` | Responder directamente a cada objetivo planteado. | Concretas; prohibido introducir datos nuevos o citas. | Completado |
| **07** | `referencias-apa7` | Compilar referencias bibliográficas según norma activa (APA 7 o IEEE). | Coincidencia exacta 1:1; marca `[DATO FALTANTE]` en lugar de inventar. | Completado |
| **08** | `rubrica-evaluacion` | Calificar cumplimiento formal y cuantitativo en escala vigesimal (0–20). | Genera tabla de criterios, puntaje total y lista priorizada de faltantes. | Completado |
| **09** | `auditoria-integral` | Auditar coherencia lógica, citas 1:1, cifras y clichés estilométricos. | Emite dictamen (`APROBADO` / `REQUIERE CORRECCIÓN`) y dispara correcciones. | Completado |
| **10** | `perfil-estilometrico` | Analizar literatura histórica pre-2022 en `corpus_estilo/`. | Genera `orquestador/guia_estilo.md` (ritmo, conectores y lista negra de IA). | Completado |

---

## Flujo de Ejecución (*Pipeline*)

1. **Configuración interactiva:** El agente captura norma (**APA 7 / IEEE**), origen de insumos, activación de estilometría y modo de exportación.
2. **Estilometría pre-IA (opcional):** Ejecuta `10-perfil-estilometrico` sobre `corpus_estilo/` y guarda reglas de redacción humana en `orquestador/guia_estilo.md`.
3. **Redacción del cuerpo:** Ejecuta secuencialmente los skills `02` al `07` usando exclusivamente los datos de `insumos/` (o los provistos en el chat) y guarda el avance en `borrador_documento.md`.
4. **Síntesis final:** Ejecuta `01-abstract-resumen` al finalizar el cuerpo para resumir con exactitud lo redactado.
5. **Doble filtro de calidad:**
   * **`08-rubrica-evaluacion`:** Verifica cumplimiento cuantitativo y formal (escala 0–20).
   * **`09-auditoria-documento`:** Valida coherencia cruzada de extremo a extremo, correspondencia de citas 1:1 y ausencia de clichés sintéticos. Si detecta fallos críticos, re-ejecuta el skill correspondiente hasta aprobar.
6. **Exportación a Word (Plan A + Plan B):**
   * **Plan A:** Ejecuta `python scripts/exportar_word.py` para generar `articulo_final.docx` (A4, márgenes 2.54 cm, Times New Roman 12 pt, interlineado 1.5, tablas académicas y sangría francesa).
   * **Plan B:** Si Python o `python-docx` no están disponibles, genera `articulo_final.html` con el mismo formato académico listo para abrirse directamente en Microsoft Word.

---

## Cómo Probar el Control de Calidad (Prueba de Estrés)

El repositorio incluye en `tests/test_document.md` un borrador con 8 errores sembrados (exceso de palabras en resumen, inconsistencia numérica, menos de 10 autores, cita huérfana, referencia fantasma, desorden alfabético y datos sin sustento en conclusiones). Para verificar los filtros `08` y `09`, escribe en Antigravity:

> `Ejecuta los skills 08-rubrica-evaluacion y 09-auditoria-documento sobre tests/test_document.md usando la norma APA 7 y muéstrame la calificación y los hallazgos críticos.`

---

## Requisitos

* **Obligatorio:** Google Antigravity App (o Visual Studio Code + extensión Google Antigravity).
* **Opcional (Plan A para `.docx` nativo):** Python 3.10+ y `python-docx` (`pip install -r requirements.txt`).


Integrantes del Equipo
- Borromeo Quispe, Allimson Jullisa
- Lozano Villalobos, Alex Jhoan
- Pacheco Antón, Fátima De los Ángeles
- Pauca Muñoz, Fabrizzio Alejandro