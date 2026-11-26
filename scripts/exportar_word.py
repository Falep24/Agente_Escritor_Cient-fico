import re
import sys
from pathlib import Path

try:
    from docx import Document
    from docx.enum.table import WD_TABLE_ALIGNMENT
    from docx.enum.text import WD_ALIGN_PARAGRAPH
    from docx.oxml import OxmlElement
    from docx.oxml.ns import qn
    from docx.shared import Cm, Pt, RGBColor
except ImportError:
    print("ERROR: Falta 'python-docx'. Instala con: pip install -r requirements.txt", file=sys.stderr)
    sys.exit(1)

ROOT_DIR = Path(__file__).resolve().parent.parent
INPUT_MD = ROOT_DIR / "borrador_documento.md"
OUTPUT_DOCX = ROOT_DIR / "articulo_final.docx"


def configurar_documento(doc: Document) -> None:
    """Configura página A4, márgenes de 2.54 cm y fuente académica base."""
    for section in doc.sections:
        section.page_width = Cm(21.0)
        section.page_height = Cm(29.7)
        section.top_margin = Cm(2.54)
        section.bottom_margin = Cm(2.54)
        section.left_margin = Cm(2.54)
        section.right_margin = Cm(2.54)

    normal = doc.styles["Normal"]
    normal.font.name = "Times New Roman"
    normal.font.size = Pt(12)
    normal.font.color.rgb = RGBColor(0, 0, 0)
    normal.paragraph_format.line_spacing = 1.5
    normal.paragraph_format.space_after = Pt(6)


def agregar_texto_formateado(paragraph, texto: str, font_size: int = 12, bold_default: bool = False) -> None:

    # Formatear texto LaTex
    texto = limpiar_latex(texto)
    
    """Interpreta **negrita** y *cursiva* en línea dentro de un párrafo."""
    patron = re.compile(r"(\*\*.*?\*\*|\*[^\*]+?\*)")
    partes = patron.split(texto)

    for parte in partes:
        if not parte:
            continue
        if parte.startswith("**") and parte.endswith("**"):
            run = paragraph.add_run(parte[2:-2])
            run.bold = True
        elif parte.startswith("*") and parte.endswith("*"):
            run = paragraph.add_run(parte[1:-1])
            run.italic = True
            run.bold = bold_default
        else:
            run = paragraph.add_run(parte)
            run.bold = bold_default

        run.font.name = "Times New Roman"
        run.font.size = Pt(font_size)
        run.font.color.rgb = RGBColor(0, 0, 0)


def aplicar_bordes_academicos(table) -> None:
    """Aplica estilo limpio de tabla académica (líneas horizontales en encabezado y cierre)."""
    tblPr = table._tbl.tblPr
    borders = OxmlElement("w:tblBorders")
    for borde, val in [
        ("top", "single"),
        ("bottom", "single"),
        ("left", "none"),
        ("right", "none"),
        ("insideH", "none"),
        ("insideV", "none"),
    ]:
        el = OxmlElement(f"w:{borde}")
        el.set(qn("w:val"), val)
        el.set(qn("w:sz"), "6")
        el.set(qn("w:space"), "0")
        el.set(qn("w:color"), "000000")
        borders.append(el)
    tblPr.append(borders)

    # Borde inferior en la fila de encabezado
    if table.rows:
        for cell in table.rows[0].cells:
            tcPr = cell._tc.get_or_add_tcPr()
            tcBorders = OxmlElement("w:tcBorders")
            bottom = OxmlElement("w:bottom")
            bottom.set(qn("w:val"), "single")
            bottom.set(qn("w:sz"), "6")
            bottom.set(qn("w:color"), "000000")
            tcBorders.append(bottom)
            tcPr.append(tcBorders)


def insertar_tabla_markdown(doc: Document, lineas_tabla: list[str]) -> None:
    """Convierte un bloque de tabla Markdown en una tabla de Word."""
    filas = []
    for linea in lineas_tabla:
        celdas = [c.strip() for c in linea.strip().strip("|").split("|")]
        # Omitir la fila separadora (ej. |---|---|)
        if all(re.fullmatch(r":?-{3,}:?", c.replace(" ", "")) for c in celdas):
            continue
        filas.append(celdas)

    if not filas:
        return

    num_cols = max(len(f) for f in filas)
    table = doc.add_table(rows=len(filas), cols=num_cols)
    table.alignment = WD_TABLE_ALIGNMENT.CENTER

    for i, fila in enumerate(filas):
        for j in range(num_cols):
            texto_celda = fila[j] if j < len(fila) else ""
            p = table.cell(i, j).paragraphs[0]
            p.paragraph_format.space_before = Pt(2)
            p.paragraph_format.space_after = Pt(2)
            p.paragraph_format.line_spacing = 1.15
            agregar_texto_formateado(p, texto_celda, font_size=10, bold_default=(i == 0))

    aplicar_bordes_academicos(table)
    doc.add_paragraph()  # Espacio posterior a la tabla


