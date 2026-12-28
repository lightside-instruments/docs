"""Rebuild board-outline.pdf with Python 3, Inkscape and pdfunite.
Coordinates in mm, component side. Fit-check estimates from 20261007_131825.jpg.
"""
from pathlib import Path
import json
from subprocess import run
from tempfile import TemporaryDirectory

root = Path(__file__).resolve().parent
pitch, pad, length, bore = 2.5, 1.5, 6.0, 0.9
slot, depth = 0.70, 5.3
# Physical groups, not electrical pin numbers. Top runs left to right.
# Sides run top to bottom. A dot is an unused site, | a cut after the site.
# Offsets are the first pad centres from the left or top datum.
rows = [
    ('T', 40.0, 'ooo|o'),
    ('L1', 8.75, 'o|oo'),
    ('L2', 20, 'ooo'),
    ('L3', 31.25, 'o.ooo|.o'),
    ('L4', 52.5, 'oo'),
    ('L5', 62, 'o|o'),
    ('R1', 5.5, 'o|o.oo|oooo'),
    ('R2', 32.5, 'ooo|o'),
    ('R3', 47.5, 'o|oo'),
    ('R4', 60, 'oooo|o'),
    ('R5', 78, 'o|oo'),
    ('R6', 107.25, 'oooo'),
    ('R7', 121.25, 'oo|o'),
    ('R8', 133, 'o.o'),
    ('R9', 144.75, 'o.o.o'),
]
# PCB silkscreen in component-side order. The last left label is obscured.
labels = {
    'T': 'X15', 'L1': 'X2', 'L2': 'X19', 'L3': 'X9', 'L4': 'X14', 'L5': 'X21?',
    'R1': 'X5 + X1', 'R2': 'X16', 'R3': 'X4', 'R4': 'X6', 'R5': 'X8',
    'R6': 'X11', 'R7': 'X22', 'R8': 'X10', 'R9': 'X12',
}
# Larger holes use the same local axes as the pads, relative to row start.
holes = {'T': [(11,4.5,3.2)], 'R9': [(2.5,3.75,2.6),(7.5,3.75,2.6)]}
def features(pattern):
    n = 0
    for symbol in pattern:
        if symbol == '|':
            yield 'slot', (n-.5)*pitch
        else:
            if symbol == 'o':
                yield 'pad', n*pitch
            n += 1

def text(x,y,t,size=3.1,bold=False,anchor='start'):
    drawing.append(f'<text x="{x}" y="{y}" font-size="{size}" text-anchor="{anchor}" font-weight="{700 if bold else 400}">{t}</text>')

def path(d,dash='none',width=.23):
    drawing.append(f'<path d="{d}" fill="none" stroke="#111" stroke-width="{width}" stroke-dasharray="{dash}"/>')

def hole(x,y,d):
    drawing.append(f'<circle cx="{x}" cy="{y}" r="{d/2}" fill="white" stroke="#111" stroke-width=".14"/>')

def row(name,pattern,transform,detail=False):
    drawing.append(f'<g transform="{transform}">')
    end = (len(pattern.replace('|',''))-1)*pitch
    if detail:
        path(f'M-1.2 0 H{end+1.2}',width=.13)
    for kind,x in features(pattern):
        if kind=='pad':
            drawing.append(f'<rect x="{x-pad/2}" y=".15" width="{pad}" height="{length}" fill="#95abb2" stroke="#233f48" stroke-width=".11"/>')
            hole(x,5.35,bore)
        else:
            # Erase just the mouth of the notch from the baseline.
            drawing.append(f'<rect x="{x-slot/2}" y="-.2" width="{slot}" height=".4" fill="white"/>')
            path(f'M{x-slot/2} 0 V{depth-slot/2} a{slot/2} {slot/2} 0 0 0 {slot} 0 V0',width=.15)
    for h in holes.get(name,[]): hole(*h)
    drawing.append('</g>')

def start(title,subtitle,num):
    drawing.clear()
    drawing.append('<svg xmlns="http://www.w3.org/2000/svg" width="210mm" height="297mm" viewBox="0 0 210 297"><g font-family="DejaVu Sans" fill="#142d35">')
    text(14,16,title,5.9,True)
    text(14,24,subtitle,3.3)
    path('M14 29 H196 M14 274 H196',width=.15)
    text(14,281,'Siemens EQ.6 series 300    /    7 October 2026 photographs    /    Fit check only',2.85)
    text(196,281,f'03     •     {num} / 2',2.85,True,'end')

