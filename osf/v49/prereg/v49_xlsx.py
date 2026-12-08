"""Minimal .xlsx reader (standard library only): cell values of one worksheet, by (row, column letters).
Used by the MA2 join builder (names only) and by the scorer (values, inside the one scoring run).
Formula errors and blanks come back as None; numbers as float; strings as str."""
import re
import xml.etree.ElementTree as ET
import zipfile

NS = {"m": "http://schemas.openxmlformats.org/spreadsheetml/2006/main"}
_REF = re.compile(r"^([A-Z]+)(\d+)$")


def _shared_strings(z):
    if "xl/sharedStrings.xml" not in z.namelist():
        return []
    root = ET.fromstring(z.read("xl/sharedStrings.xml"))
    out = []
    for si in root.findall("m:si", NS):
        out.append("".join(t.text or "" for t in si.iter("{%s}t" % NS["m"])))
    return out


def read_cells(path, sheet="xl/worksheets/sheet1.xml", rows=None):
    """Dict {(row, col): value}. `rows` (a set of row numbers) restricts what is kept; the file is parsed once."""
    cells = {}
    with zipfile.ZipFile(path) as z:
        ss = _shared_strings(z)
        for _ev, el in ET.iterparse(z.open(sheet), events=("end",)):
            if el.tag != "{%s}c" % NS["m"]:
                continue
            m = _REF.match(el.get("r", ""))
            if not m:
                el.clear()
                continue
            col, row = m.group(1), int(m.group(2))
            if rows is not None and row not in rows:
                el.clear()
                continue
            t = el.get("t")
            v = el.find("m:v", NS)
            val = None
            if t == "s" and v is not None:
                val = ss[int(v.text)]
            elif t == "inlineStr":
                val = "".join(x.text or "" for x in el.iter("{%s}t" % NS["m"]))
            elif t == "e":
                val = None
            elif v is not None and v.text not in (None, ""):
                if t == "str":
                    val = v.text
                else:
                    try:
                        val = float(v.text)
                    except ValueError:
                        val = v.text
            cells[(row, col)] = val
            el.clear()
    return cells


def max_row(cells):
    return max(r for r, _ in cells) if cells else 0