def exportar_markdown_a_word() -> None:
    if not INPUT_MD.exists():
        print(f"ERROR: No se encontró '{INPUT_MD}'.", file=sys.stderr)
        sys.exit(1)

    lineas = INPUT_MD.read_text(encoding="utf-8").splitlines()
    doc = Document()
    configurar_documento(doc)

    en_frontmatter = False
    en_referencias = False
    i = 0

    # Omitir bloque de metadatos YAML inicial (--- ... ---) si existe
    if lineas and lineas[0].strip() == "---":
        en_frontmatter = True
        i = 1
        while i < len(lineas) and en_frontmatter:
            if lineas[i].strip() == "---":
                en_frontmatter = False
            i += 1

    while i < len(lineas):
        linea = lineas[i].strip()

        if not linea:
            i += 1
            continue

        # Bloque de tabla Markdown
        if linea.startswith("|") and "|" in linea[1:]:
            bloque_tabla = []
            while i < len(lineas) and lineas[i].strip().startswith("|"):
                bloque_tabla.append(lineas[i].strip())
                i += 1
            insertar_tabla_markdown(doc, bloque_tabla)
            continue

        # Encabezados (#, ##, ###)
        if linea.startswith("# "):
            en_referencias = False
            p = doc.add_paragraph()
            p.alignment = WD_ALIGN_PARAGRAPH.CENTER
            p.paragraph_format.space_before = Pt(0)
            p.paragraph_format.space_after = Pt(12)
            agregar_texto_formateado(p, linea[2:].strip(), font_size=14, bold_default=True)

        elif linea.startswith("## "):
            titulo = linea[3:].strip()
            en_referencias = "referencia" in titulo.lower()
            p = doc.add_paragraph()
            p.paragraph_format.space_before = Pt(12)
            p.paragraph_format.space_after = Pt(6)
            agregar_texto_formateado(p, titulo, font_size=12, bold_default=True)

        elif linea.startswith("### "):
            p = doc.add_paragraph()
            p.paragraph_format.space_before = Pt(8)
            p.paragraph_format.space_after = Pt(4)
            agregar_texto_formateado(p, f"*{linea[4:].strip()}*", font_size=12, bold_default=True)

        # Listas con viñetas
        elif linea.startswith("- ") or linea.startswith("* "):
            p = doc.add_paragraph(style="List Bullet")
            p.paragraph_format.line_spacing = 1.5
            agregar_texto_formateado(p, linea[2:].strip())

        # Párrafo normal o entrada de Referencias (con sangría francesa)
        else:
            p = doc.add_paragraph()
            if en_referencias:
                p.alignment = WD_ALIGN_PARAGRAPH.LEFT
                p.paragraph_format.left_indent = Cm(1.27)
                p.paragraph_format.first_line_indent = Cm(-1.27)
            else:
                p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
            agregar_texto_formateado(p, linea)

        i += 1

    doc.save(OUTPUT_DOCX)
    print(f"OK: Documento exportado correctamente en '{OUTPUT_DOCX.name}'.")

def limpiar_latex(texto: str) -> str:
    """Convierte expresiones LaTeX simples a texto académico Unicode limpio."""
    reemplazos = {
        r"\ln": "ln", r"\log": "log", r"\exp": "exp",
        r"\times": "×", r"\cdot": "·", r"\pm": "±",
        r"\leq": "≤", r"\le": "≤", r"\geq": "≥", r"\ge": "≥",
        r"\neq": "≠", r"\approx": "≈", r"\infty": "∞",
        r"\alpha": "α", r"\beta": "β", r"\gamma": "γ",
        r"\sigma": "σ", r"\mu": "μ", r"\lambda": "λ", r"\pi": "π",
        r"\sum": "∑", r"\sqrt": "√",
    }
    # Quitar delimitadores $$...$$ y $...$
    texto = re.sub(r"\$\$(.*?)\$\$", r"\1", texto)
    texto = re.sub(r"\$([^\$]+?)\$", r"\1", texto)
    for cmd, uni in reemplazos.items():
        texto = texto.replace(cmd, uni)
    # Limpiar llaves sobrantes de subíndices/superíndices simples: x_{i} -> x_i
    texto = re.sub(r"([_^])\{([^{}]+)\}", r"\1\2", texto)
    return texto


if __name__ == "__main__":
    exportar_markdown_a_word()