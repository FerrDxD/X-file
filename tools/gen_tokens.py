#!/usr/bin/env python3
"""Hasilkan game/ui/tokens.rpy dari design-token.json.

Satu sumber kebenaran token desain ada di design-token.json (lihat
ARCHITECT.md bagian 9). Skrip ini hanya dijalankan saat development;
file keluaran TIDAK diedit manual.

Pemakaian:
    python tools/gen_tokens.py
    python tools/gen_tokens.py --check   # hanya validasi, tanpa tulis file
"""

import argparse
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
# Sumber kebenaran: root (struktur ARCHITECT.md) atau docs/ (lokasi cadangan)
SRC = next((p for p in (ROOT / "design-token.json", ROOT / "docs" / "design-token.json")
            if p.exists()), ROOT / "design-token.json")
OUT = ROOT / "game" / "ui" / "tokens.rpy"

# Regex referensi gaya W3C DTCG: {primitive.color.paper.100}
REF = re.compile(r"\{([^{}]+)\}")


def resolve(value, tokens, seen=()):
    """Lacak referensi lintas lapis sampai ketemu nilai mentah."""
    if not isinstance(value, str):
        return value
    match = REF.fullmatch(value.strip())
    if not match:
        # Nilai campuran (mis. "0 1px ... {a} ..."), ganti per bagian
        def sub(m):
            v = resolve("{" + m.group(1) + "}", tokens, seen)
            return str(v)
        return REF.sub(sub, value) if REF.search(value) else value

    path = match.group(1).split(".")
    key = ".".join(path)
    if key in seen:
        raise ValueError("Siklus referensi token: " + " -> ".join(seen + (key,)))

    node = tokens
    for part in path:
        if not isinstance(node, dict) or part not in node:
            raise KeyError("Referensi token tidak ditemukan: {" + key + "}")
        node = node[part]

    if isinstance(node, dict) and "$value" in node:
        return resolve(node["$value"], tokens, seen + (key,))
    raise ValueError("Referensi menuju grup, bukan token: {" + key + "}")


def flatten(obj, tokens, prefix=(), out=None):
    """Kumpulkan semua token menjadi {nama_varian: nilai}."""
    if out is None:
        out = {}
    for key, value in obj.items():
        if key.startswith("$"):
            continue
        if isinstance(value, dict) and "$value" in value:
            name = "_".join(prefix + (key,))
            out[name] = resolve(value["$value"], tokens)
        elif isinstance(value, dict):
            flatten(value, tokens, prefix + (key,), out)
    return out


def to_rpy_name(flat_name):
    """'color-primary' -> 'TOKEN_COLOR_PRIMARY'; angka jadi bagian nama."""
    parts = flat_name.replace("-", "_").split("_")
    ident = []
    for p in parts:
        ident.append(p if p.isalpha() or p.isidentifier() else "_" + p if p else "_")
    return ("TOKEN_" + "_".join(ident)).upper()


def py_literal(value):
    if isinstance(value, bool):
        return str(value)
    if isinstance(value, (int, float)):
        return str(value)
    return json.dumps(str(value), ensure_ascii=False)


def build_rpy(tokens):
    sections = [
        ("primitive", tokens.get("primitive", {})),
        ("semantic", tokens.get("semantic", {})),
        ("component", tokens.get("component", {})),
        ("dark_semantic", (tokens.get("dark") or {}).get("semantic", {})),
    ]

    lines = [
        "# DIHASILKAN dari design-token.json oleh tools/gen_tokens.py.",
        "# JANGAN diedit manual; ubah JSON lalu jalankan generator lagi.",
        "",
        "# Prioritas init -100: token harus siap sebelum style dan layar lain.",
        "init -100 python:",
    ]

    seen = set()
    for section, body in sections:
        if not body:
            continue
        flat = flatten(body, tokens, (section,) if section != "dark_semantic"
                       else ("dark", "semantic"))
        lines.append("    # === %s ===" % section.upper())
        for name in sorted(flat):
            var = to_rpy_name(name)
            if var in seen:
                raise ValueError("Nama konstanta duplikat: " + var)
            seen.add(var)
            lines.append("    %s = %s" % (var, py_literal(flat[name])))
        lines.append("")

    # Indeks akses fleksibel untuk layar: TOKENS["color_primary"]
    lines.append("    TOKENS = {")
    for section, body in sections:
        if not body:
            continue
        prefix = ("dark", "semantic") if section == "dark_semantic" else (section,)
        for name in sorted(flatten(body, tokens, prefix)):
            var = to_rpy_name(name)
            lines.append('        "%s": %s,' % (name, var))
    lines += ["    }", ""]
    return "\n".join(lines)


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--check", action="store_true",
                    help="validasi saja, jangan tulis file")
    args = ap.parse_args()

    if not SRC.exists():
        sys.exit("Sumber tidak ditemukan: %s" % SRC)

    tokens = json.loads(SRC.read_text(encoding="utf-8"))
    content = build_rpy(tokens)

    if args.check:
        print("OK: %d baris token valid." % len(content.splitlines()))
        return

    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(content, encoding="utf-8", newline="\n")
    print("Tulis: %s (%d baris)" % (OUT, len(content.splitlines())))


if __name__ == "__main__":
    main()
