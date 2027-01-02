import sys,os,subprocess,tempfile
from pathlib import Path
from register import ROOT
from fontTools.ttLib import TTFont
os.chdir(ROOT/'src')
if len(sys.argv)==1:
    for face in ('Regular','Crawford','Symbols'):
        subprocess.run([sys.executable,'build.py',face],check=True)
    from bold import build
    build()
    sys.exit()
style=sys.argv[1]
assert style in ('Regular','Crawford','Symbols')
family='DeaMoneta Legendae'+('' if style=='Regular' else ' '+style)
filename='Legendae'+('' if style=='Regular' else '-'+style)
import pathops as po
from fontTools.svgLib.path import parse_path
from fontTools.fontBuilder import FontBuilder
from fontTools.pens.ttGlyphPen import TTGlyphPen
from fontTools.pens.cu2quPen import Cu2QuPen
from fontTools.feaLib.builder import addOpenTypeFeaturesFromString

def line(d,w=74):
    p=po.Path()
    parse_path(d,p.getPen())
    if w:
        p.stroke(w,po.LineCap.BUTT_CAP,po.LineJoin.MITER_JOIN,4)
        p.convertConicsToQuads()
    return [p]

def stem(x,h=700):
    return line(f'M{x} 0V{h}',86)+line(f'M{x-101} 15H{x+101} M{x-101} {h-15}H{x+101}',30)

def bar(y,x,end):
    return line(f'M{x} {y}H{end}',48)
def arms(x):
    return bar(676,x,x+385)+bar(350,x,x+310)+line(f'M{x+377} 700v-122 M{x+305} 410v-120',33)
def foot(x):
    return bar(24,x,x+401)+line(f'M{x+395} 0v130',32)
def bowl(x):
    return line(f'M{x} 674h151c312 0 301 -345 0 -345H{x}',58)
def leg(x):
    return line(f'M{x+155} 330l238 -304h69',63)
def oval():
    return line('M305 -10C-91 -10 -107 710 305 710C701 710 717 -10 305 -10Z M315 34C586 34 572 666 295 666C24 666 38 34 315 34Z',0)
a=line('M0 9L264 686',50)+line('M248 700L284 700L568 0H470Z',0)+bar(250,104,410)+line('M-65 15H97 M431 15H615',30)
v=line('M0 700L258 0H291L92 700Z',0)+line('M270 10L539 690',50)+line('M-46 685H169 M441 685H614',30)
n=stem(0)+stem(510)+line('M0 675L510 25')
m=stem(0)+stem(644)+line('M0 680L318 53L644 680',62)
c=line('M548 508V688L505 650C267 811 0 649 0 338C0 27 317 -132 566 96L535 132C308 -55 99 52 99 358C99 656 388 786 516 508Z',0)
s=line('M418 521V696L379 655C242 767 24 696 24 525C24 299 391 322 391 147C391 10 118 -32 42 186H10V3L55 46C226 -86 475 18 475 191C475 403 101 407 101 562C101 692 340 721 386 521Z',0)
x=line('M0 680L510 20',89)+line('M0 20L510 680',51)+line('M-74 685H106 M412 685H584 M-74 15H106 M412 15H584',30)
t=line('M-235 676H235 M-218 700V565 M218 700V565',48)
g={'A':a,'B':stem(0)+bowl(0)+line('M130 329C552 329 523 28 188 28H0',62),
'C':c,'D':stem(0)+line('M0 669H143C648 669 649 31 143 31H0',66),
'E':stem(0)+arms(0)+foot(0),'F':stem(0)+arms(0),'G':c+line('M552 96V314H345',58),
'H':stem(0)+stem(465)+bar(350,0,465),'I':stem(0),'J':line('M0 685V180Q0 -51 -242 70',78)+line('M-103 685H103',30),
'K':stem(0)+line('M0 283L420 680',54)+line('M150 423L458 20',88)+line('M324 685H521 M361 15H545',30),
'L':stem(0)+foot(0),'M':m,'N':n,'O':oval(),'P':stem(0)+bowl(0),'Q':oval()+line('M295 140Q478 -96 660 -85',55),
'R':stem(0)+bowl(0)+leg(0),'S':s,'T':stem(0)+t,
'U':line('M0 700V229C0 -47 463 -47 463 229V700',68)+line('M-95 685H95 M368 685H558',30),
'V':v,'W':v+[p.transform(1,0,0,1,380,0) for p in v],'X':x,
'Y':stem(0,310)[:1]+line('M-102 15H102',30)+line('M-240 683L0 310L240 683',69),'Z':bar(676,0,486)+bar(24,0,486)+line('M451 680L35 20',78)}
for greek,latin in zip('ΑΒΕΖΗΙΚΜΝΟΡΤΥΧϹϜ','ABEZHIKMNOPTYXCF'):
    g[greek]=g[latin]
