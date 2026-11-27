#!/usr/bin/env python3
"""Builds <root>/index.html: one page that shows every designer's concept side by side.

For each folder in <root>/concepts/: the icon at 128/64/32/16 on a light and a dark strip, the
mark and its one-colour version, the README's heading and first paragraph, and the onboarding
screens in live iframes (onboarding.html#1..#3) that can be clicked through. Optionally a
baseline card for today's icon.

usage: python3 build_gallery.py <root> [--title TEXT] [--intro TEXT] [--baseline icon.svg]
                                       [--names names.json] [--screens 3]

  <root>/concepts/NN-name/{icon.svg, mark.svg, mark-mono.svg, onboarding.html, README.md}
  --names   a JSON object {"01": "Card title", ...} that overrides the title read from a README
            (use it when two designers picked the same name or a title carries process words)
Missing files are skipped, never an error.
"""
import argparse
import html
import json
import re
import urllib.parse
from pathlib import Path


def read(p):
    try:
        return p.read_text(encoding="utf-8")
    except OSError:
        return ""


def heading_and_pitch(readme):
    name, pitch = "", ""
    for line in readme.splitlines():
        line = line.strip()
        if not line:
            continue
        if not name and line.startswith("#"):
            name = line.lstrip("# ").strip()
            continue
        if name and not line.startswith("#"):
            pitch = line
            break
    return name, pitch


def sizes_row(src, bg, fg):
    cells = "".join(f'<img src="{src}" width="{s}" height="{s}" alt="">' for s in (128, 64, 32, 16))
    return f'<div class="strip" style="background:{bg};color:{fg}">{cells}</div>'


def card(folder, names, screens):
    rel = f"concepts/{folder.name}"
    num = folder.name.split("-")[0]
    name, pitch = heading_and_pitch(read(folder / "README.md"))
    name = re.sub(r"^\d+\s*[·.:-]?\s*", "", name) or folder.name
    name = names.get(num, name)
    pitch = re.sub(r"^\*\*[^*]+\*\*\s*", "", pitch).replace("**", "")
    has = lambda f: (folder / f).exists()
    parts = [f'<section class="card" id="{html.escape(folder.name)}">']
    parts.append(f'<h2><span class="n">{html.escape(num)}</span> {html.escape(name)}</h2>')
    if pitch:
        parts.append(f'<p class="pitch">{html.escape(pitch)}</p>')
    if has("icon.svg"):
        parts.append(sizes_row(f"{rel}/icon.svg", "#f4f1ea", "#111"))
        parts.append(sizes_row(f"{rel}/icon.svg", "#17181b", "#eee"))
    extra = []
    if has("mark.svg"):
        extra.append(f'<span><img src="{rel}/mark.svg" width="48" height="48" alt=""> mark</span>')
    if has("mark-mono.svg"):
        extra.append(
            f'<span class="mono"><img src="{rel}/mark-mono.svg" width="32" height="32" alt=""> mono 32</span>'
            f'<span class="mono"><img src="{rel}/mark-mono.svg" width="16" height="16" alt=""> mono 16</span>'
        )
    if extra:
        parts.append('<div class="extras">' + "".join(extra) + "</div>")
    if has("onboarding.html"):
        frames = "".join(
            f'<div class="fr"><iframe loading="lazy" src="{rel}/onboarding.html#{i}" title="screen {i}"></iframe><b>{i}</b></div>'
            for i in range(1, screens + 1)
        )
        parts.append(f'<div class="frames">{frames}</div>')
        parts.append(
            f'<p class="open"><a href="{rel}/onboarding.html" target="_blank">open the full onboarding</a>'
            f' · <a href="{rel}/README.md" target="_blank">README</a></p>'
        )
    else:
        parts.append('<p class="pitch">(no onboarding.html delivered)</p>')
    parts.append("</section>")
    return "\n".join(parts)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("root")
    ap.add_argument("--title", default="Design concepts")
    ap.add_argument("--intro", default="Each card: the icon at 128, 64, 32 and 16 px on light and dark, then the first-run screens. Click \"open the full onboarding\" to use it (arrow keys work).")
    ap.add_argument("--baseline", default="")
    ap.add_argument("--names", default="")
    ap.add_argument("--screens", type=int, default=3)
    a = ap.parse_args()

    root = Path(a.root).resolve()
    concepts = root / "concepts"
    folders = sorted(p for p in concepts.iterdir() if p.is_dir()) if concepts.exists() else []
    names = json.loads(read(Path(a.names))) if a.names else {}
    cards = "\n".join(card(f, names, a.screens) for f in folders)

    baseline = ""
    if a.baseline:
        svg = read(Path(a.baseline))
        if svg:
            uri = "data:image/svg+xml;utf8," + urllib.parse.quote(svg)
            baseline = (
                '<section class="card base"><h2><span class="n">--</span> Today (the current icon)</h2>'
                + sizes_row(uri, "#f4f1ea", "#111")
                + sizes_row(uri, "#17181b", "#eee")
                + "</section>"
            )

    page = f"""<!doctype html><html lang="en"><meta charset="utf-8"><title>{html.escape(a.title)}</title>
<style>
:root{{color-scheme:light dark}}
body{{margin:0;font:15px/1.45 -apple-system,system-ui,sans-serif;background:#ece9e2;color:#18181b}}
header{{padding:28px 32px 8px}} h1{{margin:0 0 4px;font-size:26px}} header p{{margin:0;color:#555}}
.grid{{display:grid;grid-template-columns:repeat(auto-fill,minmax(640px,1fr));gap:20px;padding:20px 32px 60px}}
.card{{background:#fff;border-radius:14px;padding:18px 20px;box-shadow:0 1px 3px #0002}}
.card.base{{opacity:.8}}
h2{{margin:0 0 6px;font-size:18px}} .n{{display:inline-block;min-width:28px;color:#888;font-variant-numeric:tabular-nums}}
.pitch{{margin:0 0 12px;color:#444}}
.strip{{display:flex;align-items:flex-end;gap:18px;padding:14px;border-radius:10px;margin-bottom:8px}}
.extras{{display:flex;gap:18px;align-items:center;margin:6px 0 10px;color:#555;font-size:13px}}
.extras span{{display:flex;align-items:center;gap:6px}} .extras .mono{{color:#111}}
.frames{{display:flex;gap:8px;margin-top:6px}}
.fr{{position:relative;width:200px;height:134px;overflow:hidden;border-radius:6px;background:#ddd}}
.fr iframe{{width:960px;height:640px;border:0;transform:scale(.2083);transform-origin:0 0;pointer-events:none}}
.fr b{{position:absolute;left:6px;top:4px;font-size:11px;background:#000a;color:#fff;border-radius:8px;padding:0 6px}}
.open{{margin:8px 0 0;font-size:13px}} a{{color:#2557d6}}
</style>
<header><h1>{html.escape(a.title)}</h1><p>{html.escape(a.intro)}</p></header>
<div class="grid">
{baseline}
{cards}
</div></html>"""
    (root / "index.html").write_text(page, encoding="utf-8")
    print(f"wrote {root / 'index.html'} ({len(folders)} concepts)")


if __name__ == "__main__":
    main()
