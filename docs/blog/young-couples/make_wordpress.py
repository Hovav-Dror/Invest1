"""Turn post.md into HTML for the WordPress classic editor ("Text" tab), in the style of the previous posts.

Writes post-wordpress.html (to paste) and preview.html (same content with the local images).
Upload the young-couples-*.png files to the media library first: UPLOADS must match the month they land in.
"""
import html
import re
from pathlib import Path

HERE = Path(__file__).resolve().parent
UPLOADS = "https://quantitatively.club/wp-content/uploads/2026/12/"
LIST = 'dir="rtl" style="margin:0 0 1.3em; padding:0 1.55em 0 0; list-style-position:outside; list-style-type:%s;"'
CAPTION = 'style="margin:.7em 0 0; padding-right:.75em; border-right:2px solid #a5b7c9; font-size:.92em; line-height:1.6;"'


def inline(s):
    s = html.escape(s, quote=False)
    s = re.sub(r"\[([^\]]+)\]\((\S+)\)", r'<a href="\2" target="_blank" rel="noopener noreferrer">\1</a>', s)
    s = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", s)
    return re.sub(r"(?<!\*)\*(?!\*)(.+?)\*", r"<em>\1</em>", s)


def png_size(name):
    b = (HERE / name).read_bytes()
    return int.from_bytes(b[16:20], "big"), int.from_bytes(b[20:24], "big")


blocks = [b.strip() for b in (HERE / "post.md").read_text().split("\n\n") if b.strip()]
blocks = blocks[3:]  # title, subtitle and byline are WordPress fields
out, i = [], 0
while i < len(blocks):
    b = blocks[i]
    if b == "## השורה התחתונה":
        out.append("<!--more-->")
        out.append('<div style="margin:1.4em 0 1.8em; padding:1em 1.15em; border-right:4px solid #233b55; background-color:#f1f5f9; color:#1f2937;">'
                   f'<h2 style="margin:0 0 .45em; font-size:1.3em; line-height:1.35; color:#233b55;">{b[3:]}</h2>'
                   f'<p style="margin:0 0 .6em;">{inline(blocks[i+1])}</p><p style="margin:0;">{inline(blocks[i+2])}</p></div>')
        i += 3
        continue
    image = re.fullmatch(r"!\[(.*)\]\((.*)\)", b)
    if image:
        alt, name = image.groups()
        w, h = png_size(name)
        src = UPLOADS + name
        out.append(f'<figure style="margin:1.5em 0 1.1em;"><a href="{src}"><img class="aligncenter size-full" style="display:block; max-width:100%; height:auto; margin:0 auto;" '
                   f'src="{src}" alt="{html.escape(alt)}" width="{w}" height="{h}" /></a><figcaption {CAPTION}>{inline(blocks[i+1].strip("*"))}</figcaption></figure>')
        i += 2
        continue
    if b.startswith("#"):
        level = len(b) - len(b.lstrip("#"))
        out.append(f"<h{level}>{inline(b[level:].strip())}</h{level}>")
    elif re.match(r"(-|1\.) ", b):
        tag, style = ("ul", "disc") if b[0] == "-" else ("ol", "decimal")
        items = "\n".join(f"<li>{inline(re.sub(r'^(-|[0-9]+[.]) ', '', x))}</li>" for x in b.split("\n"))
        out.append(f"<{tag} {LIST % style}>\n{items}\n</{tag}>")
    else:
        out.append(f"<p>{inline(b)}</p>")
    i += 1

body = "\n\n".join(out) + "\n"
(HERE / "post-wordpress.html").write_text(body)
(HERE / "preview.html").write_text(
    '<!doctype html><html lang="he" dir="rtl"><meta charset="utf-8"><meta name="viewport" content="width=device-width">'
    '<style>body{max-width:580px;margin:2em auto;padding:0 16px;font:16px/1.66 "Libre Franklin",Arial,sans-serif;color:#333}</style>'
    f'<h1>{blocks and (HERE / "post.md").read_text().splitlines()[0][2:]}</h1>' + body.replace(UPLOADS, ""))
print(len(out), "blocks,", body.count("<figure"), "images")
