"""Render README.md to a PDF in this project directory using WeasyPrint."""

from html import escape
from pathlib import Path
import re
from weasyprint import HTML

folder = Path(__file__).resolve().parent
css = """
@page {
 size: A4; margin: 16mm 17mm 16mm;
 @top-right { content: 'powermod-tps54260'; font: 8pt 'DejaVu Sans'; color: #282627; }
 @bottom-left { content: 'Lightside Instruments AS  /  powermod-tps54260  /  Revision 0.2'; font: 8pt 'DejaVu Sans'; }
 @bottom-right { content: counter(page); font: 12pt 'DejaVu Sans'; }
}
@page :first { @top-right { content: none; } }
body { font: 9.5pt/1.36 'DejaVu Sans', sans-serif; color: #232022; }
.masthead { display: flex; align-items: end; justify-content: space-between; border-bottom: 2.4pt solid #8c1835; margin-bottom: 6pt; padding-bottom: 5pt; }
.masthead img { width: 84mm; height: auto; }
h1 { font-size: 15pt; font-weight: 600; line-height: 1.12; text-align: right; margin: 0 0 0 4mm; white-space: nowrap; }
.subtitle { text-align: right; font-size: 16pt; font-weight: 400; margin: 0 0 6pt; }
.subtitle strong { font-weight: 400; }
.edition { font-size: 8pt; text-align: right; margin-bottom: 10pt; }
h2 { color: #881632; font-size: 12pt; text-transform: uppercase; line-height: 1.15; margin: 9pt 0 4pt; padding-top: 5pt; border-top: 1.25pt solid #252223; break-after: avoid; }
.overview { display: flex; gap: 7mm; margin-bottom: 5pt; }
.overview section { width: 50%; }
.overview h2 { border:0; padding-top: 0; margin: 3pt 0 4pt; }
p { margin: 0 0 6pt; }
table { border-collapse: collapse; width: 100%; margin: 5pt 0 7pt; }
td, th { border: .45pt solid #a79ca0; padding: 2.4pt 5pt; vertical-align: top; }
th { text-align: left; background: #eee8e9; color: #2e1b22; }
td:first-child { width: 32%; }
tr { break-inside: avoid; }
table:nth-of-type(2) { font-size: 9pt; }
table:nth-of-type(2) td, table:nth-of-type(2) th { padding: 1.6pt 5pt; }
table:nth-of-type(2) td:first-child { width: 17%; }
figure { margin: 6pt 0; break-inside: avoid; }
figure img { display: block; width: 100%; }
figure:first-of-type img { max-width: 86%; margin: 0 auto; }
.module-photos { display: flex; justify-content: center; gap: 5mm; break-inside: avoid; }
.module-photos figure { width: 76mm; margin: 3pt 0; text-align: center; }
.module-photos .photo-frame { position: relative; height: 44mm; overflow: hidden; }
.module-photos .photo-frame img { position: absolute; width: 180mm; max-width: none; height: auto; left: -49mm; top: -55mm; }
.module-photos figcaption { margin-top: 3pt; }
.page-break { break-before: page; }
ul { padding-left: 1.3em; margin: 4pt 0 6pt; list-style: square; }
li { margin-bottom: 2pt; }
li::marker { color: #8c1835; }
a { color: #194e79; }

"""

css += """.overview li { margin-bottom: 1pt; line-height: 1.23; } .edition { margin-bottom: 7pt; }
"""

css += """.final-page { font-size: 9pt; line-height: 1.28; } .final-page p { margin-bottom: 4pt; } .final-page td, .final-page th { padding: 2pt 5pt; } .final-page h2 { margin-top: 7pt; }
"""

def inline(text):
    text = escape(text)
    text = re.sub(r'\[([^]]+)\]\(([^)]+)\)', r'<a href="\2">\1</a>', text)
    text = re.sub(r'\*\*([^*]+)\*\*', r'<strong>\1</strong>', text)
    return re.sub(r'`([^`]+)`', r'<code>\1</code>', text)

def table_row(line, tag):
    cells = (inline(cell.strip()) for cell in line.strip('|').split('|'))
    return '<tr>' + ''.join(f'<{tag}>{cell}</{tag}>' for cell in cells) + '</tr>'

for source in [folder / 'README.md']:
    blocks = []
    page_breaks = 0
    for block in source.read_text().strip().split('\n\n'):
        lines = block.splitlines()
        if lines[0].startswith('# '):
            blocks.append(f'<div class="masthead"><img src="lightside-logo.svg" alt="Lightside Instruments"><h1>{inline(lines[0][2:])}</h1></div>')
        elif lines[0].startswith('**5 V '):
            blocks.append(f'<p class="subtitle">{inline(lines[0])}</p>')
        elif lines[0].startswith('Lightside Instruments AS ·'):
            blocks.append(f'<p class="edition">{inline(lines[0])}</p>')
        elif lines[0] == '## Features':
            blocks.append('<div class="overview"><section><h2>Features</h2>')
        elif lines[0] == '## Description':
            blocks.append('</section><section><h2>Description</h2>')
        elif lines[0] == '## Design data':
            blocks.append('</section></div><h2>Design data</h2>')
        elif lines[0].startswith('## '):
            blocks.append(f'<h2>{inline(lines[0][3:])}</h2>')
        elif lines[0].startswith('!['):
            figures = []
            for line in lines:
                match = re.fullmatch(r'!\[([^]]+)\]\(([^)]+)\)', line)
                alt, src = map(escape, match.groups())
                img = f'<img src="{src}" alt="{alt}">'
                if len(lines) > 1:
                    img = f'<div class="photo-frame">{img}</div><figcaption>{alt}</figcaption>'
                figures.append(f'<figure>{img}</figure>')
            if len(figures) > 1:
                blocks.append('<div class="module-photos">' + ''.join(figures) + '</div>')
            else:
                blocks.extend(figures)
        elif lines[0].startswith('<div class="page-break">'):
            page_breaks += 1
            blocks.append('<div class="page-break"></div>' if page_breaks == 1 else '<section class="page-break final-page">')
        elif lines[0].startswith('- '):
            items = ''.join(f'<li>{inline(line[2:])}</li>' for line in lines)
            blocks.append(f'<ul>{items}</ul>')
        elif lines[0].startswith('|'):
            head = table_row(lines[0], 'th')
            body = ''.join(table_row(line, 'td') for line in lines[2:])
            blocks.append(f'<table><thead>{head}</thead><tbody>{body}</tbody></table>')
        elif re.match(r'^\d+\. ', lines[0]):
            items = (inline(re.sub(r'^\d+\. ', '', line)) for line in lines)
            blocks.append('<ol>' + ''.join(f'<li>{item}</li>' for item in items) + '</ol>')
        else:
            blocks.append(f'<p>{inline(" ".join(lines))}</p>')
    if page_breaks > 1:
        blocks.append('</section>')
    title = escape(source.read_text().splitlines()[0][2:])
    html = f'<!doctype html><html lang="en"><meta charset="utf-8"><title>{title}</title><style>{css}</style><body>{"".join(blocks)}</body></html>'
    output = folder / 'datasheet.pdf'
    HTML(string=html, base_url=folder.as_uri() + '/').write_pdf(output)
