#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
validar_entregas.py
Validador automático de entregas (.ods y .pdf) para la Actividad 2 (Gestión de datos y
presupuestos con LibreOffice Calc) de Digitalización (Tema 2: Documentos digitales).

Características principales:
- Recorre una carpeta de entregas donde cada subcarpeta corresponde a un alumno/a.
- Busca en cada subcarpeta los archivos .ods de cada parte de la actividad (ej1..ej6 y final)
  y el archivo .pdf exportado con marca de agua.
- Evalúa de forma determinista el XML interno de OpenDocument Calc (content.xml, styles.xml,
  meta.xml, settings.xml y Object N/content.xml para los gráficos) y el PDF exportado.
- Otorga la puntuación de la rúbrica en cada uno de los 6 criterios:
    * Criterios de 1 punto  (1, 4, 6): niveles 0 | 0,3 | 0,6 | 1
    * Criterios de 2 puntos (2, 5):    niveles 0 | 0,5 | 1 | 2
    * Criterio de 3 puntos  (3):       niveles 0 | 1 | 2 | 3
- Detecta anomalías de validación marcando: DIAGNÓSTICO: REVISIÓN MANUAL.
- Realiza un análisis forense de autenticidad e IA sobre cada .ods (generador en meta.xml,
  ausencia de settings.xml/ooo:view-settings o miniatura nativa, tiempo real de edición,
  ciclos de guardado, estilos web pegados desde chats de IA, marcas ocultas de texto blanco
  del enunciado web, propiedades personalizadas de autoría, coincidencia de fecha de creación
  exacta entre alumnos y copia directa de tabla de componentes/precios entre entregas).
- Genera un informe detallado en Markdown (resultado_validacion.md) y una hoja de
  calificaciones en CSV compatible con Excel/Calc (resultado_validacion.csv).