g.update({'Γ':stem(0)+arms(0)[0:1]+line('M377 700v-125',33),
'Δ':a[:2]+bar(24,-23,561),'Θ':oval()+bar(350,160,450),'Λ':a[:2]+a[3:],
'Ξ':bar(670,0,510)+bar(350,63,447)+bar(30,0,510),'Π':stem(0)+stem(465)+bar(676,0,465),
'Σ':line('M487 669H30L314 366L30 31H501',64),'Φ':stem(0)+line('M0 134C-379 134 -379 566 0 566C379 566 379 134 0 134Z',65),
'Ψ':stem(0)+line('M-265 679C-265 95 265 95 265 679',70),
'Ω':line('M-18 32H190C-88 219 5 675 294 675C583 675 676 219 398 32H606',66),
'Ↄ':[p.transform(-1,0,0,1,560,0) for p in c],
'·':line('M0 350L65 415L130 350L65 285Z',0),'•':line('M0 350C0 490 210 490 210 350C210 210 0 210 0 350Z',0),
'★':line('M300 680L371 443L624 443L419 298L500 59L300 208L100 59L181 298L-24 443L229 443Z',0),
'✳':line('M0 350H614 M307 43V657 M90 133L524 567 M90 567L524 133',52),
'𐆖':x+bar(350,-36,546),'𐆗':v+bar(350,0,540),
'𐆘':stem(0)+stem(401)+[p.transform(1,0,0,1,530,0) for p in s]+bar(350,-122,1052),
'☧':stem(0)+bowl(0)+line('M-272 622L276 56 M276 622L-272 56',58),
'.':line('M0 0V95',95),'/':line('M0 -65L312 755',47),'-':bar(300,0,252),' ':[],'͡':line('M-375 752Q0 932 375 752',30)})
from nessi import paths
def nexus(d):
    # Stroke separately to avoid winding cancellations at shared junctions.
    weight=7.5 if style=="Crawford" else 8.5
    strokes=po.Path()
    for segment in d.split('M')[1:]:
        strokes.addPath(po.simplify(line('M'+segment,weight)[0],clockwise=True))
    union=po.simplify(strokes,clockwise=True)
    lo,hi=4-weight/2,96+weight/2
    limits=line(f'M-100 {lo}H350V{hi}H-100Z',0)[0]
    face=po.op(union,limits,po.PathOp.INTERSECTION,clockwise=True)
    scale=700/(hi-lo)
    return [face.transform(7,0,0,scale,0,-lo*scale)]
closed=g['P']
g['P']=line('M0 0V664H142C360 664 392 482 277 358',76)
lig={seq:nexus(paths[seq]) for seq in sorted(paths)}
an=line('M-336 -12L-12 688',62)+bar(250,-218,0)
lig.update({'ΑΡ':an+g['Ρ'],'ΜΗ':m+bar(351,644,1074)+stem(1074),'ΠΡ':g['Π']+bowl(465),
'ΑΝ':an+n,'ΝΤ':n+[p.transform(1,0,0,1,510,0) for p in t]})
# Clip the serif capitals to the same cap height as the Latin ligatures.
if style=='Regular':
    box=line('M-1000 0H2500V700H-1000Z',0)[0]
    for seq in ('ΑΡ','ΜΗ','ΠΡ','ΑΝ','ΝΤ'):
        lig[seq]=[po.op(part,box,po.PathOp.INTERSECTION,clockwise=True) for part in lig[seq]]