def sheet1():
    start('Control board   /   Edge contacts','Component side   ·   A4 at 100%   ·   Estimated dimensions in mm',1)
    drawing.append('<g transform="translate(35 48)">')
    path('''M5 67 V60.2 H10.3 V57 H5 V51 H10.3 V47.6 H5 V30.4 H10.3 V27.5 H5
    V18 H10.3 V16 H5 V7 H10.4 V0 H54.7 V4 H60
    V28 H54.7 V31.3 H60 V43 H54.7 V45.5 H60
    V55.6 H54.7 V57.8 H60 V73 H54.7 V75.8 H60
    V117 H54.7 V119.3 H60 V128.5 H54.7 V132 H60 V139 H54.7 V141.2 H53 V143.3
    H60 V155.6 H56 V157 H60 V173 M0 154 V156 M19 186 H25''')
    path('M5 67 H10.3 V68 H0 V154 M0 156 V186 H19 M25 186 H60 V173','1.4 .9')
    for name,y,pattern in rows:
        mid=y+(len(pattern.replace('|',''))-1)*pitch/2
        if name=='T':
            tr=f'translate({y} 0)'
            text(mid,-2.4,name,2.8,True,'middle')
        elif name.startswith('R'):
            tr=f'translate(60 {y}) rotate(90)'
            text(63,mid+1,name,2.8,True)
        else:
            tr=f'translate(5 {y}) matrix(0 1 1 0 0 0)'
            text(1,mid+1,name,2.8,True,'end')
        row(name,pattern,tr)
    path('M-8 0 H-15 M-8 186 H-15 M-13 0 V186 M0 190 V197 M60 190 V197 M0 195 H60',width=.15)
    drawing.append('<g transform="translate(-15 93) rotate(-90)">')
    text(0,0,'≈ 186',3.4,False,'middle')
    drawing.append('</g>')
    text(30,201,'≈ 60',3.4,False,'middle')
    drawing.append('</g>')
    text(115,44,'Reading the drawing',4,True)
    for i,t in enumerate(['Solid lines follow the visible outline.','Dashes mark hidden or uncertain edges.',
        'Shaded rectangles show exposed metal.','White circles indicate apparent holes.',
        'The connector details are on page 2.']):
        text(115,53+5*i,t)
    text(115,90,'Estimated geometry',4,True)
    for i,(label,value) in enumerate([('Contact pitch','2.5'),('Pad width × length','1.5 × 6.0'),('Contact hole diameter','0.9'),('Key slot width × depth','0.7 × 5.3'),('Upper hole diameter','3.2'),('Two lower holes','Ø 2.6')]):
        text(115,99+7*i,label)
        text(193,99+7*i,value,3.1,True,'end')
    text(115,151,'Scale correction',4,True)
    for i,t in enumerate(['The lower three contacts span four','pitch intervals (10 mm). The first draft',
      'used five. The corrected photo fit gives','a length of about 186 mm. Check this',
      'against the board before using offsets.','','Only the exposed connector features',
      'are shown. Verify the reverse side,','hole sizes and keyways before layout.']):
        text(115,160+5*i,t)
    text(115,225,'Print check',4,True)
    path('M115 236 h50 M115 233 v6 M125 234 v4 M135 234 v4 M145 234 v4 M155 234 v4 M165 233 v6')
    text(115,246,'50 mm between the end marks')
    text(14,264,'Reference photo   20261007_131825.jpg    •    No measured scale was available.',3)

def sheet2():
    start('Contact map   /   Key positions','Each group is enlarged 3×. Read T from left to right and both sides from top to bottom.',2)
    text(14,37,'Each small drawing starts at the board edge. Metal extends inward. A narrow cut marks a key.',3.1)
    text(14,43,'The offset locates the first pad centre in mm from the top edge (T uses the leftmost board edge).',3.1)
    # Group order keeps the two sides in separate columns where possible.
    by_name={n:(y,p) for n,y,p in rows}
    for col,names in enumerate([['T','L1','L2','L3','L4','L5','R8','R9'],['R1','R2','R3','R4','R5','R6','R7']]):
        x=15+col*93
        for i,name in enumerate(names):
            y=52+i*26
            offset,pattern=by_name[name]
            text(x,y,f"{name}  /  {labels[name]}",3.1,True)
            text(x+27,y,f'Offset {offset:g}',2.85)
            text(x+79,y,f'Pads  {pattern.count("o")}    Keys  {pattern.count("|")}',2.65,False,'end')
            row(name,pattern,f'translate({x+4} {y+3}) scale(3)',True)
    text(108,235,'Reading the markings',3.3,True)
    text(108,241,'R1 starts with X5 (2 pads), then a gap',3)
    text(108,246,'and X1 (6 pads). Check L5 on the PCB.',3)
    text(108,251,'X13 and X17 are separate, off this map.',3)
    text(14,261,'L and R identify physical groups. X numbers refer to the board markings. A question mark means the label is uncertain.',2.85)
    text(14,267,'Pitch reference   Lumberg 3510, p. 3   ·   RAST 2.5 is a possible match. The connector type is unconfirmed.',2.85)

drawing=[]
with TemporaryDirectory() as tmp:
    pages=[]
    for index,fn in enumerate([sheet1,sheet2],1):
        fn()
        src=Path(tmp)/f'page{index}.svg'
        src.write_text('\n'.join(drawing+['</g></svg>']))
        pdf=src.with_suffix('.pdf')
        run(['inkscape',src,f'--export-filename={pdf}'],check=True)
        pages.append(pdf)
    run(['pdfunite',*pages,root/'board-outline.pdf'],check=True)
print(sum(p.count('o') for _,_,p in rows),'pads,',sum(p.count('|') for _,_,p in rows),'keys')

# Local pixel origins and pitches measured on the 1125 x 1500 overview.
photo_rows = [(675,16.3), (103,15), (173,15.6), (244,16.1), (381,16.4),
              (445,16.5), (95,15.6), (262,16.2), (361,16.6), (443,16.8),
              (565,17.3), (771,18.2), (873,18.7), (960,19.0), (1050,19.1)]
data = [[name,origin,step,list(features(pattern)),labels[name]]
        for (name,_,pattern),(origin,step) in zip(rows,photo_rows,strict=True)]
html = root/'board-outline.html'
before,rest = html.read_text().split('/* begin groups */')
_,after = rest.split('/* end groups */')
html.write_text(before+'/* begin groups */'+json.dumps(data)+'/* end groups */'+after)