"""

import argparse
import csv
import re
import sys
import unicodedata
import zipfile
import zlib
from dataclasses import dataclass, field
from pathlib import Path
from typing import Dict, List, Optional, Set, Tuple
import xml.etree.ElementTree as ET

# Espacios de nombres estándar de OpenDocument (ODF) y extensiones LibreOffice Calc
NS = {
    "office": "urn:oasis:names:tc:opendocument:xmlns:office:1.0",
    "style": "urn:oasis:names:tc:opendocument:xmlns:style:1.0",
    "text": "urn:oasis:names:tc:opendocument:xmlns:text:1.0",
    "table": "urn:oasis:names:tc:opendocument:xmlns:table:1.0",
    "draw": "urn:oasis:names:tc:opendocument:xmlns:drawing:1.0",
    "fo": "urn:oasis:names:tc:opendocument:xmlns:xsl-fo-compatible:1.0",
    "xlink": "http://www.w3.org/1999/xlink",
    "svg": "urn:oasis:names:tc:opendocument:xmlns:svg-compatible:1.0",
    "chart": "urn:oasis:names:tc:opendocument:xmlns:chart:1.0",
    "number": "urn:oasis:names:tc:opendocument:xmlns:datastyle:1.0",
    "loext": "urn:org:documentfoundation:names:experimental:office:xmlns:loext:1.0",
    "calcext": "urn:org:documentfoundation:names:experimental:calc:xmlns:calcext:1.0",
    "meta": "urn:oasis:names:tc:opendocument:xmlns:meta:1.0",
    "dc": "http://purl.org/dc/elements/1.1/",
    "config": "urn:oasis:names:tc:opendocument:xmlns:config:1.0",
}


def qname(prefix: str, tag: str) -> str:
    return f"{{{NS[prefix]}}}{tag}"


# ==============================================================================
# Utilidades de conversión de unidades, tiempos, colores y texto
# ==============================================================================

def _strip_accents_lower(text: str) -> str:
    nfd = unicodedata.normalize("NFD", text or "")
    no_accents = "".join(ch for ch in nfd if unicodedata.category(ch) != "Mn")
    return re.sub(r"\s+", " ", no_accents).strip().lower()


def parse_length_cm(val: Optional[str]) -> Optional[float]:
    if not val or not isinstance(val, str):
        return None
    m = re.match(r"^(-?\d+(?:\.\d+)?)\s*(cm|mm|in|pt|px)?$", val.strip().lower())
    if not m:
        return None
    num = float(m.group(1))
    unit = m.group(2) or "cm"
    if unit == "cm":
        return num
    if unit == "mm":
        return num / 10.0
    if unit == "in":
        return num * 2.54
    if unit == "pt":
        return num * 2.54 / 72.0
    if unit == "px":
        return num * 2.54 / 96.0
    return None


def parse_length_pt(val: Optional[str]) -> Optional[float]:
    if not val or not isinstance(val, str):
        return None
    m = re.match(r"^(-?\d+(?:\.\d+)?)\s*(pt|cm|mm|in|px)?$", val.strip().lower())
    if not m:
        return None
    num = float(m.group(1))
    unit = m.group(2) or "pt"
    if unit == "pt":
        return num
    if unit == "cm":
        return num * 72.0 / 2.54
    if unit == "mm":
        return (num / 10.0) * 72.0 / 2.54
    if unit == "in":
        return num * 72.0
    if unit == "px":
        return num * 72.0 / 96.0
    return None


def parse_iso_duration_seconds(dur_str: Optional[str]) -> Optional[float]:
    if not dur_str or not isinstance(dur_str, str):
        return None
    m = re.match(
        r"^P(?:(\d+)Y)?(?:(\d+)M)?(?:(\d+)D)?(?:T(?:(\d+)H)?(?:(\d+)M)?(?:(\d+(?:\.\d+)?)S)?)?$",
        dur_str.strip(),
    )
    if not m:
        return None
    days = int(m.group(3) or 0)
    hours = int(m.group(4) or 0)
    minutes = int(m.group(5) or 0)
    seconds = float(m.group(6) or 0.0)
    return days * 86400 + hours * 3600 + minutes * 60 + seconds


def format_duration_human(seconds: Optional[float]) -> str:
    if seconds is None:
        return "desconocido"
    s = int(round(seconds))
    h, rem = divmod(s, 3600)
    m, sec = divmod(rem, 60)
    if h > 0:
        return f"{h}h {m}m {sec}s"
    if m > 0:
        return f"{m}m {sec}s"
    return f"{sec}s"


def parse_hex_color(color_str: Optional[str]) -> Optional[Tuple[int, int, int]]:
    if not color_str or not isinstance(color_str, str):
        return None
    m = re.match(r"^#([0-9a-f]{6})$", color_str.strip().lower())
    if not m:
        return None
    h = m.group(1)
    return (int(h[0:2], 16), int(h[2:4], 16), int(h[4:6], 16))


def is_blue_color(color_str: Optional[str]) -> bool:
    rgb = parse_hex_color(color_str)
    if not rgb:
        return False
    r, g, b = rgb
    return b >= 70 and b > r + 20 and b >= g


def is_green_color(color_str: Optional[str]) -> bool:
    rgb = parse_hex_color(color_str)
    if not rgb:
        return False
    r, g, b = rgb
    return g >= 90 and g > r + 15 and g >= b


def is_light_color(color_str: Optional[str]) -> bool:
    if not color_str or color_str.strip().lower() in ("transparent", "none"):
        return False
    rgb = parse_hex_color(color_str)
    if not rgb:
        return False
    r, g, b = rgb
    if (r, g, b) == (255, 255, 255):
        return False
    return (0.299 * r + 0.587 * g + 0.114 * b) >= 140


def is_white_color(color_str: Optional[str]) -> bool:
    rgb = parse_hex_color(color_str)
    if not rgb:
        return False
    r, g, b = rgb
    return r >= 235 and g >= 235 and b >= 235


def has_border(cell_props: Dict[str, str]) -> bool:
    for attr in ("border", "border-top", "border-bottom", "border-left", "border-right"):
        val = (cell_props.get(qname("fo", attr)) or "").strip().lower()
        if val and val != "none":
            return True
    return False


def col_idx_to_letter(idx: int) -> str:
    res = ""
    n = idx + 1
    while n > 0:
        n, rem = divmod(n - 1, 26)
        res = chr(65 + rem) + res
    return res


def letter_to_col_idx(letters: str) -> int:
    res = 0
    for ch in letters.upper():
        res = res * 26 + (ord(ch) - 64)
    return res - 1


def parse_cell_ref(ref_str: str) -> Optional[Tuple[int, int]]:
    m = re.match(r"^(?:[^.!$]+\.)?\$?([A-Za-z]+)\$?(\d+)$", ref_str.strip())
    if not m:
        return None
    return int(m.group(2)) - 1, letter_to_col_idx(m.group(1))


def expand_range_coords(range_str: str) -> Set[Tuple[int, int]]:
    """Convierte un rango ODF ('Presupuesto_Hardware.C6:Presupuesto_Hardware.C15') en coords (row, col)."""
    coords: Set[Tuple[int, int]] = set()
    for part in re.split(r"[\s,;]+", (range_str or "").strip()):
        if not part:
            continue
        if ":" in part:
            left, right = part.split(":", 1)
            c1 = parse_cell_ref(left)
            c2 = parse_cell_ref(right)
            if c1 and c2:
                r1, k1 = min(c1[0], c2[0]), min(c1[1], c2[1])
                r2, k2 = max(c1[0], c2[0]), max(c1[1], c2[1])
                for r in range(r1, min(r2 + 1, 250)):
                    for k in range(k1, min(k2 + 1, 40)):
                        coords.add((r, k))
        else:
            c1 = parse_cell_ref(part)
            if c1:
                coords.add(c1)
    return coords


# ==============================================================================
# Estructuras de datos de resultados, diagnóstico, PDF y análisis de IA
# ==============================================================================

@dataclass
class CheckItem:
    description: str
    passed: bool
    weight: float
    detail: str = ""
    partial: float = 0.0


@dataclass
class CriterionResult:
    criterion_num: int
    criterion_name: str
    max_score: float
    awarded_score: float
    level_description: str
    evaluated_file: str
    checks: List[CheckItem] = field(default_factory=list)
    needs_manual_review: bool = False
    manual_review_reasons: List[str] = field(default_factory=list)


@dataclass
class PdfInfo:
    path: Path
    page_count: int = 0
    landscape_pages: int = 0
    has_watermark_signature: bool = False
    producer: str = ""
    creator: str = ""
    titles: List[str] = field(default_factory=list)
    parse_error: str = ""


@dataclass
class ForensicReport:
    filename: str
    ai_risk_level: str  # "BAJA", "MEDIA", "ALTA"
    ai_reasons: List[str] = field(default_factory=list)
    generator: str = ""
    creation_date: str = ""
    modification_date: str = ""
    editing_seconds: Optional[float] = None
    editing_cycles: Optional[int] = None
    formula_count: int = 0
    sheet_count: int = 0
    chart_count: int = 0
    has_settings_view: bool = False
    meta_title: str = ""
    meta_subject: str = ""
    meta_keywords: str = ""
    meta_description: str = ""
    meta_user_defined: Dict[str, str] = field(default_factory=dict)
    meta_initial_creator: str = ""
    meta_creator: str = ""
    footer_author_text: str = ""
    hidden_markers_found: List[str] = field(default_factory=list)
    metadata_warnings: List[str] = field(default_factory=list)
    component_rows: List[Tuple[str, Optional[float]]] = field(default_factory=list)


@dataclass
class StudentEvaluation:
    student_name: str
    criteria_results: List[CriterionResult]
    needs_manual_review: bool = False
    manual_review_reasons: List[str] = field(default_factory=list)
    ai_risk_level: str = "BAJA"
    ai_findings: List[str] = field(default_factory=list)
    forensics_by_file: Dict[str, ForensicReport] = field(default_factory=dict)
    pdf_info: Optional[PdfInfo] = None


# ==============================================================================
# Parser de PDF exportado desde LibreOffice Calc
# ==============================================================================

def inspect_pdf_file(pdf_path: Path) -> PdfInfo:
    """Extrae número de páginas, orientación de MediaBox, metadatos y marca de agua de LibreOffice."""
    info = PdfInfo(path=pdf_path)
    try:
        raw = pdf_path.read_bytes()
    except Exception as e:
        info.parse_error = str(e)
        return info

    # Número de páginas (/Type /Page sin /Pages)
    info.page_count = len(re.findall(rb"/Type\s*/Page(?![a-zA-Z])", raw))
    if info.page_count == 0:
        counts = [int(x) for x in re.findall(rb"/Count\s+(\d+)", raw)]
        if counts:
            info.page_count = max(counts)

    # MediaBox para comprobar orientación horizontal (width > height)
    for mb in re.finditer(rb"/MediaBox\s*\[\s*(-?\d+(?:\.\d+)?)\s+(-?\d+(?:\.\d+)?)\s+(-?\d+(?:\.\d+)?)\s+(-?\d+(?:\.\d+)?)\s*\]", raw):
        x0, y0, x1, y1 = float(mb.group(1)), float(mb.group(2)), float(mb.group(3)), float(mb.group(4))
        if (x1 - x0) > (y1 - y0):
            info.landscape_pages += 1

    # Metadatos
    for m in re.finditer(rb"/(Producer|Creator|Title)\s*(?:\(([^)]*)\)|<([0-9A-Fa-f]+)>)", raw):
        key = m.group(1).decode("ascii", errors="ignore")
        if m.group(2) is not None:
            val = m.group(2).decode("latin1", errors="replace").strip()
        else:
            b = bytes.fromhex(m.group(3).decode("ascii"))
            val = b.decode("utf-16-be", errors="replace").lstrip("\ufeff").strip() if b.startswith(b"\xfe\xff") else b.decode("latin1", errors="replace").strip()
        if key == "Producer" and not info.producer:
            info.producer = val
        elif key == "Creator" and not info.creator:
            info.creator = val
        elif key == "Title" and val:
            info.titles.append(val)

    # Streams descomprimidos para detectar marca de agua de LibreOffice ('0 1 0 rg' + fuente grande Tf)
    streams = re.findall(rb"stream\r?\n(.*?)\r?\nendstream", raw, flags=re.DOTALL)
    for st_bytes in streams:
        try:
            dec = zlib.decompress(st_bytes).decode("latin1", errors="ignore")
        except Exception:
            continue
        tfs = [float(x) for x in re.findall(r"/F\d+\s+(\d+(?:\.\d+)?)\s+Tf", dec)]
        has_big_font = any(sz >= 24.0 for sz in tfs)
        has_lo_watermark_color = bool(re.search(r"\b0\s+1\s+0\s+(?:rg|RG)\b", dec))
        has_watermark_word = ("/Watermark" in dec) or ("Watermark" in dec and has_big_font)
        if (has_lo_watermark_color and has_big_font) or has_watermark_word:
            info.has_watermark_signature = True
            break

    return info


# ==============================================================================
# Representación y análisis de un libro ODS (LibreOffice Calc)
# ==============================================================================

@dataclass
class CellData:
    row: int
    col: int
    text: str = ""
    value_type: str = ""
    value: Optional[float] = None
    formula: str = ""
    style_name: str = ""
    validation_name: str = ""


@dataclass
class SheetData:
    name: str
    style_name: str = ""
    cells: Dict[Tuple[int, int], CellData] = field(default_factory=dict)
    col_widths_cm: Dict[int, float] = field(default_factory=dict)
    col_default_styles: Dict[int, str] = field(default_factory=dict)


@dataclass
class PivotInfo:
    name: str
    source_range: str
    target_range: str
    row_fields: List[str] = field(default_factory=list)
    col_fields: List[str] = field(default_factory=list)
    data_fields: List[Tuple[str, str]] = field(default_factory=list)  # (field_name, function)
    hidden_members: Dict[str, List[str]] = field(default_factory=dict)


@dataclass
class ChartInfo:
    obj_name: str
    chart_class: str = ""
    title: str = ""
    subtitle: str = ""
    data_pilot_source: str = ""
    three_dimensional: bool = False
    data_label_number: str = ""
    series_count: int = 0
    full_text: str = ""


class OdsDocument:
    """Carga un archivo .ods y resuelve estilos, celdas, fórmulas, validaciones, formato condicional, tablas dinámicas y gráficos."""

    def __init__(self, path: Path):
        self.path = path
        self.zip_namelist: List[str] = []
        self.styles_root: Optional[ET.Element] = None
        self.content_root: Optional[ET.Element] = None
        self.meta_root: Optional[ET.Element] = None
        self.settings_root: Optional[ET.Element] = None

        self.meta_info: Dict[str, Optional[str]] = {}
        self.user_defined_meta: Dict[str, str] = {}
        self.has_settings_view: bool = False
        self.has_thumbnail: bool = False
        self.has_configurations: bool = False

        self.number_styles: Dict[str, str] = {}  # name -> 'currency'|'percentage'|'number'
        self.default_styles: Dict[str, Dict] = {}
        self.styles: Dict[Tuple[str, str], Dict] = {}
        self.page_layouts: Dict[str, Dict] = {}
        self.master_pages: Dict[str, Dict] = {}

        self.sheets: List[SheetData] = []
        self.sheets_by_norm: Dict[str, SheetData] = {}
        self.validations: Dict[str, Dict] = {}
        self.conditional_formats: List[Dict] = []
        self.pivots: List[PivotInfo] = []
        self.charts: List[ChartInfo] = []

        self.formula_count: int = 0
        self.auto_cell_style_count: int = 0
        self.full_plain_text: str = ""

        self._load()

    def _load(self):
        with zipfile.ZipFile(self.path, "r") as z:
            self.zip_namelist = z.namelist()
            self.has_thumbnail = "Thumbnails/thumbnail.png" in self.zip_namelist
            self.has_configurations = any(n.startswith("Configurations2/") for n in self.zip_namelist)

            if "styles.xml" in self.zip_namelist:
                self.styles_root = ET.fromstring(z.read("styles.xml"))
            if "content.xml" in self.zip_namelist:
                self.content_root = ET.fromstring(z.read("content.xml"))
            if "meta.xml" in self.zip_namelist:
                self.meta_root = ET.fromstring(z.read("meta.xml"))
            if "settings.xml" in self.zip_namelist:
                self.settings_root = ET.fromstring(z.read("settings.xml"))

            obj_contents = sorted(
                n for n in self.zip_namelist if re.match(r"^Object \d+/content\.xml$", n)
            )
            for obj_name in obj_contents:
                try:
                    oroot = ET.fromstring(z.read(obj_name))
                    self.charts.append(self._parse_chart(obj_name, oroot))
                except Exception:
                    pass

        self._parse_meta()
        self._parse_settings()
        self._parse_all_styles()
        self._parse_content_spreadsheet()
        self._build_plain_text()

    def _parse_meta(self):
        self.meta_info = {
            "generator": None,
            "creation_date": None,
            "date": None,
            "editing_duration": None,
            "editing_cycles": None,
            "creator": None,
            "initial_creator": None,
            "title": None,
            "subject": None,
            "keywords": None,
            "description": None,
        }
        self.user_defined_meta = {}
        if self.meta_root is None:
            return
        m_elem = self.meta_root.find(qname("office", "meta"))
        if m_elem is None:
            return

        def _get_txt(prefix: str, tag: str) -> Optional[str]:
            el = m_elem.find(qname(prefix, tag))
            return el.text.strip() if (el is not None and el.text) else None

        self.meta_info["generator"] = _get_txt("meta", "generator")
        self.meta_info["creation_date"] = _get_txt("meta", "creation-date")
        self.meta_info["date"] = _get_txt("dc", "date")
        self.meta_info["editing_duration"] = _get_txt("meta", "editing-duration")
        self.meta_info["editing_cycles"] = _get_txt("meta", "editing-cycles")
        self.meta_info["creator"] = _get_txt("dc", "creator")
        self.meta_info["initial_creator"] = _get_txt("meta", "initial-creator")
        self.meta_info["title"] = _get_txt("dc", "title")
        self.meta_info["subject"] = _get_txt("dc", "subject")
        self.meta_info["description"] = _get_txt("dc", "description")

        kw_list = [
            el.text.strip()
            for el in m_elem.findall(qname("meta", "keyword"))
            if el.text and el.text.strip()
        ]
        if kw_list:
            self.meta_info["keywords"] = ", ".join(kw_list)

        for ud in m_elem.findall(qname("meta", "user-defined")):
            k = (ud.get(qname("meta", "name")) or "").strip()
            v = (ud.text or "").strip()
            if k:
                self.user_defined_meta[k] = v

    def _parse_settings(self):
        if self.settings_root is None:
            return
        for cset in self.settings_root.iter(qname("config", "config-item-set")):
            if cset.get(qname("config", "name")) == "ooo:view-settings":
                self.has_settings_view = True
                break

    def _parse_number_styles(self, parent: Optional[ET.Element]):
        if parent is None:
            return
        for child in parent:
            tag = child.tag
            sname = child.get(qname("style", "name"), "")
            if not sname:
                continue
            if tag == qname("number", "currency-style"):
                self.number_styles[sname] = "currency"
            elif tag == qname("number", "percentage-style"):
                self.number_styles[sname] = "percentage"
            elif tag == qname("number", "number-style"):
                txt = "".join(child.itertext())
                if "€" in txt or "EUR" in txt:
                    self.number_styles[sname] = "currency"
                elif "%" in txt:
                    self.number_styles[sname] = "percentage"
                else:
                    self.number_styles[sname] = "number"

    def _extract_style_dict(self, style_elem: ET.Element, source: str) -> Dict:
        info = {
            "name": style_elem.get(qname("style", "name"), ""),
            "display_name": style_elem.get(qname("style", "display-name"), ""),
            "family": style_elem.get(qname("style", "family"), ""),
            "parent": style_elem.get(qname("style", "parent-style-name")),
            "data_style_name": style_elem.get(qname("style", "data-style-name")),
            "master_page_name": style_elem.get(qname("style", "master-page-name")),
            "source": source,
            "cell_props": {},
            "paragraph_props": {},
            "text_props": {},
            "col_props": {},
            "table_props": {},
            "maps": [],
        }
        for child in style_elem:
            tag = child.tag
            if tag == qname("style", "table-cell-properties"):
                info["cell_props"].update(child.attrib)
            elif tag == qname("style", "paragraph-properties"):
                info["paragraph_props"].update(child.attrib)
            elif tag == qname("style", "text-properties"):
                info["text_props"].update(child.attrib)
            elif tag == qname("style", "table-column-properties"):
                info["col_props"].update(child.attrib)
            elif tag == qname("style", "table-properties"):
                info["table_props"].update(child.attrib)
            elif tag == qname("style", "map"):
                info["maps"].append(dict(child.attrib))
        return info

    def _register_style(self, info: Dict):
        fam = info["family"]
        if info["name"]:
            self.styles[(fam, info["name"])] = info
        if info["display_name"]:
            self.styles[(fam, info["display_name"])] = info

    @staticmethod
    def _extract_region_text(elem: Optional[ET.Element]) -> Tuple[str, Dict[str, str], Set[str]]:
        """Extrae texto completo, textos por región (left/center/right) y campos (<text:date>, etc.)."""
        if elem is None:
            return "", {"left": "", "center": "", "right": ""}, set()
        if elem.get(qname("style", "display")) == "false":
            return "", {"left": "", "center": "", "right": ""}, set()

        fields: Set[str] = set()
        regions = {"left": "", "center": "", "right": ""}

        def _collect(node: ET.Element) -> str:
            parts: List[str] = []
            for sub in node.iter():
                if sub.tag == qname("text", "date"):
                    fields.add("date")
                elif sub.tag == qname("text", "time"):
                    fields.add("time")
                elif sub.tag == qname("text", "page-number"):
                    fields.add("page-number")
                elif sub.tag == qname("text", "page-count"):
                    fields.add("page-count")
                if sub.text:
                    parts.append(sub.text)
                if sub is not node and sub.tail:
                    parts.append(sub.tail)
            return re.sub(r"\s+", " ", "".join(parts)).strip()

        rl = elem.find(qname("style", "region-left"))
        rc = elem.find(qname("style", "region-center"))
        rr = elem.find(qname("style", "region-right"))
        if rl is not None or rc is not None or rr is not None:
            regions["left"] = _collect(rl) if rl is not None else ""
            regions["center"] = _collect(rc) if rc is not None else ""
            regions["right"] = _collect(rr) if rr is not None else ""
            full = " | ".join(v for v in (regions["left"], regions["center"], regions["right"]) if v)
        else:
            full = _collect(elem)
            regions["center"] = full
        return full, regions, fields

    def _parse_all_styles(self):
        if self.styles_root is not None:
            office_styles = self.styles_root.find(qname("office", "styles"))
            self._parse_number_styles(office_styles)
            if office_styles is not None:
                for ds in office_styles.findall(qname("style", "default-style")):
                    d = self._extract_style_dict(ds, "default")
                    self.default_styles[d["family"]] = d
                for st in office_styles.findall(qname("style", "style")):
                    self._register_style(self._extract_style_dict(st, "named"))

            auto_styles = self.styles_root.find(qname("office", "automatic-styles"))
            self._parse_number_styles(auto_styles)
            if auto_styles is not None:
                for st in auto_styles.findall(qname("style", "style")):
                    self._register_style(self._extract_style_dict(st, "auto_styles"))
                for pl in auto_styles.findall(qname("style", "page-layout")):
                    pl_name = pl.get(qname("style", "name"), "")
                    p_elem = pl.find(qname("style", "page-layout-properties"))
                    props = dict(p_elem.attrib) if p_elem is not None else {}
                    self.page_layouts[pl_name] = props

            master_styles = self.styles_root.find(qname("office", "master-styles"))
            if master_styles is not None:
                for mp in master_styles.findall(qname("style", "master-page")):
                    mp_name = mp.get(qname("style", "name"), "")
                    h_txt, h_reg, h_fields = self._extract_region_text(mp.find(qname("style", "header")))
                    f_txt, f_reg, f_fields = self._extract_region_text(mp.find(qname("style", "footer")))
                    self.master_pages[mp_name] = {
                        "name": mp_name,
                        "page_layout_name": mp.get(qname("style", "page-layout-name"), ""),
                        "header_text": h_txt,
                        "header_regions": h_reg,
                        "header_fields": h_fields,
                        "footer_text": f_txt,
                        "footer_regions": f_reg,
                        "footer_fields": f_fields,
                    }

        if self.content_root is not None:
            auto_styles = self.content_root.find(qname("office", "automatic-styles"))
            self._parse_number_styles(auto_styles)
            if auto_styles is not None:
                for st in auto_styles.findall(qname("style", "style")):
                    d = self._extract_style_dict(st, "auto_content")
                    self._register_style(d)
                    if d["family"] == "table-cell":
                        self.auto_cell_style_count += 1

    def resolve_style(self, family: str, name: Optional[str]) -> Dict:
        chain = []
        curr = name
        visited = set()
        while curr and curr not in visited:
            visited.add(curr)
            st = self.styles.get((family, curr))
            if not st:
                break
            chain.append(st)
            curr = st.get("parent")

        merged = {
            "chain_names": [s["name"] for s in chain],
            "data_style_name": None,
            "master_page_name": None,
            "cell_props": {},
            "paragraph_props": {},
            "text_props": {},
            "col_props": {},
            "table_props": {},
            "maps": [],
        }

        if family in self.default_styles:
            ds = self.default_styles[family]
            for k in ("cell_props", "paragraph_props", "text_props"):
                merged[k].update(ds.get(k, {}))

        for st in reversed(chain):
            if st.get("data_style_name"):
                merged["data_style_name"] = st["data_style_name"]
            if st.get("master_page_name"):
                merged["master_page_name"] = st["master_page_name"]
            for k in ("cell_props", "paragraph_props", "text_props", "col_props", "table_props"):
                merged[k].update(st.get(k, {}))
            if st.get("maps"):
                merged["maps"].extend(st["maps"])
        return merged

    def get_cell_effective_style(self, sheet: SheetData, row: int, col: int) -> Dict:
        cell = sheet.cells.get((row, col))
        st_name = (cell.style_name if cell and cell.style_name else "") or sheet.col_default_styles.get(col, "")
        return self.resolve_style("table-cell", st_name or "Default")

    def get_cell_number_kind(self, sheet: SheetData, row: int, col: int) -> str:
        eff = self.get_cell_effective_style(sheet, row, col)
        dsn = eff.get("data_style_name")
        if dsn and dsn in self.number_styles:
            return self.number_styles[dsn]
        cell = sheet.cells.get((row, col))
        if cell:
            if cell.value_type == "currency" or "€" in cell.text:
                return "currency"
            if cell.value_type == "percentage" or "%" in cell.text:
                return "percentage"
        return ""

    def _parse_content_spreadsheet(self):
        if self.content_root is None:
            return
        body = self.content_root.find(qname("office", "body"))
        if body is None:
            return
        ss = body.find(qname("office", "spreadsheet"))
        if ss is None:
            return

        # Validaciones de datos
        cvs = ss.find(qname("table", "content-validations"))
        if cvs is not None:
            for cv in cvs.findall(qname("table", "content-validation")):
                vname = cv.get(qname("table", "name"), "")
                if vname:
                    self.validations[vname] = {
                        "name": vname,
                        "condition": cv.get(qname("table", "condition"), ""),
                        "base_cell": cv.get(qname("table", "base-cell-address"), ""),
                    }

        # Hojas (<table:table>)
        for tbl in ss.findall(qname("table", "table")):
            tname = tbl.get(qname("table", "name"), "")
            tstyle = tbl.get(qname("table", "style-name"), "")
            sheet = SheetData(name=tname, style_name=tstyle)

            # Columnas (anchos y estilos predeterminados por columna)
            col_idx = 0
            for col_el in tbl.findall(qname("table", "table-column")):
                rep = int(col_el.get(qname("table", "number-columns-repeated"), "1"))
                cst = col_el.get(qname("table", "style-name"), "")
                def_cell_st = col_el.get(qname("table", "default-cell-style-name"), "")
                w_cm = None
                if cst:
                    resolved_col = self.resolve_style("table-column", cst)
                    w_cm = parse_length_cm(resolved_col["col_props"].get(qname("style", "column-width")))
                for k in range(col_idx, min(col_idx + rep, 40)):
                    if w_cm is not None:
                        sheet.col_widths_cm[k] = w_cm
                    if def_cell_st:
                        sheet.col_default_styles[k] = def_cell_st
                col_idx += rep

            # Filas y celdas
            row_idx = 0
            for row_el in tbl.findall(qname("table", "table-row")):
                r_rep = int(row_el.get(qname("table", "number-rows-repeated"), "1"))
                if row_idx > 250:
                    row_idx += r_rep
                    continue

                raw_cells = []
                c_idx = 0
                for c_el in row_el.findall(qname("table", "table-cell")):
                    c_rep = int(c_el.get(qname("table", "number-columns-repeated"), "1"))
                    formula = c_el.get(qname("table", "formula"), "")
                    vtype = c_el.get(qname("office", "value-type"), "")
                    val_str = c_el.get(qname("office", "value"))
                    val_num = None
                    if val_str is not None:
                        try:
                            val_num = float(val_str)
                        except ValueError:
                            val_num = None
                    st_name = c_el.get(qname("table", "style-name"), "")
                    v_name = c_el.get(qname("table", "content-validation-name"), "")
                    txt = re.sub(r"\s+", " ", "".join(c_el.itertext())).strip()

                    # Saltar grandes bloques vacíos sin estilo ni validación
                    has_meaning = bool(txt or formula or st_name or v_name or vtype)
                    if has_meaning:
                        limit = min(c_idx + c_rep, 40)
                        for k in range(c_idx, limit):
                            raw_cells.append((k, txt, vtype, val_num, formula, st_name, v_name))
                            if formula:
                                self.formula_count += 1
                    c_idx += c_rep

                if raw_cells:
                    r_limit = min(row_idx + r_rep, 250)
                    for r in range(row_idx, r_limit):
                        for (k, txt, vtype, val_num, formula, st_name, v_name) in raw_cells:
                            sheet.cells[(r, k)] = CellData(
                                row=r,
                                col=k,
                                text=txt,
                                value_type=vtype,
                                value=val_num,
                                formula=formula,
                                style_name=st_name,
                                validation_name=v_name,
                            )
                row_idx += r_rep

            # Formatos condicionales (<calcext:conditional-formats>)
            cfs = tbl.find(qname("calcext", "conditional-formats"))
            if cfs is not None:
                for cf in cfs.findall(qname("calcext", "conditional-format")):
                    trange = cf.get(qname("calcext", "target-range-address"), "")
                    conds = []
                    for cond in cf.findall(qname("calcext", "condition")):
                        conds.append({
                            "value": cond.get(qname("calcext", "value"), ""),
                            "apply_style": cond.get(qname("calcext", "apply-style-name"), ""),
                            "base": cond.get(qname("calcext", "base-cell-address"), ""),
                        })
                    dbars = []
                    for db in cf.findall(qname("calcext", "data-bar")):
                        dbars.append(dict(db.attrib))
                    cscales = []
                    for cs in cf.findall(qname("calcext", "color-scale")):
                        cscales.append(dict(cs.attrib))
                    self.conditional_formats.append({
                        "sheet": tname,
                        "range": trange,
                        "coords": expand_range_coords(trange),
                        "conditions": conds,
                        "data_bars": dbars,
                        "color_scales": cscales,
                    })

            self.sheets.append(sheet)
            self.sheets_by_norm[_strip_accents_lower(tname)] = sheet

        # Tablas dinámicas (<table:data-pilot-tables>)
        dpts = ss.find(qname("table", "data-pilot-tables"))
        if dpts is not None:
            for dp in dpts.findall(qname("table", "data-pilot-table")):
                src_el = dp.find(qname("table", "source-cell-range"))
                src_range = src_el.get(qname("table", "cell-range-address"), "") if src_el is not None else ""
                pinfo = PivotInfo(
                    name=dp.get(qname("table", "name"), ""),
                    source_range=src_range,
                    target_range=dp.get(qname("table", "target-range-address"), ""),
                )
                for fld in dp.findall(qname("table", "data-pilot-field")):
                    fname = fld.get(qname("table", "source-field-name"), "")
                    orient = fld.get(qname("table", "orientation"), "")
                    func = fld.get(qname("table", "function"), "auto")
                    if orient == "row" and fname:
                        pinfo.row_fields.append(fname)
                    elif orient == "column" and fname:
                        pinfo.col_fields.append(fname)
                    elif orient == "data" and fname:
                        pinfo.data_fields.append((fname, func))

                    hidden = []
                    for m in fld.findall(".//" + qname("table", "data-pilot-member")):
                        if m.get(qname("table", "display")) == "false":
                            mname = m.get(qname("table", "name"), "")
                            if mname:
                                hidden.append(mname)
                    if hidden and fname:
                        pinfo.hidden_members[fname] = hidden
                self.pivots.append(pinfo)

    def _parse_chart(self, obj_name: str, root: ET.Element) -> ChartInfo:
        cinfo = ChartInfo(obj_name=obj_name)
        ch = root.find(".//" + qname("chart", "chart"))
        if ch is not None:
            cinfo.chart_class = ch.get(qname("chart", "class"), "")
            cinfo.data_pilot_source = ch.get(qname("loext", "data-pilot-source"), "")
        t_el = root.find(".//" + qname("chart", "title"))
        if t_el is not None:
            cinfo.title = re.sub(r"\s+", " ", "".join(t_el.itertext())).strip()
        st_el = root.find(".//" + qname("chart", "subtitle"))
        if st_el is not None:
            cinfo.subtitle = re.sub(r"\s+", " ", "".join(st_el.itertext())).strip()

        pa = root.find(".//" + qname("chart", "plot-area"))
        if pa is not None:
            pa_st = pa.get(qname("chart", "style-name"), "")
            for st in root.findall(".//" + qname("style", "style")):
                if st.get(qname("style", "name")) == pa_st:
                    cp = st.find(qname("style", "chart-properties"))
                    if cp is not None:
                        if cp.get(qname("chart", "three-dimensional")) == "true":
                            cinfo.three_dimensional = True
                        if cp.get(qname("chart", "data-label-number")):
                            cinfo.data_label_number = cp.get(qname("chart", "data-label-number"), "")

        series_list = root.findall(".//" + qname("chart", "series"))
        cinfo.series_count = len(series_list)
        for s_el in series_list:
            s_st = s_el.get(qname("chart", "style-name"), "")
            for st in root.findall(".//" + qname("style", "style")):
                if st.get(qname("style", "name")) == s_st:
                    cp = st.find(qname("style", "chart-properties"))
                    if cp is not None and cp.get(qname("chart", "data-label-number")):
                        cinfo.data_label_number = cp.get(qname("chart", "data-label-number"), "")
        for cp in root.findall(".//" + qname("style", "chart-properties")):
            if cp.get(qname("chart", "three-dimensional")) == "true":
                cinfo.three_dimensional = True
            if cp.get(qname("chart", "data-label-number")) == "percentage":
                cinfo.data_label_number = "percentage"

        cinfo.full_text = re.sub(r"\s+", " ", "".join(root.itertext())).strip()
        return cinfo

    def _build_plain_text(self):
        parts: List[str] = []
        for sh in self.sheets:
            parts.append(sh.name)
            for cell in sh.cells.values():
                if cell.text:
                    parts.append(cell.text)
                if cell.formula:
                    parts.append(cell.formula)
        for mp in self.master_pages.values():
            if mp["header_text"]:
                parts.append(mp["header_text"])
            if mp["footer_text"]:
                parts.append(mp["footer_text"])
        for ch in self.charts:
            if ch.full_text:
                parts.append(ch.full_text)
        for cf in self.conditional_formats:
            for c in cf["conditions"]:
                if c["apply_style"]:
                    parts.append(c["apply_style"])
        self.full_plain_text = "\n".join(parts)

    def get_main_sheet(self) -> Optional[SheetData]:
        if not self.sheets:
            return None
        for key in ("presupuesto_hardware", "presupuesto", "hardware"):
            for norm, sh in self.sheets_by_norm.items():
                if key in norm:
                    return sh
        return self.sheets[0]

    def get_lists_sheet(self) -> Optional[SheetData]:
        for norm, sh in self.sheets_by_norm.items():
            if "lista" in norm or "llista" in norm:
                return sh
        return None


# ==============================================================================
# Análisis Forense de IA, Marcas Ocultas, Metadatos y Detección de Copias
# ==============================================================================

# Marcas ocultas técnicas incluidas en texto blanco en pasos de configuración/maquetación (prompt injection).
# Solo se activan si se copia la actividad o un ejercicio completo para que una IA genere el .ods.
HIDDEN_PROMPT_MARKERS: List[Tuple[str, str]] = [
    ("perfil_calculo", "Marca oculta Ej.1 (propiedad personalizada 'Perfil_calculo' / 'A4-HORIZ')"),
    ("a4-horiz", "Marca oculta Ej.1 (propiedad personalizada 'Perfil_calculo' / 'A4-HORIZ')"),
    ("hoja-calculo-odf", "Marca oculta Ej.1 (palabra clave 'hoja-calculo-odf')"),
    ("param_iva_dto", "Marca oculta Ej.2 (intervalo con nombre 'Param_IVA_Dto')"),
    ("val_categorias_hw", "Marca oculta Ej.3 (regla de validación 'Val_Categorias_HW')"),
    ("cat_servicio_verde", "Marca oculta Ej.4 (estilo de formato condicional 'Cat_Servicio_Verde')"),
    ("td_comp_hardware", "Marca oculta Ej.5 (tabla dinámica 'TD_Comp_Hardware')"),
    ("formato_impresion", "Marca oculta Ej.6 (propiedad personalizada 'Formato_impresion' / 'ODF-1.3')"),
]

# Marcas buscadas exclusivamente en los metadatos (no en celdas de texto libre).
HIDDEN_METADATA_ONLY_MARKERS: List[Tuple[str, str]] = [
    ("odf-1.3", "Marca oculta Ej.6 (propiedad personalizada 'Formato_impresion' / 'ODF-1.3')"),
]

_HIDDEN_NAMED_RANGES: Dict[str, str] = {
    "param_iva_dto": "Marca oculta Ej.2 (intervalo con nombre 'Param_IVA_Dto')",
}

_HIDDEN_VALIDATION_NAMES: Dict[str, str] = {
    "val_categorias_hw": "Marca oculta Ej.3 (regla de validación 'Val_Categorias_HW')",
}

_HIDDEN_COND_STYLE_NAMES: Dict[str, str] = {
    "cat_servicio_verde": "Marca oculta Ej.4 (estilo de formato condicional 'Cat_Servicio_Verde')",
}

_HIDDEN_PIVOT_NAMES: Dict[str, str] = {
    "td_comp_hardware": "Marca oculta Ej.5 (tabla dinámica 'TD_Comp_Hardware')",
}

_NON_NAME_TOKENS = {
    "actividad", "actividad2", "activitat", "calc", "libreoffice", "final",
    "ej1", "ej2", "ej3", "ej4", "ej5", "ej6", "ejercicio", "parte", "ods", "pdf",
    "assignsubmission", "file", "onlinetext", "autoria", "autor", "alumno", "alumna",
    "alumne", "curso", "curs", "eso", "digitalizacion", "digitalitzacio", "tema",
    "nombre", "apellidos", "apellidos_nombre", "tuapellido", "tunombre", "usuario",
    "presupuesto", "hardware", "grupo", "grup",
}


def _extract_person_tokens(text: str) -> Set[str]:
    cleaned = _strip_accents_lower(text)
    tokens = re.findall(r"[a-z]{3,}", cleaned)
    return {t for t in tokens if t not in _NON_NAME_TOKENS}


def _detect_hidden_prompt_markers(doc: OdsDocument) -> List[str]:
    """Busca en texto, metadatos y estructuras XML internas (named ranges, validaciones, estilos y tablas dinámicas)."""
    meta_parts = [
        doc.meta_info.get("title") or "",
        doc.meta_info.get("subject") or "",
        doc.meta_info.get("keywords") or "",
        doc.meta_info.get("description") or "",
        " ".join(doc.user_defined_meta.keys()),
        " ".join(doc.user_defined_meta.values()),
    ]
    normalized_meta = _strip_accents_lower(" ".join(meta_parts))
    normalized_all = _strip_accents_lower(doc.full_plain_text + " " + " ".join(meta_parts))

    found: List[str] = []

    def _add(label: str) -> None:
        if label not in found:
            found.append(label)

    for needle, label in HIDDEN_PROMPT_MARKERS:
        if needle in normalized_all:
            _add(label)

    for needle, label in HIDDEN_METADATA_ONLY_MARKERS:
        if needle in normalized_meta:
            _add(label)

    # Validaciones de datos (<table:content-validation>)
    for vname in doc.validations.keys():
        vn = _strip_accents_lower(vname)
        if vn in _HIDDEN_VALIDATION_NAMES:
            _add(_HIDDEN_VALIDATION_NAMES[vn])

    # Estilos de celda / formato condicional (doc.styles + calcext/style apply-style-name)
    for (_, sname), st in doc.styles.items():
        for cand in (sname, st.get("display_name") or ""):
            cn = _strip_accents_lower(cand)
            if cn in _HIDDEN_COND_STYLE_NAMES:
                _add(_HIDDEN_COND_STYLE_NAMES[cn])

    # Nombres de hojas y tablas dinámicas
    for sh in doc.sheets:
        sn = _strip_accents_lower(sh.name)
        if sn in _HIDDEN_PIVOT_NAMES:
            _add(_HIDDEN_PIVOT_NAMES[sn])

    for pv in doc.pivots:
        pn = _strip_accents_lower(pv.name)
        if pn in _HIDDEN_PIVOT_NAMES:
            _add(_HIDDEN_PIVOT_NAMES[pn])

    for root in (doc.content_root, doc.styles_root):
        if root is None:
            continue
        for el in root.iter():
            for attr_key in (qname("calcext", "apply-style-name"), qname("style", "apply-style-name")):
                aval = _strip_accents_lower(el.get(attr_key) or "")
                if aval in _HIDDEN_COND_STYLE_NAMES:
                    _add(_HIDDEN_COND_STYLE_NAMES[aval])

    if doc.content_root is not None:
        for tag_name in ("named-range", "named-expression"):
            for el in doc.content_root.iter(qname("table", tag_name)):
                nname = _strip_accents_lower(el.get(qname("table", "name")) or "")
                if nname in _HIDDEN_NAMED_RANGES:
                    _add(_HIDDEN_NAMED_RANGES[nname])

        for el in doc.content_root.iter(qname("table", "data-pilot-table")):
            pname = _strip_accents_lower(el.get(qname("table", "name")) or "")
            if pname in _HIDDEN_PIVOT_NAMES:
                _add(_HIDDEN_PIVOT_NAMES[pname])

    return found


def _extract_component_rows(doc: OdsDocument) -> List[Tuple[str, Optional[float]]]:
    """Extrae la huella de la tabla B6:E15 (Componente, Precio unitario) para comparar copias."""
    sh = doc.get_main_sheet()
    if sh is None:
        return []
    rows: List[Tuple[str, Optional[float]]] = []
    for r in range(5, 15):  # filas 6..15 (0-based 5..14)
        c_name = sh.cells.get((r, 1))
        c_price = sh.cells.get((r, 4))
        comp = _strip_accents_lower(c_name.text) if c_name else ""
        price = round(c_price.value, 2) if (c_price and c_price.value is not None) else None
        if comp:
            rows.append((comp, price))
    return rows


def analyze_document_forensics(doc: OdsDocument, student_name: str = "") -> ForensicReport:
    """Analiza señales forenses en el archivo .ods: generador, settings.xml, tiempos, marcas IA y autoría."""
    reasons: List[str] = []
    metadata_warnings: List[str] = []
    risk_score = 0

    gen = doc.meta_info.get("generator") or ""
    c_date = doc.meta_info.get("creation_date") or ""
    m_date = doc.meta_info.get("date") or ""
    dur_str = doc.meta_info.get("editing_duration")
    cyc_str = doc.meta_info.get("editing_cycles")
    m_title = doc.meta_info.get("title") or ""
    m_subject = doc.meta_info.get("subject") or ""
    m_keywords = doc.meta_info.get("keywords") or ""
    m_description = doc.meta_info.get("description") or ""
    m_init_creator = doc.meta_info.get("initial_creator") or ""
    m_creator = doc.meta_info.get("creator") or ""
    m_user_def = dict(doc.user_defined_meta)

    dur_sec = parse_iso_duration_seconds(dur_str)
    cycles = int(cyc_str) if (cyc_str and cyc_str.isdigit()) else None

    # 1. Generador (meta:generator)
    if not gen:
        risk_score += 3
        reasons.append(
            "El archivo carece de etiqueta <meta:generator> en meta.xml (típico de hojas .ods generadas mediante scripts de Python/IA)."
        )
    elif not any(k in gen.lower() for k in ("libreoffice", "openoffice")):
        risk_score += 3
        reasons.append(
            f"El generador del libro no es LibreOffice Calc ('{gen}'). Posible exportación desde herramienta externa o IA."
        )

    # 2. Artefactos interactivos nativos de LibreOffice Calc (settings.xml / miniatura / Configurations2)
    if not doc.has_settings_view:
        risk_score += 3
        reasons.append(
            "El archivo carece de vista interactiva de Calc (<config:config-item-set config:name='ooo:view-settings'> en settings.xml). Fuerte indicio de generación programática/IA."
        )
    if not doc.has_thumbnail and not doc.has_configurations:
        risk_score += 2
        reasons.append(
            "El paquete .ods no contiene 'Thumbnails/thumbnail.png' ni 'Configurations2/' propios de un guardado manual en LibreOffice Calc."
        )

    # 3. Tiempo de edición y ciclos de guardado frente a la complejidad del libro
    complexity = doc.formula_count + len(doc.pivots) * 8 + len(doc.charts) * 8 + len(doc.conditional_formats) * 5
    if dur_sec is not None:
        if complexity >= 25 and dur_sec < 120:
            risk_score += 3
            reasons.append(
                f"Tiempo total de edición extremadamente bajo ({format_duration_human(dur_sec)}) para un libro con {doc.formula_count} fórmulas, {len(doc.pivots)} tabla(s) dinámica(s) y {len(doc.charts)} gráfico(s)."
            )
        elif complexity >= 20 and dur_sec < 240:
            risk_score += 1
            reasons.append(
                f"Tiempo de edición muy reducido ({format_duration_human(dur_sec)}) para la complejidad del libro ({doc.formula_count} fórmulas)."
            )
    elif complexity >= 10:
        risk_score += 2
        reasons.append("No figura tiempo de edición (<meta:editing-duration> ausente) en un libro con fórmulas/datos.")

    if cycles is not None and cycles <= 1 and complexity >= 25:
        risk_score += 2
        reasons.append(
            f"El libro solo registra {cycles} ciclo de guardado (<meta:editing-cycles>) pese a contener {doc.formula_count} fórmulas, {len(doc.pivots)} tabla(s) dinámica(s) y {len(doc.charts)} gráfico(s)."
        )

    # 4. Fuentes web de chat de IA en estilos aplicados a celdas (solo style:font-name occidental)
    ai_web_fonts = {"inter", "söhne", "ui-sans-serif", "system-ui", "apple-system", "helvetica neue", "roboto"}
    ai_chat_bgs = {"#f7f7f8", "#343541", "#444654", "#ececf1", "#202123", "#212121", "#f9f9f9"}
    used_web_fonts: Set[str] = set()
    used_chat_bgs: Set[str] = set()
    for (fam, _), st in doc.styles.items():
        if fam == "table-cell" and st["source"] == "auto_content":
            fn = st["text_props"].get(qname("style", "font-name"), "")
            if fn.lower() in ai_web_fonts:
                used_web_fonts.add(fn)
            bg = (st["cell_props"].get(qname("fo", "background-color")) or "").lower()
            if bg in ai_chat_bgs:
                used_chat_bgs.add(bg)

    if used_web_fonts or used_chat_bgs:
        risk_score += 1
        det = []
        if used_web_fonts:
            det.append(f"fuentes web {', '.join(sorted(used_web_fonts))}")
        if used_chat_bgs:
            det.append(f"fondos web {', '.join(sorted(used_chat_bgs))}")
        reasons.append(
            f"Se detectan estilos heredados de navegador/chat de IA en celdas ({'; '.join(det)})."
        )

    # 5. Marcas ocultas del enunciado web
    hidden_markers = _detect_hidden_prompt_markers(doc)
    if hidden_markers:
        risk_score += 4
        reasons.append(
            f"🚩 MARCA OCULTA DE IA DETECTADA (copia-pega del enunciado en ChatGPT/IA): {'; '.join(hidden_markers)}."
        )

    # 6. Comprobación de metadatos de autoría del alumno (Archivo -> Propiedades)
    autor_prop_val = ""
    for k, v in m_user_def.items():
        if any(w in k.lower() for w in ("autor", "alumn", "nom")):
            autor_prop_val = v
            break
    if not autor_prop_val and m_user_def:
        autor_prop_val = next(iter(m_user_def.values()), "")

    main_sh = doc.get_main_sheet()
    has_data = main_sh is not None and len(main_sh.cells) >= 10
    if has_data:
        missing_meta = []
        if not m_title:
            missing_meta.append("Título")
        if not m_subject:
            missing_meta.append("Asunto")
        if not m_description:
            missing_meta.append("Comentarios")
        if not autor_prop_val:
            missing_meta.append("Propiedad personalizada 'Autor_alumno'")
        if missing_meta:
            metadata_warnings.append(
                f"Faltan metadatos solicitados en Archivo -> Propiedades: {', '.join(missing_meta)}."
            )

    footer_author = ""
    for mp in doc.master_pages.values():
        fl = mp.get("footer_regions", {}).get("left", "")
        if fl:
            footer_author = fl
            break

    # Coherencia entre nombre del alumno y metadatos/pie
    student_tokens = _extract_person_tokens(student_name)
    if len(student_tokens) >= 2:
        for src_label, src_val in (
            ("Propiedad 'Autor_alumno'", autor_prop_val),
            ("Comentarios (dc:description)", m_description),
            ("Creador inicial (meta:initial-creator)", m_init_creator),
            ("Pie de página izquierdo", footer_author),
        ):
            if not src_val:
                continue
            val_tokens = _extract_person_tokens(src_val)
            if len(val_tokens) >= 2 and not (student_tokens & val_tokens):
                risk_score += 2
                msg = (
                    f"🚨 Discordancia de autoría en {src_label}: indica '{src_val}' "
                    f"pero la entrega corresponde a '{student_name}'."
                )
                metadata_warnings.append(msg)
                reasons.append(msg)

    level = "ALTA" if risk_score >= 3 else ("MEDIA" if risk_score >= 1 else "BAJA")

    return ForensicReport(
        filename=doc.path.name,
        ai_risk_level=level,
        ai_reasons=reasons,
        generator=gen or "No especificado",
        creation_date=c_date,
        modification_date=m_date,
        editing_seconds=dur_sec,
        editing_cycles=cycles,
        formula_count=doc.formula_count,
        sheet_count=len(doc.sheets),
        chart_count=len(doc.charts),
        has_settings_view=doc.has_settings_view,
        meta_title=m_title,
        meta_subject=m_subject,
        meta_keywords=m_keywords,
        meta_description=m_description,
        meta_user_defined=m_user_def,
        meta_initial_creator=m_init_creator,
        meta_creator=m_creator,
        footer_author_text=footer_author,
        hidden_markers_found=hidden_markers,
        metadata_warnings=metadata_warnings,
        component_rows=_extract_component_rows(doc),
    )


# ==============================================================================
# Diagnóstico de anomalías de validación (DIAGNÓSTICO: REVISIÓN MANUAL)
# ==============================================================================

ACTIVITY_KEYWORDS = (
    "iva", "descuento", "descompte", "presupuesto", "pressupost", "subtotal",
    "componente", "servicio", "servei", "procesador", "processador", "comp-001",
    "categoria", "ram", "ssd", "fuente", "font",
)


def check_criterion_manual_review(doc: OdsDocument, res: CriterionResult) -> None:
    reasons: List[str] = []
    cnum = res.criterion_num
    score_ratio = res.awarded_score / res.max_score if res.max_score > 0 else 0.0

    txt_lower = _strip_accents_lower(doc.full_plain_text)
    has_topic_kw = any(kw in txt_lower for kw in ACTIVITY_KEYWORDS)
    main_sh = doc.get_main_sheet()
    cell_count = len(main_sh.cells) if main_sh else 0

    if cell_count >= 15 and not has_topic_kw:
        reasons.append(
            f"El libro '{res.evaluated_file}' tiene {cell_count} celdas con datos, pero no contiene términos clave de la actividad (posible entrega de otra práctica)."
        )

    if res.awarded_score == 0.0 and (cell_count >= 25 or doc.formula_count >= 10):
        reasons.append(
            f"Puntuación de 0 pts en Criterio {cnum} pese a que '{res.evaluated_file}' contiene {cell_count} celdas y {doc.formula_count} fórmulas."
        )

    if cnum == 3 and score_ratio <= 0.35 and (doc.get_lists_sheet() is not None or doc.formula_count >= 20):
        reasons.append(
            "El libro incluye pestaña de listas o fórmulas estadísticas, pero obtuvo puntuación baja en el Criterio 3 (posible ubicación en filas/columnas distintas)."
        )
    elif cnum == 5 and score_ratio <= 0.25 and (len(doc.pivots) >= 1 or len(doc.charts) >= 1):
        reasons.append(
            f"El libro contiene {len(doc.pivots)} tabla(s) dinámica(s) y {len(doc.charts)} gráfico(s), pero no cumplen la estructura esperada del Criterio 5."
        )

    if reasons:
        res.needs_manual_review = True
        res.manual_review_reasons.extend(reasons)


# ==============================================================================
# Validaciones específicas de los 6 criterios de la rúbrica
# ==============================================================================

def map_score_to_rubric(ratio: float, max_score: float, rubric_levels: List[Dict]) -> Tuple[float, str]:
    """
    Convierte un porcentaje de cumplimiento (0.0 .. 1.0) al nivel de la rúbrica de 4 niveles:
    - Criterios de 1 pt:  0 | 0.3 | 0.6 | 1
    - Criterios de 2 pts: 0 | 0.5 | 1 | 2
    - Criterio de 3 pts:  0 | 1 | 2 | 3
    """
    if ratio >= 0.85:
        idx = 3
    elif ratio >= 0.55:
        idx = 2
    elif ratio >= 0.20:
        idx = 1
    else:
        idx = 0

    if rubric_levels and len(rubric_levels) >= 4:
        lvl = rubric_levels[idx]
        return lvl["score"], lvl["definition"]

    if max_score == 3.0:
        scores = [0.0, 1.0, 2.0, 3.0]
    elif max_score == 2.0:
        scores = [0.0, 0.5, 1.0, 2.0]
    else:
        scores = [0.0, 0.3, 0.6, 1.0]
    return scores[idx], ""


def evaluate_criterion_1(doc: OdsDocument, rubric_levels: List[Dict], filename: str) -> CriterionResult:
    """Criterio 1: Estructura y formato de celda (máx. 1 pt)."""
    checks: List[CheckItem] = []
    sh = doc.get_main_sheet()
    if sh is None:
        checks.append(CheckItem("Hoja 'Presupuesto_Hardware' presente", False, 1.0, "No hay hojas en el libro", 0.0))
        score, desc = map_score_to_rubric(0.0, 1.0, rubric_levels)
        return CriterionResult(1, "1. Estructura y formato de celda", 1.0, score, desc, filename, checks)

    # 1.1 Pestaña Presupuesto_Hardware y cuadro de parámetros A2:B3 con formato % (peso 0.25)
    p_score = 0.0
    p_det = []
    if "presupuesto_hardware" in _strip_accents_lower(sh.name).replace(" ", "_"):
        p_score += 0.35
        p_det.append(f"pestaña '{sh.name}' OK")
    else:
        p_det.append(f"nombre de pestaña '{sh.name}' (esperado 'Presupuesto_Hardware')")

    a2_txt = _strip_accents_lower(sh.cells.get((1, 0)).text) if (1, 0) in sh.cells else ""
    a3_txt = _strip_accents_lower(sh.cells.get((2, 0)).text) if (2, 0) in sh.cells else ""
    b2 = sh.cells.get((1, 1))
    b3 = sh.cells.get((2, 1))
    if "iva" in a2_txt and ("descuento" in a3_txt or "descompte" in a3_txt):
        p_score += 0.25
        p_det.append("etiquetas IVA/Descuento en A2:A3 OK")
    if b2 and b3 and b2.value is not None and b3.value is not None:
        k2 = doc.get_cell_number_kind(sh, 1, 1)
        k3 = doc.get_cell_number_kind(sh, 2, 1)
        if k2 == "percentage" and k3 == "percentage":
            p_score += 0.25
            p_det.append("B2:B3 formato porcentaje OK")
        else:
            p_det.append(f"B2:B3 sin formato porcentaje ({k2}/{k3})")

    st_a2 = doc.get_cell_effective_style(sh, 1, 0)
    st_a3 = doc.get_cell_effective_style(sh, 2, 0)
    if (
        is_light_color(st_a2["cell_props"].get(qname("fo", "background-color")))
        and st_a2["text_props"].get(qname("fo", "font-weight")) == "bold"
        and is_light_color(st_a3["cell_props"].get(qname("fo", "background-color")))
    ):
        p_score += 0.15
        p_det.append("fondo gris y negrita en A2:A3 OK")

    checks.append(CheckItem(
        "Pestaña 'Presupuesto_Hardware' y cuadro de parámetros A2:B3 (IVA/Dto en %)",
        p_score >= 0.85, 0.25, ", ".join(p_det), min(1.0, p_score)
    ))

    # 1.2 Cabecera A5:G5 azul oscuro, texto blanco, negrita y centrado (peso 0.20)
    h_score = 0.0
    h_texts_ok = 0
    h_style_ok = 0
    for c in range(7):
        cell = sh.cells.get((4, c))
        if cell and cell.text:
            h_texts_ok += 1
        eff = doc.get_cell_effective_style(sh, 4, c)
        bg = eff["cell_props"].get(qname("fo", "background-color"))
        fg = eff["text_props"].get(qname("fo", "color"))
        fw = eff["text_props"].get(qname("fo", "font-weight"))
        al = eff["paragraph_props"].get(qname("fo", "text-align"))
        if is_blue_color(bg) and is_white_color(fg) and fw == "bold" and al == "center":
            h_style_ok += 1
    if h_texts_ok >= 7:
        h_score += 0.45
    elif h_texts_ok >= 5:
        h_score += 0.25
    h_score += 0.55 * (h_style_ok / 7.0)
    checks.append(CheckItem(
        "Cabecera A5:G5 con textos y estilo (fondo azul, texto blanco, negrita, centrado)",
        h_score >= 0.85, 0.20, f"textos={h_texts_ok}/7, estilo completo={h_style_ok}/7", min(1.0, h_score)
    ))

    # 1.3 Serie COMP-001..COMP-010 en A6:A15 y 10 componentes/cantidades/precios en B6:E15 (peso 0.25)
    comp_ok = 0
    data_ok = 0
    for r in range(5, 15):
        c_id = sh.cells.get((r, 0))
        if c_id and re.match(rf"^COMP-0*{r - 4}$", c_id.text.strip(), re.I):
            comp_ok += 1
        c_name = sh.cells.get((r, 1))
        c_qty = sh.cells.get((r, 3))
        c_prc = sh.cells.get((r, 4))
        if (c_name and c_name.text) and (c_qty and c_qty.value is not None) and (c_prc and c_prc.value is not None):
            data_ok += 1
    d_ratio = 0.45 * (comp_ok / 10.0) + 0.55 * (data_ok / 10.0)
    checks.append(CheckItem(
        "Serie de IDs (COMP-001..010) y 10 filas de componentes, cantidades y precios (B6:E15)",
        d_ratio >= 0.85, 0.25, f"IDs={comp_ok}/10, filas completas={data_ok}/10", d_ratio
    ))

    # 1.4 Formato moneda (€) en E6:G15, bordes en A5:G15 y anchos de columna ajustados (peso 0.20)
    curr_ok = 0
    curr_total = 30
    for r in range(5, 15):
        for c in (4, 5, 6):
            if doc.get_cell_number_kind(sh, r, c) == "currency":
                curr_ok += 1
    border_ok = 0
    border_total = 77  # 11 filas (5..15) x 7 cols (A..G)
    for r in range(4, 15):
        for c in range(7):
            if has_border(doc.get_cell_effective_style(sh, r, c)["cell_props"]):
                border_ok += 1
    widths = [sh.col_widths_cm.get(c, 2.267) for c in range(7)]
    custom_widths = sum(1 for w in widths if abs(w - 2.267) > 0.08)

    fmt_ratio = 0.45 * (curr_ok / curr_total) + 0.40 * (border_ok / border_total) + 0.15 * min(1.0, custom_widths / 4.0)
    checks.append(CheckItem(
        "Formato Moneda (€) en E6:G15, bordes en A5:G15 y anchura óptima de columnas",
        fmt_ratio >= 0.80, 0.20,
        f"moneda={curr_ok}/{curr_total}, bordes={border_ok}/{border_total}, anchos ajustados={custom_widths}/7",
        min(1.0, fmt_ratio)
    ))

    # 1.5 Metadatos internos del documento en Archivo -> Propiedades (peso 0.10)
    m_score = 0.0
    m_det = []
    if doc.meta_info.get("title"):
        m_score += 0.25
        m_det.append("Título OK")
    if doc.meta_info.get("subject"):
        m_score += 0.25
        m_det.append("Asunto OK")
    if doc.meta_info.get("description"):
        m_score += 0.25
        m_det.append("Comentarios OK")
    if any(any(w in k.lower() for w in ("autor", "alumn", "nom")) and v for k, v in doc.user_defined_meta.items()):
        m_score += 0.25
        m_det.append("Autor_alumno OK")
    checks.append(CheckItem(
        "Metadatos de autoría en Archivo -> Propiedades (Título, Asunto, Comentarios, Autor_alumno)",
        m_score >= 0.75, 0.10, ", ".join(m_det) if m_det else "Sin metadatos configurados", m_score
    ))

    total_ratio = sum(c.weight * c.partial for c in checks)
    score, desc = map_score_to_rubric(total_ratio, 1.0, rubric_levels)
    res = CriterionResult(1, "1. Estructura y formato de celda", 1.0, score, desc, filename, checks)
    check_criterion_manual_review(doc, res)
    return res


def evaluate_criterion_2(doc: OdsDocument, rubric_levels: List[Dict], filename: str) -> CriterionResult:
    """Criterio 2: Referencias Relativas y Absolutas ($) (máx. 2 pts)."""
    checks: List[CheckItem] = []
    sh = doc.get_main_sheet()
    if sh is None:
        score, desc = map_score_to_rubric(0.0, 2.0, rubric_levels)
        return CriterionResult(2, "2. Referencias Relativas y Absolutas ($)", 2.0, score, desc, filename, checks)

    # 2.1 Subtotal relativo F6:F15 (=D6*E6) (peso 0.30)
    sub_ok = 0
    for r in range(5, 15):
        row_num = r + 1
        cell = sh.cells.get((r, 5))
        if cell and cell.formula:
            f = cell.formula.replace("[.", "").replace("]", "").upper()
            if (f"D{row_num}" in f and f"E{row_num}" in f and "*" in f) or f"PRODUCT" in f:
                sub_ok += 1
    checks.append(CheckItem(
        "Fórmulas relativas de Subtotal en F6:F15 (=D6*E6)",
        sub_ok >= 9, 0.30, f"{sub_ok}/10 filas con fórmula relativa", sub_ok / 10.0
    ))

    # 2.2 Precio con IVA G6:G15 con referencia absoluta $B$2 (peso 0.35)
    iva_abs_ok = 0
    iva_rel_only = 0
    for r in range(5, 15):
        row_num = r + 1
        cell = sh.cells.get((r, 6))
        if cell and cell.formula:
            f = cell.formula.replace("[.", "").replace("]", "").upper()
            if (f"F{row_num}" in f or f"D{row_num}" in f) and ("$B$2" in f or "B$2" in f):
                iva_abs_ok += 1
            elif f"F{row_num}" in f and "B" in f:
                iva_rel_only += 1
    iva_ratio = (iva_abs_ok + 0.4 * iva_rel_only) / 10.0
    checks.append(CheckItem(
        "Fórmulas de Precio con IVA en G6:G15 fijando $B$2",
        iva_abs_ok >= 9, 0.35, f"con $B$2={iva_abs_ok}/10, sin $={iva_rel_only}/10", min(1.0, iva_ratio)
    ))

    # 2.3 Columna H5 y Precio con Descuento H6:H15 con referencia absoluta $B$3 (peso 0.35)
    h5 = sh.cells.get((4, 7))
    h5_ok = bool(h5 and ("descuento" in _strip_accents_lower(h5.text) or "descompte" in _strip_accents_lower(h5.text)))
    dto_abs_ok = 0
    dto_rel_only = 0
    for r in range(5, 15):
        row_num = r + 1
        cell = sh.cells.get((r, 7))
        if cell and cell.formula:
            f = cell.formula.replace("[.", "").replace("]", "").upper()
            if f"G{row_num}" in f and ("$B$3" in f or "B$3" in f):
                dto_abs_ok += 1
            elif f"G{row_num}" in f and "B" in f:
                dto_rel_only += 1
    dto_ratio = 0.15 * (1.0 if h5_ok else 0.0) + 0.85 * min(1.0, (dto_abs_ok + 0.4 * dto_rel_only) / 10.0)
    checks.append(CheckItem(
        "Cabecera H5 y fórmulas de Precio con Descuento en H6:H15 fijando $B$3",
        h5_ok and dto_abs_ok >= 9, 0.35,
        f"H5={'OK' if h5_ok else 'falta'}, con $B$3={dto_abs_ok}/10, sin $={dto_rel_only}/10",
        dto_ratio
    ))

    total_ratio = sum(c.weight * c.partial for c in checks)
    score, desc = map_score_to_rubric(total_ratio, 2.0, rubric_levels)
    res = CriterionResult(2, "2. Referencias Relativas y Absolutas ($)", 2.0, score, desc, filename, checks)
    check_criterion_manual_review(doc, res)
    return res


def evaluate_criterion_3(doc: OdsDocument, rubric_levels: List[Dict], filename: str) -> CriterionResult:
    """Criterio 3: Listas Desplegables, Funciones Matemáticas y Lógicas (máx. 3 pts)."""
    checks: List[CheckItem] = []
    sh = doc.get_main_sheet()
    if sh is None:
        score, desc = map_score_to_rubric(0.0, 3.0, rubric_levels)
        return CriterionResult(3, "3. Listas Desplegables, Funciones Matemáticas y Lógicas", 3.0, score, desc, filename, checks)

    # 3.1 Pestaña Listas + Validez de datos en C6:C15 + 10 categorías rellenas (peso 0.25)
    lists_sh = doc.get_lists_sheet()
    lists_count = 0
    if lists_sh is not None:
        for r in range(12):
            c = lists_sh.cells.get((r, 0))
            if c and c.text:
                lists_count += 1
    val_ok = 0
    cat_filled = 0
    for r in range(5, 15):
        c = sh.cells.get((r, 2))
        if c:
            if c.text:
                cat_filled += 1
            if c.validation_name and c.validation_name in doc.validations:
                cond = doc.validations[c.validation_name].get("condition", "").lower()
                if "lista" in cond or "llista" in cond or "cell-content-is-in-list" in cond:
                    val_ok += 1

    l_ratio = (
        0.30 * min(1.0, lists_count / 8.0)
        + 0.40 * (val_ok / 10.0)
        + 0.30 * (cat_filled / 10.0)
    )
    checks.append(CheckItem(
        "Pestaña 'Listas' (A1:A8) y lista desplegable aplicada a C6:C15 con categorías rellenas",
        lists_count >= 7 and val_ok >= 9 and cat_filled >= 9, 0.25,
        f"Listas={lists_count} ítems, validación={val_ok}/10, rellenas={cat_filled}/10",
        l_ratio
    ))

    # 3.2 Funciones SUM, AVERAGE, MAX, MIN en G17:G20 (o filas cercanas) (peso 0.25)
    # Recopilar todas las fórmulas en columnas E..I filas 16..26
    summary_formulas: List[Tuple[int, int, str]] = []
    for r in range(15, 28):
        for c in range(4, 9):
            cell = sh.cells.get((r, c))
            if cell and cell.formula:
                summary_formulas.append((r, c, cell.formula.upper()))

    has_sum = any("SUM(" in f for _, _, f in summary_formulas)
    has_avg = any("AVERAGE(" in f for _, _, f in summary_formulas)
    has_max = any("MAX(" in f for _, _, f in summary_formulas)
    has_min = any("MIN(" in f for _, _, f in summary_formulas)
    stat_hits = sum([has_sum, has_avg, has_max, has_min])
    checks.append(CheckItem(
        "Funciones resumen SUMA, PROMEDIO, MAX y MIN en F17:G20",
        stat_hits == 4, 0.25,
        f"SUMA={'OK' if has_sum else 'NO'}, PROMEDIO={'OK' if has_avg else 'NO'}, MAX={'OK' if has_max else 'NO'}, MIN={'OK' if has_min else 'NO'}",
        stat_hits / 4.0
    ))

    # 3.3 Funciones condicionales COUNTIF y SUMIF + estilo F17:G22 (peso 0.25)
    has_countif = any("COUNTIF(" in f and "SERVICIO" in f for _, _, f in summary_formulas)
    has_sumif = any("SUMIF(" in f and "SERVICIO" in f for _, _, f in summary_formulas)
    sty_ok = 0
    for r in range(16, 22):
        st_f = doc.get_cell_effective_style(sh, r, 5)
        st_g = doc.get_cell_effective_style(sh, r, 6)
        if is_light_color(st_f["cell_props"].get(qname("fo", "background-color"))) and has_border(st_f["cell_props"]):
            sty_ok += 1
        if is_light_color(st_g["cell_props"].get(qname("fo", "background-color"))) and has_border(st_g["cell_props"]):
            sty_ok += 1
    cond_ratio = 0.35 * (1.0 if has_countif else 0.0) + 0.35 * (1.0 if has_sumif else 0.0) + 0.30 * (sty_ok / 12.0)
    checks.append(CheckItem(
        "Funciones CONTAR.SI, SUMAR.SI (sobre 'Servicio') y formato del resumen F17:G22",
        has_countif and has_sumif and sty_ok >= 10, 0.25,
        f"CONTAR.SI={'OK' if has_countif else 'NO'}, SUMAR.SI={'OK' if has_sumif else 'NO'}, celdas con estilo={sty_ok}/12",
        cond_ratio
    ))

    # 3.4 Columna I5 y función lógica IF en I6:I15 + formato moneda (peso 0.25)
    i5 = sh.cells.get((4, 8))
    i5_ok = bool(i5 and ("env" in _strip_accents_lower(i5.text) or "gastos" in _strip_accents_lower(i5.text)))
    if_ok = 0
    if_curr = 0
    for r in range(5, 15):
        row_num = r + 1
        cell = sh.cells.get((r, 8))
        if cell and cell.formula:
            f = cell.formula.replace("[.", "").replace("]", "").upper()
            if "IF(" in f and f"C{row_num}" in f and "SERVICIO" in f:
                if_ok += 1
        if doc.get_cell_number_kind(sh, r, 8) == "currency":
            if_curr += 1
    if_ratio = 0.15 * (1.0 if i5_ok else 0.0) + 0.65 * (if_ok / 10.0) + 0.20 * (if_curr / 10.0)
    checks.append(CheckItem(
        "Columna I5 ('Gastos de Envío') y función lógica =SI(C6=\"Servicio\";0;10) con formato moneda en I6:I15",
        i5_ok and if_ok >= 9 and if_curr >= 9, 0.25,
        f"I5={'OK' if i5_ok else 'falta'}, fórmulas SI={if_ok}/10, moneda={if_curr}/10",
        if_ratio
    ))

    total_ratio = sum(c.weight * c.partial for c in checks)
    score, desc = map_score_to_rubric(total_ratio, 3.0, rubric_levels)
    res = CriterionResult(3, "3. Listas Desplegables, Funciones Matemáticas y Lógicas", 3.0, score, desc, filename, checks)
    check_criterion_manual_review(doc, res)
    return res


def _collect_conditional_rules(doc: OdsDocument, sh: SheetData) -> Tuple[List[Dict], List[Dict]]:
    """Recoge reglas condicionales de <calcext:conditional-format> y <style:map> sobre la hoja principal."""
    cond_rules: List[Dict] = []
    data_bars: List[Dict] = []
    main_norm = _strip_accents_lower(sh.name)

    for cf in doc.conditional_formats:
        if _strip_accents_lower(cf["sheet"]) != main_norm:
            continue
        coords = cf["coords"]
        for c in cf["conditions"]:
            st_name = c["apply_style"]
            resolved = doc.resolve_style("table-cell", st_name) if st_name else {}
            cond_rules.append({
                "coords": coords,
                "expr": _strip_accents_lower(c["value"]),
                "style_name": st_name,
                "bg": resolved.get("cell_props", {}).get(qname("fo", "background-color"), ""),
                "fg": resolved.get("text_props", {}).get(qname("fo", "color"), ""),
                "fw": resolved.get("text_props", {}).get(qname("fo", "font-weight"), ""),
            })
        for db in cf["data_bars"]:
            data_bars.append({"coords": coords, "attrs": db})
        for cs in cf["color_scales"]:
            data_bars.append({"coords": coords, "attrs": cs})

    # Fallback: revisar <style:map> en las celdas C6:C15 por si alguna versión solo guarda style:map
    if not cond_rules:
        for r in range(5, 15):
            eff = doc.get_cell_effective_style(sh, r, 2)
            for mp in eff.get("maps", []):
                st_name = mp.get(qname("style", "apply-style-name"), "")
                resolved = doc.resolve_style("table-cell", st_name) if st_name else {}
                cond_rules.append({
                    "coords": {(r, 2)},
                    "expr": _strip_accents_lower(mp.get(qname("style", "condition"), "")),
                    "style_name": st_name,
                    "bg": resolved.get("cell_props", {}).get(qname("fo", "background-color"), ""),
                    "fg": resolved.get("text_props", {}).get(qname("fo", "color"), ""),
                    "fw": resolved.get("text_props", {}).get(qname("fo", "font-weight"), ""),
                })

    return cond_rules, data_bars


def evaluate_criterion_4(doc: OdsDocument, rubric_levels: List[Dict], filename: str) -> CriterionResult:
    """Criterio 4: Formato Condicional y Alertas (máx. 1 pt)."""
    checks: List[CheckItem] = []
    sh = doc.get_main_sheet()
    if sh is None:
        score, desc = map_score_to_rubric(0.0, 1.0, rubric_levels)
        return CriterionResult(4, "4. Formato Condicional y Alertas", 1.0, score, desc, filename, checks)

    cond_rules, data_bars = _collect_conditional_rules(doc, sh)
    c6_c15_coords = {(r, 2) for r in range(5, 15)}
    f6_f15_coords = {(r, 5) for r in range(5, 15)}

    # 4.1 Regla 1: "Servicio" en C6:C15 (verde) (peso 0.35)
    srv_rule = None
    for rule in cond_rules:
        if "servicio" in rule["expr"] and (rule["coords"] & c6_c15_coords):
            srv_rule = rule
            break
    if srv_rule:
        srv_sty_ok = is_green_color(srv_rule["bg"]) or is_green_color(srv_rule["fg"]) or is_light_color(srv_rule["bg"])
        checks.append(CheckItem(
            "Regla de formato condicional para 'Servicio' en C6:C15 (estilo verde)",
            srv_sty_ok, 0.35,
            f"regla '{srv_rule['expr']}' -> estilo '{srv_rule['style_name']}' (bg={srv_rule['bg']}, fg={srv_rule['fg']})",
            1.0 if srv_sty_ok else 0.7
        ))
    else:
        checks.append(CheckItem(
            "Regla de formato condicional para 'Servicio' en C6:C15",
            False, 0.35, "No se encontró regla condicional para 'Servicio' en C6:C15", 0.0
        ))

    # 4.2 Regla 2: "Procesador" en C6:C15 (azul) (peso 0.35)
    prc_rule = None
    for rule in cond_rules:
        if "procesador" in rule["expr"] and (rule["coords"] & c6_c15_coords):
            prc_rule = rule
            break
    if prc_rule:
        prc_sty_ok = is_blue_color(prc_rule["bg"]) or is_blue_color(prc_rule["fg"]) or is_light_color(prc_rule["bg"])
        checks.append(CheckItem(
            "Regla de formato condicional para 'Procesador' en C6:C15 (estilo azul)",
            prc_sty_ok, 0.35,
            f"regla '{prc_rule['expr']}' -> estilo '{prc_rule['style_name']}' (bg={prc_rule['bg']}, fg={prc_rule['fg']})",
            1.0 if prc_sty_ok else 0.7
        ))
    else:
        checks.append(CheckItem(
            "Regla de formato condicional para 'Procesador' en C6:C15",
            False, 0.35, "No se encontró regla condicional para 'Procesador' en C6:C15", 0.0
        ))

    # 4.3 Barra de datos / escala de color en Subtotales F6:F15 (peso 0.30)
    db_match = [db for db in data_bars if db["coords"] & f6_f15_coords]
    if db_match:
        attrs = db_match[0]["attrs"]
        pos_col = attrs.get(qname("calcext", "positive-color"), "")
        grad = attrs.get(qname("calcext", "gradient"), "")
        non_default_color = bool(pos_col and not is_blue_color(pos_col))
        partial = 1.0 if (non_default_color or grad == "false") else 0.85
        checks.append(CheckItem(
            "Barra de datos / escala de color condicional en Subtotales (F6:F15)",
            True, 0.30, f"barra de datos en F6:F15 (color={pos_col or 'auto'}, gradiente={grad or 'auto'})", partial
        ))
    else:
        checks.append(CheckItem(
            "Barra de datos / escala de color condicional en Subtotales (F6:F15)",
            False, 0.30, "No se encontró barra de datos ni escala de color en F6:F15", 0.0
        ))

    total_ratio = sum(c.weight * c.partial for c in checks)
    score, desc = map_score_to_rubric(total_ratio, 1.0, rubric_levels)
    res = CriterionResult(4, "4. Formato Condicional y Alertas", 1.0, score, desc, filename, checks)
    check_criterion_manual_review(doc, res)
    return res


def evaluate_criterion_5(doc: OdsDocument, rubric_levels: List[Dict], filename: str) -> CriterionResult:
    """Criterio 5: Representación Gráfica y Tablas Dinámicas (máx. 2 pts)."""
    checks: List[CheckItem] = []

    # Identificar Tabla Dinámica 1 (por Componente) y Tabla Dinámica 2 (por Categoría)
    pivot_comp: Optional[PivotInfo] = None
    pivot_cat: Optional[PivotInfo] = None
    for pv in doc.pivots:
        r_low = " ".join(_strip_accents_lower(x) for x in pv.row_fields)
        if "componente" in r_low or "servicio" in r_low:
            pivot_comp = pv
        elif "categoria" in r_low:
            pivot_cat = pv

    # 5.1 Tabla Dinámica 1: Componente/Servicio en fila + Precio Unitario y Precio con IVA en datos + servicios filtrados (peso 0.25)
    if pivot_comp:
        df_low = " ".join(_strip_accents_lower(f[0]) for f in pivot_comp.data_fields)
        has_two_data = len(pivot_comp.data_fields) >= 2 and ("unitario" in df_low or "precio" in df_low) and ("iva" in df_low)
        # Comprobar filtrado de servicios: o bien en hidden_members, o bien la hoja destino tiene <=9 filas de componentes
        filtered_ok = any(len(v) > 0 for v in pivot_comp.hidden_members.values())
        if not filtered_ok and pivot_comp.target_range:
            sh_name = pivot_comp.target_range.split(".")[0].strip("'")
            sh_pv = doc.sheets_by_norm.get(_strip_accents_lower(sh_name))
            if sh_pv:
                pv_texts = _strip_accents_lower(" ".join(c.text for c in sh_pv.cells.values()))
                # Comprobar que los textos de filas con Categoría == "Servicio" en la hoja principal no figuran en la tabla dinámica
                main_sh = doc.get_main_sheet()
                svc_names = []
                if main_sh:
                    for r in range(5, 15):
                        cat_c = main_sh.cells.get((r, 2))
                        name_c = main_sh.cells.get((r, 1))
                        if cat_c and "servicio" in _strip_accents_lower(cat_c.text) and name_c and name_c.text:
                            svc_names.append(_strip_accents_lower(name_c.text))
                if svc_names and all(sn not in pv_texts for sn in svc_names):
                    filtered_ok = True
        p1_ratio = 0.40 + (0.35 if has_two_data else 0.15) + (0.25 if filtered_ok else 0.0)
        checks.append(CheckItem(
            "Tabla Dinámica 1 (Componente/Servicio -> Precio Unitario y Precio con IVA, sin servicios)",
            p1_ratio >= 0.85, 0.25,
            f"campos datos={[f[0] for f in pivot_comp.data_fields]}, filtrado servicios={'OK' if filtered_ok else 'NO'}",
            min(1.0, p1_ratio)
        ))
    else:
        checks.append(CheckItem(
            "Tabla Dinámica 1 (Componente/Servicio -> Precio Unitario y Precio con IVA)",
            False, 0.25, f"No se detectó tabla dinámica por Componente (encontradas: {len(doc.pivots)})", 0.0
        ))

    # 5.2 Gráfico 1: Columnas (chart:bar) con título (peso 0.25)
    bar_chart = next((c for c in doc.charts if "bar" in c.chart_class.lower()), None)
    if bar_chart:
        has_title = bool(bar_chart.title)
        c1_ratio = 0.65 + (0.35 if has_title else 0.0)
        checks.append(CheckItem(
            "Gráfico 1 de Columnas asociado a Tabla Dinámica 1 con título",
            has_title, 0.25, f"tipo={bar_chart.chart_class}, título='{bar_chart.title or 'sin título'}'", c1_ratio
        ))
    else:
        checks.append(CheckItem(
            "Gráfico 1 de Columnas asociado a Tabla Dinámica 1 con título",
            False, 0.25, f"No se detectó gráfico de columnas (gráficos={len(doc.charts)})", 0.0
        ))

    # 5.3 Tabla Dinámica 2: Categoría en fila + Suma Subtotal (peso 0.25)
    if pivot_cat:
        df_low = " ".join(_strip_accents_lower(f[0]) for f in pivot_cat.data_fields)
        has_sub = "subtotal" in df_low and any(f[1] in ("sum", "auto") for f in pivot_cat.data_fields)
        p2_ratio = 0.55 + (0.45 if has_sub else 0.15)
        checks.append(CheckItem(
            "Tabla Dinámica 2 (Categoría -> Suma de Subtotal)",
            has_sub, 0.25, f"campos datos={pivot_cat.data_fields}", min(1.0, p2_ratio)
        ))
    else:
        checks.append(CheckItem(
            "Tabla Dinámica 2 (Categoría -> Suma de Subtotal)",
            False, 0.25, "No se detectó tabla dinámica agrupada por Categoría", 0.0
        ))

    # 5.4 Gráfico 2: Circular/Anillo (chart:circle / chart:ring), 3D, título y etiquetas en % (peso 0.25)
    pie_chart = next((c for c in doc.charts if "circle" in c.chart_class.lower() or "ring" in c.chart_class.lower()), None)
    if pie_chart:
        has_title = bool(pie_chart.title)
        has_pct = pie_chart.data_label_number == "percentage"
        is_3d = pie_chart.three_dimensional
        c2_ratio = 0.40 + (0.20 if has_title else 0.0) + (0.25 if has_pct else 0.0) + (0.15 if is_3d else 0.0)
        checks.append(CheckItem(
            "Gráfico 2 Circular/Anillos 3D con título y etiquetas de porcentaje (%)",
            has_title and has_pct, 0.25,
            f"tipo={pie_chart.chart_class}, 3D={is_3d}, etiquetas_%={has_pct}, título='{pie_chart.title or 'sin título'}'",
            min(1.0, c2_ratio)
        ))
    else:
        checks.append(CheckItem(
            "Gráfico 2 Circular/Anillos 3D con título y etiquetas de porcentaje (%)",
            False, 0.25, "No se detectó gráfico circular/de anillos", 0.0
        ))

    total_ratio = sum(c.weight * c.partial for c in checks)
    score, desc = map_score_to_rubric(total_ratio, 2.0, rubric_levels)
    res = CriterionResult(5, "5. Representación Gráfica y Tablas Dinámicas", 2.0, score, desc, filename, checks)
    check_criterion_manual_review(doc, res)
    return res


def evaluate_criterion_6(
    doc: OdsDocument,
    rubric_levels: List[Dict],
    filename: str,
    pdf_info: Optional[PdfInfo] = None,
) -> CriterionResult:
    """Criterio 6: Encabezado, Pie e Impresión PDF (máx. 1 pt)."""
    checks: List[CheckItem] = []

    # Recopilar page-layouts usados por las hojas del libro
    used_mp_names: Set[str] = set()
    for sh in doc.sheets:
        if sh.style_name:
            st = doc.resolve_style("table", sh.style_name)
            if st.get("master_page_name"):
                used_mp_names.add(st["master_page_name"])
    if not used_mp_names and "Default" in doc.master_pages:
        used_mp_names.add("Default")

    mps = [doc.master_pages[m] for m in used_mp_names if m in doc.master_pages]
    if not mps:
        mps = list(doc.master_pages.values())

    # 6.1 Orientación horizontal y ajuste a 1 página (peso 0.30)
    landscape_ok = False
    scale_ok = False
    for mp in mps:
        pl = doc.page_layouts.get(mp.get("page_layout_name", ""), {})
        orient = pl.get(qname("style", "print-orientation"), "")
        pw = parse_length_cm(pl.get(qname("fo", "page-width"))) or 0.0
        ph = parse_length_cm(pl.get(qname("fo", "page-height"))) or 0.0
        if orient == "landscape" or pw > ph:
            landscape_ok = True
        if pl.get(qname("style", "scale-to-pages")) == "1" or (
            pl.get(qname("style", "scale-to-X")) == "1" and pl.get(qname("style", "scale-to-Y")) == "1"
        ):
            scale_ok = True
    p_ratio = (0.55 if landscape_ok else 0.0) + (0.45 if scale_ok else 0.0)
    checks.append(CheckItem(
        "Estilo de página Horizontal y escala ajustada a 1 página",
        landscape_ok and scale_ok, 0.30,
        f"horizontal={'OK' if landscape_ok else 'NO'}, ajuste a 1 página={'OK' if scale_ok else 'NO'}",
        p_ratio
    ))

    # 6.2 Cabecera con texto izquierdo ('Tema 2...') y campo Fecha a la derecha (peso 0.25)
    hdr_text_ok = any("tema 2" in _strip_accents_lower(mp["header_text"]) or "calc" in _strip_accents_lower(mp["header_text"]) for mp in mps)
    hdr_date_ok = any("date" in mp["header_fields"] for mp in mps)
    h_ratio = (0.50 if hdr_text_ok else 0.0) + (0.50 if hdr_date_ok else 0.0)
    checks.append(CheckItem(
        "Cabecera con texto 'Tema 2: LibreOffice Calc' y campo Fecha",
        hdr_text_ok and hdr_date_ok, 0.25,
        f"texto={'OK' if hdr_text_ok else 'NO'}, campo Fecha={'OK' if hdr_date_ok else 'NO'}",
        h_ratio
    ))

    # 6.3 Pie de página con nombre y campo Página X de Y (peso 0.25)
    ftr_name_ok = any(len(_strip_accents_lower(mp["footer_regions"].get("left", ""))) >= 3 for mp in mps)
    ftr_num_ok = any("page-number" in mp["footer_fields"] and "page-count" in mp["footer_fields"] for mp in mps)
    f_ratio = (0.45 if ftr_name_ok else 0.0) + (0.55 if ftr_num_ok else 0.0)
    checks.append(CheckItem(
        "Pie de página con nombre completo y numeración dinámica 'Página X de Y'",
        ftr_name_ok and ftr_num_ok, 0.25,
        f"nombre={'OK' if ftr_name_ok else 'NO'}, Página X de Y={'OK' if ftr_num_ok else 'NO'}",
        f_ratio
    ))

    # 6.4 Archivo PDF exportado en horizontal con marca de agua (peso 0.20)
    if pdf_info is not None and not pdf_info.parse_error:
        pdf_horiz = pdf_info.landscape_pages >= 1
        pdf_wm = pdf_info.has_watermark_signature
        pdf_pages_ok = 1 <= pdf_info.page_count <= 4
        pdf_ratio = (0.40 if pdf_pages_ok else 0.15) + (0.30 if pdf_horiz else 0.0) + (0.30 if pdf_wm else 0.0)
        checks.append(CheckItem(
            "PDF exportado en horizontal, ajustado por pestaña y con marca de agua",
            pdf_pages_ok and pdf_horiz and pdf_wm, 0.20,
            f"archivo='{pdf_info.path.name}', páginas={pdf_info.page_count}, horizontales={pdf_info.landscape_pages}, marca de agua={'OK' if pdf_wm else 'NO'}",
            min(1.0, pdf_ratio)
        ))
    else:
        checks.append(CheckItem(
            "PDF exportado en horizontal, ajustado por pestaña y con marca de agua",
            False, 0.20, "No se encontró archivo .pdf entregado junto al .ods", 0.0
        ))

    total_ratio = sum(c.weight * c.partial for c in checks)
    score, desc = map_score_to_rubric(total_ratio, 1.0, rubric_levels)
    res = CriterionResult(6, "6. Encabezado, Pie e Impresión PDF", 1.0, score, desc, filename, checks)
    check_criterion_manual_review(doc, res)
    return res


# ==============================================================================
# Carga de rúbrica, búsqueda de archivos y cruce anti-copia entre alumnos
# ==============================================================================

def load_rubric_csv(csv_path: Path) -> Dict[int, List[Dict]]:
    rubric: Dict[int, List[Dict]] = {}
    if not csv_path.is_file():
        return rubric
    with open(csv_path, "r", encoding="utf-8-sig") as f:
        reader = csv.reader(f, delimiter=";")
        next(reader, None)
        for idx, row in enumerate(reader, start=1):
            if not row or not row[0].strip():
                continue
            levels = []
            col = 1
            while col + 1 < len(row):
                d_txt = row[col].strip()
                s_txt = row[col + 1].strip()
                col += 2
                if not d_txt and not s_txt:
                    continue
                try:
                    s_val = float(s_txt.replace(",", "."))
                except ValueError:
                    s_val = 0.0
                levels.append({"score": s_val, "definition": d_txt})
            levels.sort(key=lambda x: x["score"])
            rubric[idx] = levels
    return rubric


def find_exercise_files(student_dir: Path, modo: str = "estricto") -> Tuple[Dict[int, Optional[Path]], Optional[Path]]:
    """Localiza dentro de la carpeta del alumno los archivos .ods (ej1..ej6 / final) y el .pdf."""
    ods_files = sorted(
        [p for p in student_dir.rglob("*.ods") if not p.name.startswith(".~")],
        key=lambda p: p.name.lower(),
    )
    pdf_files = sorted(
        [p for p in student_dir.rglob("*.pdf") if not p.name.startswith(".~")],
        key=lambda p: ("final" not in p.stem.lower(), p.name.lower()),
    )

    found: Dict[int, Optional[Path]] = {i: None for i in range(1, 7)}
    final_file: Optional[Path] = None

    for f in ods_files:
        stem = f.stem.lower()
        if "final" in stem:
            final_file = f
        for i in range(1, 7):
            pat = rf"(?:ej(?:ercicio)?|parte|p)[_\-\s]*0?{i}(?!\d)"
            if re.search(pat, stem):
                found[i] = f

    if modo == "flexible":
        if len(ods_files) == 1 and all(v is None for v in found.values()):
            for i in range(1, 7):
                found[i] = ods_files[0]
        else:
            for i in range(1, 7):
                if found[i] is None:
                    for j in range(i + 1, 7):
                        if found[j] is not None:
                            found[i] = found[j]
                            break
                    if found[i] is None and final_file is not None:
                        found[i] = final_file
                    if found[i] is None and ods_files:
                        found[i] = ods_files[-1]

    return found, (pdf_files[0] if pdf_files else None)


def evaluate_student(
    student_name: str,
    exercise_files: Dict[int, Optional[Path]],
    pdf_path: Optional[Path],
    rubric: Dict[int, List[Dict]],
) -> StudentEvaluation:
    evaluators = {
        1: (evaluate_criterion_1, "1. Estructura y formato de celda", 1.0),
        2: (evaluate_criterion_2, "2. Referencias Relativas y Absolutas ($)", 2.0),
        3: (evaluate_criterion_3, "3. Listas Desplegables, Funciones Matemáticas y Lógicas", 3.0),
        4: (evaluate_criterion_4, "4. Formato Condicional y Alertas", 1.0),
        5: (evaluate_criterion_5, "5. Representación Gráfica y Tablas Dinámicas", 2.0),
        6: (evaluate_criterion_6, "6. Encabezado, Pie e Impresión PDF", 1.0),
    }

    pdf_info = inspect_pdf_file(pdf_path) if (pdf_path and pdf_path.is_file()) else None
    doc_cache: Dict[Path, OdsDocument] = {}
    forensics_by_file: Dict[str, ForensicReport] = {}
    results: List[CriterionResult] = []
    manual_reasons: List[str] = []

    for i in range(1, 7):
        fn, cname, max_s = evaluators[i]
        levels = rubric.get(i, [])
        f_path = exercise_files.get(i)

        if f_path is None or not f_path.is_file():
            lvl0_desc = levels[0]["definition"] if levels else "No entregado."
            results.append(
                CriterionResult(
                    criterion_num=i,
                    criterion_name=cname,
                    max_score=max_s,
                    awarded_score=0.0,
                    level_description=f"No entregado ({lvl0_desc})",
                    evaluated_file="No entregado",
                    checks=[CheckItem(f"Entrega del archivo .ods del Ejercicio {i}", False, 1.0, "Archivo no encontrado en la carpeta del alumno", 0.0)],
                )
            )
            continue

        try:
            if f_path not in doc_cache:
                doc_cache[f_path] = OdsDocument(f_path)
                forensics_by_file[f_path.name] = analyze_document_forensics(doc_cache[f_path], student_name)
            doc = doc_cache[f_path]
            res = fn(doc, levels, f_path.name, pdf_info) if i == 6 else fn(doc, levels, f_path.name)
            if res.needs_manual_review:
                for mr in res.manual_review_reasons:
                    msg = f"[Criterio {i} - {f_path.name}] {mr}"
                    if msg not in manual_reasons:
                        manual_reasons.append(msg)
            results.append(res)
        except Exception as e:
            err_msg = f"[Criterio {i} - {f_path.name}] No se pudo procesar el archivo .ods ({e})."
            manual_reasons.append(err_msg)
            results.append(
                CriterionResult(
                    criterion_num=i,
                    criterion_name=cname,
                    max_score=max_s,
                    awarded_score=0.0,
                    level_description=f"Error al abrir el archivo .ods: {e}",
                    evaluated_file=f_path.name,
                    checks=[CheckItem("Archivo .ods válido", False, 1.0, str(e), 0.0)],
                    needs_manual_review=True,
                    manual_review_reasons=[err_msg],
                )
            )

    # Comprobación global
    delivered_results = [r for r in results if r.evaluated_file != "No entregado"]
    if delivered_results:
        deliv_max = sum(r.max_score for r in delivered_results)
        deliv_awarded = sum(r.awarded_score for r in delivered_results)
        any_substantial = any(len(d.sheets) >= 1 and d.formula_count >= 10 for d in doc_cache.values())
        if any_substantial and deliv_max > 0 and (deliv_awarded / deliv_max) <= 0.30:
            global_msg = (
                f"Los archivos entregados tienen contenido y fórmulas, pero la puntuación global en las partes entregadas "
                f"es muy baja ({fmt_score(deliv_awarded)} / {fmt_score(deliv_max)} pts). Posible estructura o ubicación no estándar."
            )
            if global_msg not in manual_reasons:
                manual_reasons.insert(0, global_msg)

    risk_order = {"BAJA": 0, "MEDIA": 1, "ALTA": 2}
    max_risk = "BAJA"
    ai_findings: List[str] = []
    for fname, frep in forensics_by_file.items():
        if risk_order[frep.ai_risk_level] > risk_order[max_risk]:
            max_risk = frep.ai_risk_level
        for reason in frep.ai_reasons:
            ai_findings.append(f"[{fname}] {reason}")

    return StudentEvaluation(
        student_name=student_name,
        criteria_results=results,
        needs_manual_review=len(manual_reasons) > 0,
        manual_review_reasons=manual_reasons,
        ai_risk_level=max_risk,
        ai_findings=ai_findings,
        forensics_by_file=forensics_by_file,
        pdf_info=pdf_info,
    )


def cross_check_plagiarism(evaluations: Dict[str, StudentEvaluation]) -> None:
    """
    Compara entre distintos alumnos señales de archivo compartido o copia directa:
    1. Fecha de creación exacta (<meta:creation-date>).
    2. Nombre de otro alumno/a presente en los metadatos internos o pie de página.
    3. Tabla de componentes y precios (B6:E15) idéntica o casi idéntica entre dos alumnos.
    """
    # 1. Fecha de creación exacta
    date_to_students: Dict[str, Set[str]] = {}
    for student, ev in evaluations.items():
        for frep in ev.forensics_by_file.values():
            if frep.creation_date:
                date_to_students.setdefault(frep.creation_date, set()).add(student)

    for c_date, students in date_to_students.items():
        if len(students) > 1:
            sorted_st = sorted(students)
            for st in sorted_st:
                others = [s for s in sorted_st if s != st]
                msg = (
                    f"Coincidencia exacta de fecha de creación en meta.xml ({c_date}) con: {', '.join(others)} "
                    "(posible archivo compartido o copia directa entre alumnos)."
                )
                ev = evaluations[st]
                if msg not in ev.ai_findings:
                    ev.ai_findings.append(msg)
                ev.needs_manual_review = True
                if msg not in ev.manual_review_reasons:
                    ev.manual_review_reasons.append(msg)
                if ev.ai_risk_level == "BAJA":
                    ev.ai_risk_level = "MEDIA"

    # 2. Cruce de nombres en metadatos y pie de página entre alumnos
    student_tokens_map = {st: _extract_person_tokens(st) for st in evaluations}
    for st_b, ev_b in evaluations.items():
        own_tokens = student_tokens_map[st_b]
        for fname, frep in ev_b.forensics_by_file.items():
            meta_candidates = [
                ("Comentarios", frep.meta_description),
                ("Creador inicial", frep.meta_initial_creator),
                ("Último modificador", frep.meta_creator),
                ("Pie de página", frep.footer_author_text),
            ] + [(f"Propiedad '{k}'", v) for k, v in frep.meta_user_defined.items()]

            for label, val in meta_candidates:
                if not val:
                    continue
                val_tokens = _extract_person_tokens(val)
                if len(val_tokens) < 2:
                    continue
                for st_a, tokens_a in student_tokens_map.items():
                    if st_a == st_b or len(tokens_a) < 2:
                        continue
                    shared_a = len(val_tokens & tokens_a)
                    shared_b = len(val_tokens & own_tokens)
                    if shared_a >= 2 and shared_a > shared_b:
                        msg = (
                            f"🚨 POSIBLE COPIA DIRECTA [{fname}]: el metadato {label} ('{val}') "
                            f"pertenece al alumno/a '{st_a}'."
                        )
                        if msg not in ev_b.ai_findings:
                            ev_b.ai_findings.append(msg)
                        ev_b.needs_manual_review = True
                        if msg not in ev_b.manual_review_reasons:
                            ev_b.manual_review_reasons.append(msg)
                        ev_b.ai_risk_level = "ALTA"

    # 3. Similitud de tabla de componentes y precios (B6:E15) entre alumnos
    student_tables: Dict[str, List[Tuple[str, Optional[float]]]] = {}
    for st, ev in evaluations.items():
        best_rows: List[Tuple[str, Optional[float]]] = []
        for frep in ev.forensics_by_file.values():
            if len(frep.component_rows) > len(best_rows):
                best_rows = frep.component_rows
        if len(best_rows) >= 5:
            student_tables[st] = best_rows

    st_list = sorted(student_tables.keys())
    for i in range(len(st_list)):
        for j in range(i + 1, len(st_list)):
            st_a, st_b = st_list[i], st_list[j]
            rows_a, rows_b = set(student_tables[st_a]), set(student_tables[st_b])
            names_a = {r[0] for r in rows_a}
            names_b = {r[0] for r in rows_b}
            exact_shared = len(rows_a & rows_b)
            name_shared = len(names_a & names_b)
            denom = max(min(len(rows_a), len(rows_b)), 1)
            if exact_shared / denom >= 0.70:
                pct = int(round((exact_shared / denom) * 100))
                for owner, other in ((st_a, st_b), (st_b, st_a)):
                    msg = (
                        f"🚨 POSIBLE COPIA DE TABLA DE DATOS con {other}: {exact_shared} de {denom} componentes y precios idénticos ({pct}%)."
                    )
                    ev = evaluations[owner]
                    if msg not in ev.ai_findings:
                        ev.ai_findings.append(msg)
                    ev.needs_manual_review = True
                    if msg not in ev.manual_review_reasons:
                        ev.manual_review_reasons.append(msg)
                    ev.ai_risk_level = "ALTA"
            elif name_shared / denom >= 0.70:
                pct = int(round((name_shared / denom) * 100))
                for owner, other in ((st_a, st_b), (st_b, st_a)):
                    msg = (
                        f"Coincidencia elevada de componentes en B6:B15 con {other} ({name_shared}/{denom}, {pct}%)."
                    )
                    ev = evaluations[owner]
                    if msg not in ev.ai_findings:
                        ev.ai_findings.append(msg)
                    if ev.ai_risk_level == "BAJA":
                        ev.ai_risk_level = "MEDIA"


# ==============================================================================
# Generación de informes (Markdown y CSV)
# ==============================================================================

def fmt_score(val: float) -> str:
    if val == int(val):
        return str(int(val))
    return f"{val:.2f}".rstrip("0").rstrip(".").replace(".", ",")


def fmt_ai_badge(level: str) -> str:
    if level == "ALTA":
        return "🔴 ALTA (Posible IA/Copia)"
    if level == "MEDIA":
        return "🟡 MEDIA (Revisar)"
    return "🟢 Baja"


def generate_reports(
    all_evaluations: Dict[str, StudentEvaluation],
    md_out: Path,
    csv_out: Path,
    modo: str,
):
    manual_count = sum(1 for ev in all_evaluations.values() if ev.needs_manual_review)
    ai_alert_count = sum(1 for ev in all_evaluations.values() if ev.ai_risk_level in ("MEDIA", "ALTA"))

    lines = [
        "# 📊 Informe de Validación de Entregas – Actividad 2 (LibreOffice Calc)",
        "",
        f"- **Alumnos evaluados:** {len(all_evaluations)}",
        f"- **Modo de búsqueda de archivos:** `{modo}`",
        f"- **Entregas que requieren revisión manual:** {manual_count}",
        f"- **Entregas con indicios de IA / copia directa:** {ai_alert_count}",
        "",
        "## Tabla Resumen de Calificaciones y Diagnóstico",
        "",
        "| Alumno/a | C1 (1p) | C2 (2p) | C3 (3p) | C4 (1p) | C5 (2p) | C6 (1p) | **TOTAL (10p)** | Diagnóstico de Validación | Indicios IA / Autenticidad |",
        "|----------|:-------:|:-------:|:-------:|:-------:|:-------:|:-------:|:---------------:|:-------------------------:|:--------------------------:|",
    ]

    for student, ev in all_evaluations.items():
        scores = [fmt_score(r.awarded_score) for r in ev.criteria_results]
        total = sum(r.awarded_score for r in ev.criteria_results)
        diag_str = "⚠️ **DIAGNÓSTICO: REVISIÓN MANUAL**" if ev.needs_manual_review else "✅ Validación OK"
        ai_str = fmt_ai_badge(ev.ai_risk_level)
        lines.append(
            f"| **{student}** | {scores[0]} | {scores[1]} | {scores[2]} | {scores[3]} | {scores[4]} | {scores[5]} | **{fmt_score(total)}** | {diag_str} | {ai_str} |"
        )

    lines.extend(["", "---", "", "## Desglose Detallado por Alumno/a", ""])

    for student, ev in all_evaluations.items():
        total = sum(r.awarded_score for r in ev.criteria_results)
        lines.append(f"### 👤 {student} — **Nota Total: {fmt_score(total)} / 10 pts**")
        lines.append("")

        if ev.needs_manual_review:
            lines.append("> 🚨 **DIAGNÓSTICO: REVISIÓN MANUAL**")
            lines.append("> Se han detectado anomalías o indicios de copia que requieren revisión:")
            for reason in ev.manual_review_reasons:
                lines.append(f"> - {reason}")
            lines.append("")

        lines.append(f"#### 🤖 Análisis de Autenticidad e IA: **{fmt_ai_badge(ev.ai_risk_level)}**")
        if ev.forensics_by_file:
            for fname, frep in ev.forensics_by_file.items():
                dur_h = format_duration_human(frep.editing_seconds)
                cyc_h = str(frep.editing_cycles) if frep.editing_cycles is not None else "?"
                lines.append(
                    f"- **Metadatos `{fname}`:** Generador: `{frep.generator}` | Tiempo de edición: `{dur_h}` | "
                    f"Ciclos de guardado: `{cyc_h}` | Fórmulas: `{frep.formula_count}` | Tablas/Gráficos: `{frep.sheet_count}`/`{frep.chart_count}` | "
                    f"`settings.xml`: `{'Sí' if frep.has_settings_view else 'NO'}`"
                )
                ud_str = ", ".join(f"{k}={v}" for k, v in frep.meta_user_defined.items()) if frep.meta_user_defined else "—"
                lines.append(
                    f"  - **Propiedades del documento:** Título: `{frep.meta_title or '—'}` | Asunto: `{frep.meta_subject or '—'}` | "
                    f"Comentarios: `{frep.meta_description or '—'}` | Personalizadas: `{ud_str}` | "
                    f"Creador inicial: `{frep.meta_initial_creator or '—'}` | Fecha creación: `{frep.creation_date or '—'}`"
                )
                for mw in frep.metadata_warnings:
                    lines.append(f"  - 📋 {mw}")
        if ev.pdf_info is not None:
            lines.append(
                f"- **PDF exportado `{ev.pdf_info.path.name}`:** Páginas: `{ev.pdf_info.page_count}` | "
                f"Horizontales: `{ev.pdf_info.landscape_pages}` | Marca de agua: `{'Sí' if ev.pdf_info.has_watermark_signature else 'No detectada'}` | "
                f"Productor: `{ev.pdf_info.producer or '—'}`"
            )
        if ev.ai_findings:
            for finding in ev.ai_findings:
                lines.append(f"  - ⚠️ {finding}")
        else:
            lines.append("  - ✅ Metadatos de edición, `settings.xml` y estructura XML coherentes con trabajo manual en LibreOffice Calc.")
        lines.append("")

        for r in ev.criteria_results:
            mr_tag = " — ⚠️ **DIAGNÓSTICO: REVISIÓN MANUAL**" if r.needs_manual_review else ""
            lines.append(
                f"#### {r.criterion_name} — **{fmt_score(r.awarded_score)} / {fmt_score(r.max_score)} pts** *(Archivo: `{r.evaluated_file}`)*{mr_tag}"
            )
            lines.append(f"- **Nivel asignado en rúbrica:** {r.level_description}")
            if r.needs_manual_review:
                for mr in r.manual_review_reasons:
                    lines.append(f"  - 🚨 **Revisión manual requerida:** {mr}")
            for chk in r.checks:
                icon = "✅" if chk.passed else ("⚠️" if chk.partial > 0 else "❌")
                pct = int(round(chk.partial * 100))
                lines.append(f"  - {icon} **{chk.description}** ({pct}%): {chk.detail}")
            lines.append("")
        lines.append("---")
        lines.append("")

    md_out.write_text("\n".join(lines), encoding="utf-8")

    with open(csv_out, "w", encoding="utf-8-sig", newline="") as f:
        writer = csv.writer(f, delimiter=";")
        writer.writerow([
            "Alumno",
            "Archivo_Ej1", "C1_Estructura (1p)",
            "Archivo_Ej2", "C2_Referencias (2p)",
            "Archivo_Ej3", "C3_Listas_Funciones (3p)",
            "Archivo_Ej4", "C4_Formato_Condicional (1p)",
            "Archivo_Ej5", "C5_Dinamicas_Graficos (2p)",
            "Archivo_Ej6", "C6_Maquetacion_PDF (1p)",
            "Archivo_PDF",
            "Nota_Total (10p)",
            "Diagnostico_Validacion",
            "Sospecha_IA",
            "Marcas_IA_Ocultas",
            "Metadatos_Autor",
            "Motivos_Revision_o_IA",
            "Comentarios_Retroalimentacion",
        ])

        for student, ev in all_evaluations.items():
            total = sum(r.awarded_score for r in ev.criteria_results)
            row = [student]
            feedback_parts = []
            for r in ev.criteria_results:
                row.append(r.evaluated_file)
                row.append(fmt_score(r.awarded_score))
                failed = [c.description for c in r.checks if not c.passed]
                if r.evaluated_file == "No entregado":
                    feedback_parts.append(f"C{r.criterion_num} ({fmt_score(r.awarded_score)}p): No entregado")
                elif failed:
                    feedback_parts.append(f"C{r.criterion_num} ({fmt_score(r.awarded_score)}p): Revisar {', '.join(failed)}")
                else:
                    feedback_parts.append(f"C{r.criterion_num} ({fmt_score(r.awarded_score)}p): Perfecto")

            hidden_all = sorted({m for frep in ev.forensics_by_file.values() for m in frep.hidden_markers_found})
            meta_summaries = []
            for fname, frep in ev.forensics_by_file.items():
                parts = []
                if frep.meta_description:
                    parts.append(f"Comentarios={frep.meta_description}")
                if frep.meta_user_defined:
                    parts.append(" ".join(f"{k}={v}" for k, v in frep.meta_user_defined.items()))
                if frep.meta_initial_creator:
                    parts.append(f"Creador={frep.meta_initial_creator}")
                if parts:
                    meta_summaries.append(f"[{fname}] " + "; ".join(parts))

            row.append(ev.pdf_info.path.name if ev.pdf_info else "No entregado")
            row.append(fmt_score(total))
            row.append("DIAGNÓSTICO: REVISIÓN MANUAL" if ev.needs_manual_review else "OK")
            row.append(ev.ai_risk_level)
            row.append(" | ".join(hidden_all) if hidden_all else "Ninguna")
            row.append(" | ".join(meta_summaries) if meta_summaries else "Sin metadatos")
            alerts_combined = list(dict.fromkeys(ev.manual_review_reasons + ev.ai_findings))
            row.append(" | ".join(alerts_combined) if alerts_combined else "Sin incidencias")
            row.append(" | ".join(feedback_parts))
            writer.writerow(row)


def main():
    script_dir = Path(__file__).resolve().parent
    parser = argparse.ArgumentParser(
        description="Validador de entregas (.ods y .pdf) para Actividad 2 con diagnóstico de revisión manual y detección de IA/copias."
    )
    parser.add_argument(
        "ruta",
        nargs="?",
        default=str(script_dir / "entregas"),
        help="Ruta a la carpeta con las subcarpetas de entregas de los alumnos (o ruta directa a un archivo .ods).",
    )
    parser.add_argument(
        "--rubrica",
        default=str(script_dir / "rubrica.csv"),
        help="Ruta al archivo rubrica.csv (por defecto: rubrica.csv en la carpeta de la actividad).",
    )
    parser.add_argument(
        "--salida-md",
        default=None,
        help="Ruta del informe Markdown de salida (por defecto: resultado_validacion.md).",
    )
    parser.add_argument(
        "--salida-csv",
        default=None,
        help="Ruta del archivo CSV de calificaciones (por defecto: resultado_validacion.csv).",
    )
    parser.add_argument(
        "--modo",
        choices=["estricto", "flexible"],
        default="estricto",
        help=(
            "'estricto' (por defecto): exige el archivo específico de cada ejercicio (*ej1*.ods .. *ej6*.ods) "
            "y puntúa 0 si no se entregó esa parte. "
            "'flexible': si falta un ejX.ods pero el alumno entregó un ejercicio posterior o final.ods, evalúa el criterio sobre ese archivo."
        ),
    )

    args = parser.parse_args()
    target_path = Path(args.ruta).resolve()
    rubric_path = Path(args.rubrica).resolve()
    rubric = load_rubric_csv(rubric_path)

    all_evaluations: Dict[str, StudentEvaluation] = {}

    if target_path.is_file() and target_path.suffix.lower() == ".ods":
        ex_files = {i: target_path for i in range(1, 7)}
        sibling_pdf = target_path.with_suffix(".pdf")
        if not sibling_pdf.is_file():
            pdfs = sorted(target_path.parent.glob("*.pdf"))
            sibling_pdf = pdfs[0] if pdfs else None
        all_evaluations[target_path.stem] = evaluate_student(target_path.stem, ex_files, sibling_pdf, rubric)
        out_dir = target_path.parent
    elif target_path.is_dir():
        student_dirs = sorted([d for d in target_path.iterdir() if d.is_dir() and not d.name.startswith(".")])
        if not student_dirs:
            ods_in_root = list(target_path.glob("*.ods"))
            if ods_in_root:
                ex_files, pdf_path = find_exercise_files(target_path, args.modo)
                all_evaluations[target_path.name] = evaluate_student(target_path.name, ex_files, pdf_path, rubric)
            else:
                print(f"[!] No se encontraron subcarpetas de alumnos ni archivos .ods en: {target_path}", file=sys.stderr)
                sys.exit(1)
        else:
            for s_dir in student_dirs:
                ex_files, pdf_path = find_exercise_files(s_dir, args.modo)
                all_evaluations[s_dir.name] = evaluate_student(s_dir.name, ex_files, pdf_path, rubric)
        out_dir = target_path
    else:
        print(f"[!] La ruta especificada no existe: {target_path}", file=sys.stderr)
        sys.exit(1)

    if len(all_evaluations) > 1:
        cross_check_plagiarism(all_evaluations)

    md_out = Path(args.salida_md).resolve() if args.salida_md else (out_dir / "resultado_validacion.md")
    csv_out = Path(args.salida_csv).resolve() if args.salida_csv else (out_dir / "resultado_validacion.csv")

    generate_reports(all_evaluations, md_out, csv_out, args.modo)

    print(f"[+] Validación completada ({len(all_evaluations)} entrega(s) evaluada(s)).")
    print(f"    - Informe detallado (Markdown): {md_out}")
    print(f"    - Calificaciones (CSV):         {csv_out}")
    print()
    for student, ev in all_evaluations.items():
        total = sum(r.awarded_score for r in ev.criteria_results)
        scores_str = " | ".join(f"C{r.criterion_num}: {fmt_score(r.awarded_score)}/{fmt_score(r.max_score)}" for r in ev.criteria_results)
        flags = []
        if ev.needs_manual_review:
            flags.append("DIAGNÓSTICO: REVISIÓN MANUAL")
        if ev.ai_risk_level in ("MEDIA", "ALTA"):
            flags.append(f"IA: {ev.ai_risk_level}")
        flag_str = f"  [{', '.join(flags)}]" if flags else ""
        print(f"  * {student}: {fmt_score(total)} / 10 pts  ({scores_str}){flag_str}")


if __name__ == "__main__":
    main()