if style=='Crawford':
    # Match the unserifed stems of the Greek capitals in the light face.
    greek={
        'ΑΡ':'M0 -3L48 96H76C120 96 120 47 76 47H48M48 96V0M20 38H48',
        'ΜΗ':'M0 0V96L48 4L96 96V0M96 49H158M158 0V100',
        'ΠΡ':'M0 0V96H104C146 96 146 47 104 47H75M75 96V0',
        'ΑΝ':'M0 -3L48 96L123 4V100M48 96V0M20 38H48',
        'ΝΤ':'M0 0V96L84 4V96M42 96H126',
    }
    lig.update({key:nexus(path) for key,path in greek.items()})
g['Æ']=line('M0 10L382 688',57)+bar(253,139,382)+[p.transform(1,0,0,1,382,0) for p in g['E']]
def name(ch):
    return 'u%05X'%ord(ch) if ord(ch)>65535 else 'uni%04X'%ord(ch)
if style=='Crawford':
    sans=TTFont('NotoSans-Light.ttf')
    gs=sans.getGlyphSet()
    from fontTools.pens.recordingPen import DecomposingRecordingPen
    def outline(ch):
        p=po.Path()
        pen=DecomposingRecordingPen(gs)
        gs[sans.getBestCmap()[ord(ch)]].draw(pen)
        pen.replay(p.getPen())
        return [p.transform(.98,0,0,.98,0,0)]
    for ch in 'ABCDEFGHIJKLMNOPQRSTUVWXYZΑΒΓΔΕΖΗΘΙΚΛΜΝΞΟΠΡΣΤΥΦΧΨΩÆϹϜ':
        if ord(ch) in sans.getBestCmap():g[ch]=outline(ch)
    closed=g['P']
    g['P']=line('M0 0V678H142C377 678 412 490 292 354',49)
    g['·']=line('M0 350C0 423 110 423 110 350C110 277 0 277 0 350Z',0)
    g['Ↄ']=[p.transform(-1,0,0,1,560,0) for p in g['C']]
if style=='Symbols':
    g={ch:p for ch,p in g.items() if ch in ' ·•★✳☧Ↄ𐆖𐆗𐆘'}
    lig={}
cmap={ord(ch):name(ch) for ch in g}
glyphs={}
metrics={}
def add(key,parts):
    p=po.Path()
    for part in parts:
        q=po.simplify(part,clockwise=True)
        p.addPath(q)
    p=po.simplify(p,clockwise=True)
    left,_,right,_=p.bounds
    pad=53 if style=="Crawford" and not key.startswith("uniF") else 47
    if key in {name(ch) for ch in "OGCQΟΘϹ"}:pad=38
    dx=pad-left
    width=round(right-left+2*pad)
    if key==name(' '):width=300
    if key==name('͡'):width=dx=0
    pen=TTGlyphPen(None)
    p.transform(1,0,0,1,dx,0).draw(Cu2QuPen(pen,1))
    if key.startswith('nexus'):
        pen.points=[(round(x),0 if y<3 else 700 if y>697 else round(y)) for x,y in pen.points]
        # Remove collapsed segments after rounding, retaining on-curve nodes.
        for i in range(len(pen.points)-1,0,-1):
            if i-1 in pen.endPts:continue
            if pen.points[i]==pen.points[i-1]:
                drop=i if pen.types[i-1] else i-1
                del pen.points[drop],pen.types[drop]
                pen.endPts=[j-(j>=i) for j in pen.endPts]
    glyphs[key]=pen.glyph()
    metrics[key]=(width,round(left+dx))
add('.notdef',line('M0 32H420V668H0Z',52))
for ch,parts in g.items():add(name(ch),parts)
if style!='Symbols':add('P.closed',closed)
rules=[]
for i,(seq,parts) in enumerate(lig.items()):
    add('nexus%d'%i,parts)
    chars=list(map(name,'͡'.join(seq)))
    marked=" ".join(c+"'" for c in chars)
    rules.append(f"lookup L{i} {{ ignore sub uni0361 {marked}, {marked} uni0361; sub {marked} by nexus{i}; }} L{i};")
