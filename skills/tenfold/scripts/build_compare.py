#!/usr/bin/env python3
"""Builds <root>/compare.html: two (or more) shortlisted concepts side by side, bigger than the gallery.

Each column: the icon at 256/128/64/32/16 on a light and a dark strip, the mark, its one-colour
version, the mark on a dark ground, and the onboarding screens scaled to the column width.

usage: python3 build_compare.py <root> <folder> <folder> [<folder> ...] [--hash-template "#{n}s"]
  <folder> is a name under <root>/concepts/, e.g. 01-mascot
  --hash-template  the fragment appended to onboarding.html for screen n; use the "settled frame"
                   flag your designers were told to support (default "#{n}"). It can be given once
                   per folder as folder=template, e.g. 01-mascot="#{n}s".
The renderer cannot show an animation: a settled still frame is what a screenshot of this page shows.
"""
import argparse
import html
import re
from pathlib import Path


def read(p):
    try:
        return p.read_text(encoding="utf-8")
    except OSError:
        return ""


def title_of(folder):
    for line in read(folder / "README.md").splitlines():
        line = line.strip()
        if line.startswith("#"):
            return re.sub(r"^\d+\s*[·.:-]?\s*", "", line.lstrip("# ").strip())
    return folder.name


def column(root, name, template):
    folder = root / "concepts" / name
    rel = f"concepts/{name}"
    has = lambda f: (folder / f).exists()

    def strip(bg, fg):
        imgs = "".join(f'<img src="{rel}/icon.svg" width="{s}" height="{s}" alt="">' for s in (256, 128, 64, 32, 16))
        return f'<div class="strip" style="background:{bg};color:{fg}">{imgs}</div>'

    out = [f'<section class="col"><h2>{html.escape(name[:2])} {html.escape(title_of(folder))}</h2>']
    if has("icon.svg"):
        out += [strip("#f4f1ea", "#111"), strip("#17181b", "#eee")]
    ex = []
    if has("mark.svg"):
        ex.append(f'<span><img src="{rel}/mark.svg" width="48" height="48" alt=""> mark</span>')
    if has("mark-mono.svg"):
        ex.append(f'<span style="color:#111"><img src="{rel}/mark-mono.svg" width="32" height="32" alt=""> mono 32</span>')
        ex.append(f'<span style="color:#111"><img src="{rel}/mark-mono.svg" width="16" height="16" alt=""> mono 16</span>')
    if has("mark.svg"):
        ex.append(f'<span style="background:#17181b;color:#eee;padding:6px 10px;border-radius:8px"><img src="{rel}/mark.svg" width="32" height="32" alt=""> mark on dark</span>')
    if ex:
        out.append('<div class="ex">' + "".join(ex) + "</div>")
    if has("onboarding.html"):
        for i in (1, 2, 3):
            frag = template.replace("{n}", str(i))
            out.append(f'<div class="fr"><b>{i}</b><iframe src="{rel}/onboarding.html{frag}"></iframe></div>')
        out.append(f'<p><a href="{rel}/onboarding.html" target="_blank">open the full onboarding</a> · <a href="{rel}/README.md" target="_blank">README</a></p>')
    out.append("</section>")
    return "\n".join(out)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("root")
    ap.add_argument("folders", nargs="+")
    ap.add_argument("--hash-template", default="#{n}")
    a = ap.parse_args()
    root = Path(a.root).resolve()

    cols = []
    for f in a.folders:
        name, _, tpl = f.partition("=")
        cols.append(column(root, name, tpl or a.hash_template))
    page = f"""<!doctype html><html lang="en"><meta charset="utf-8"><title>Compare</title>
<style>
body{{margin:0;font:15px/1.45 -apple-system,system-ui,sans-serif;background:#ece9e2;color:#18181b}}
header{{padding:20px 32px 6px}}h1{{margin:0;font-size:24px}}header p{{margin:4px 0 0;color:#555}}
.cols{{display:grid;grid-template-columns:repeat({len(cols)},1fr);gap:24px;padding:16px 32px 48px}}
.col{{background:#fff;border-radius:14px;padding:18px 20px;box-shadow:0 1px 3px #0002}}
h2{{margin:0 0 10px;font-size:19px}}
.strip{{display:flex;align-items:flex-end;gap:20px;padding:16px;border-radius:10px;margin-bottom:8px}}
.ex{{display:flex;gap:18px;align-items:center;margin:8px 0 14px;color:#555;font-size:13px}}.ex span{{display:flex;align-items:center;gap:6px}}
.fr{{position:relative;width:100%;aspect-ratio:3/2;overflow:hidden;border-radius:8px;background:#222;margin-bottom:10px}}
.fr iframe{{position:absolute;left:0;top:0;width:960px;height:640px;border:0;transform-origin:0 0;pointer-events:none}}
.fr b{{position:absolute;left:8px;top:6px;z-index:2;font-size:12px;background:#000a;color:#fff;border-radius:8px;padding:0 7px}}
a{{color:#2557d6}}
</style>
<header><h1>Side by side</h1><p>Icons on light and dark, mark variants, then the first-run screens (settled frame).</p></header>
<div class="cols">
{chr(10).join(cols)}
</div>
<script>
function fit(){{document.querySelectorAll('.fr').forEach(c=>{{c.querySelector('iframe').style.transform='scale('+c.clientWidth/960+')'}})}}
addEventListener('load',fit);addEventListener('resize',fit);fit();
</script></html>"""
    (root / "compare.html").write_text(page, encoding="utf-8")
    print(f"wrote {root / 'compare.html'} ({len(cols)} columns)")


if __name__ == "__main__":
    main()
