import gzip,json
from fontTools.pens.recordingPen import replayRecording
from fontTools.pens.cu2quPen import Cu2QuPen
from fontTools.pens.ttGlyphPen import TTGlyphPen
from controls import signs,extras
from register import read_register,valid

def expand(cmap,glyphs,metrics,name,nexus,add):
    ids=read_register()
    for ch,d in extras.items():
        add(name(ch),nexus(d));cmap[ord(ch)]=name(ch)
    for label,_,d in signs:
        ch=ids['segni:'+label]
        if label=='Pellet (⸱)':
            parts=nexus(d)
            parts[0].simplify()
            outer=max(parts[0].contours,key=lambda p:abs(p.area))
            parts=[outer]
        elif d: parts=nexus(d)
        else: parts=[p.transform(-1,0,0,1,720,0) for p in nexus(next(x[2] for x in signs if x[0]=='Prow r.'))]
        add(name(ch),parts);cmap[ord(ch)]=name(ch)
    with gzip.open('disegni.json.gz','rt') as src:
        drawings=json.load(src)
    valid(set(drawings)=={k for k in ids if not k.startswith('segni:')},'Contorni e registro non allineati')
    for ident,(width,records) in drawings.items():
        ch=ids[ident];pen=TTGlyphPen(None)
        replayRecording(records,Cu2QuPen(pen,0.85,reverse_direction=False))
        key=name(ch);glyphs[key]=pen.glyph()
        metrics[key]=(width,min(x for x,y in glyphs[key].coordinates))
        cmap[ord(ch)]=key
    valid(all(ord(ch) in cmap for ch in ids.values()),'Disegno mancante')