from expand import expand
expand(cmap,glyphs,metrics,name,lambda d:[p.transform(6.8,0,0,6.8,0,10) for p in line(d,9)],add)
fb=FontBuilder(1000,isTTF=True)
fb.setupGlyphOrder(list(glyphs))
fb.setupCharacterMap(cmap)
fb.setupGlyf(glyphs)
fb.setupHorizontalMetrics(metrics)
fb.setupHorizontalHeader(ascent=1069,descent=-306)
fb.setupNameTable(dict(familyName=family,styleName='Regular',uniqueFontIdentifier='1.000;DMNT;'+family.replace(' ',''),fullName=family+' Regular',psName=family.replace(' ','')+'-Regular',version='Version 1.000'))
fb.setupOS2(version=4,sTypoAscender=1069,sTypoDescender=-306,usWinAscent=1069,usWinDescent=306,fsType=0)
fb.setupPost()
if lig:
    pairs={}
    for left,right,amount in [('AΑ','VTWYΤΥ',-58),('TVWYΤΥ','AΑ',-58),('L','TVWY',-64),('FΡP','AΑ',-40),('TAΤΑ','ΟO',-23),('OΟ','AΑ',-21),('VWTY','·.',-46),('ΛΔ','ΤΥ',-41),('ΤΥ','ΛΔ',-41),('R','TV',-15)]:
        for l in left:
            for r in right:
                pairs[l,r]=amount
    kern=' '.join(f'pos {name(l)} {name(r)} {v};' for (l,r),v in pairs.items())
    features='languagesystem DFLT dflt; languagesystem latn dflt; languagesystem grek dflt; feature liga {'+'\n'.join(rules)+'} liga; feature ss01 { featureNames { name "P chiusa"; }; sub uni0050 by P.closed; } ss01; feature kern {'+kern+'} kern;'
    addOpenTypeFeaturesFromString(fb.font,features)
from combine import combine
with tempfile.TemporaryDirectory() as td:
    directory=Path(td)
    fb.save(directory/'core.ttf')
    font=combine(directory/'core.ttf',directory,style)
# FontTools merges lookups by script. Reorder feature tags and remap language systems.
for table in ('GSUB','GPOS'):
    if table not in font:continue
    t=font[table].table
    records=t.FeatureList.FeatureRecord
    order=sorted(range(len(records)),key=lambda i: records[i].FeatureTag)
    mapping={old:new for new,old in enumerate(order)}
    t.FeatureList.FeatureRecord=[records[i] for i in order]
    assert not getattr(t,'FeatureVariations',None)
    for record in t.ScriptList.ScriptRecord:
        script=record.Script
        for lang in [script.DefaultLangSys]+[r.LangSys for r in script.LangSysRecord]:
            if lang is None:continue
            lang.FeatureIndex=sorted(mapping[i] for i in lang.FeatureIndex)
            if lang.ReqFeatureIndex!=65535:lang.ReqFeatureIndex=mapping[lang.ReqFeatureIndex]
font['head'].fontRevision=1
font['head'].created=font['head'].modified=3881520000
font.recalcTimestamp=False
os2=font['OS/2']
os2.fsType=0
os2.achVendID='DMNT'
os2.usWeightClass=400
os2.fsSelection=0xC0
os2.sTypoAscender=font['hhea'].ascent=1069
os2.sTypoDescender=font['hhea'].descent=-306
os2.sTypoLineGap=font['hhea'].lineGap=0
os2.usWinAscent=max(1069,max(getattr(g,'yMax',0) for g in font['glyf'].glyphs.values()))
os2.usWinDescent=max(306,-min(getattr(g,'yMin',0) for g in font['glyf'].glyphs.values()))
os2.sCapHeight=700
os2.sxHeight=535 if lig else 0
os2.recalcUnicodeRanges(font)
os2.recalcCodePageRanges(font)
os2.recalcAvgCharWidth(font)
for code,value in [(8,'DeaMoneta'),(9,'Lorenzo Moretti'),(11,'https://github.com/DeaMoneta/Legendae'),(0,'DeaMoneta Legendae. Noto subsets: Copyright 2015-2021 Google LLC. Copyright 2022 The Noto Project Authors. Monograms: ANS PELLA and BIGR.'),(13,'SIL Open Font License, Version 1.1'),(14,'https://openfontlicense.org')]:
    font['name'].setName(value,code,3,1,1033)
font.save(ROOT/'font'/(filename+'.ttf'))
font.flavor='woff2'
font.save(ROOT/'web'/(filename+'.woff2'))
