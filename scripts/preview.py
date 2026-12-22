"""Render the README swatches and Java sample from the three editor schemes."""

import json
import tomllib
from pathlib import Path
from xml.sax.saxutils import escape

ROOT = Path(__file__).resolve().parents[1]
MANIFEST = tomllib.loads((ROOT / "plugin.toml").read_text(encoding="utf-8"))
SAMPLE = [
    [("comment", "// One more line before dawn")],
    [("keyword", "class "), ("type", "Vampire"), ("punct", " {")],
    [("type", "  String "), ("property", "name"), ("punct", " = "),
     ("string", '"Dracula"'), ("punct", ";")],
    [],
    [("keyword", "  int "), ("function", "age"), ("punct", "("),
     ("keyword", "int "), ("param", "year"), ("punct", ") {")],
    [("keyword", "    return "), ("param", "year"), ("punct", " - "),
     ("number", "1897"), ("punct", ";")],
    [("punct", "  }")],
    [("punct", "}")],
]


def panel(entry, x):
    ui = json.loads((ROOT / entry["path"]).read_text(encoding="utf-8"))
    scheme = json.loads((ROOT / entry["editor-scheme"]).read_text(encoding="utf-8"))
    colors = ui["tokens"] | scheme["tokens"]
    label = scheme["name"].split(" · ")[-1] if " · " in scheme["name"] else "Dracula"
    yield f'<g transform="translate({x} 0)">'
    yield f'<rect width="372" height="320" rx="15" fill="{colors["--bg-frame"]}"/>'
    yield f'<rect x="1" y="52" width="370" height="267" rx="14" fill="{colors["--bg-editor"]}"/>'
    yield f'<text x="21" y="34" font-family="sans-serif" font-weight="bold" font-size="21" fill="{colors["--fg"]}">{escape(label)}</text>'
    for i, token in enumerate(("keyword", "number", "type", "function", "string")):
        color = colors["--syn-" + token]
        yield f'<circle cx="{251 + 23 * i}" cy="26" r="7" fill="{color}"/>'
    for number, spans in enumerate(SAMPLE, 1):
        y = 87 + (number - 1) * 28
        yield f'<text x="17" y="{y}" fill="{colors["--fg-line-number"]}">{number}</text>'
        code = "".join(
            f'<tspan fill="{colors["--syn-" + token]}">{escape(text)}</tspan>'
            for token, text in spans
        )
        yield f'<text x="45" y="{y}" xml:space="preserve">{code}</text>'
    for i, color in enumerate(("red", "magenta", "blue", "cyan", "green", "yellow")):
        yield f'<rect x="{21 + 55 * i}" y="299" width="52" height="4" rx="2" fill="{colors["--ansi-" + color]}"/>'
    yield "</g>"


if __name__ == "__main__":
    variants = MANIFEST["contributes"]["themes"]
    classic = [entry for entry in variants if not entry["path"].startswith("themes/islands-")]
    svg = ['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1140 320" font-family="monospace" font-size="18">',
           "<title>Dracula · Colorful · Alucard</title>"]
    for i, entry in enumerate(classic):
        svg.extend(panel(entry, i * 384))
    svg.append("</svg>")
    output = ROOT / "docs" / "preview.svg"
    output.parent.mkdir(exist_ok=True)
    output.write_text("\n".join(svg) + "\n", encoding="utf-8", newline="\n")
