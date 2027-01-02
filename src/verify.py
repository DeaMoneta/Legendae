from register import ROOT,read_register,valid
import csv,json,os,re,subprocess,tempfile,ots,hashlib
from pathlib import Path
from fontTools.ttLib import TTFont
os.chdir(ROOT)
ids=read_register()
reserved=set(range(0xf300,0xf505))
snap,legacy=json.load(open('src/legacy.json'))
seq=Path('nessi.txt').read_text().split()
rows=json.load(open('src/legende.json'))
def shape(file,strings,features='liga'):
    return subprocess.check_output(['hb-shape',str(file),'--features='+features],input='\n'.join(strings)+'\n',text=True).splitlines()
def check(file,cmap):
    valid(set(legacy)<=set(cmap),'Mancano codici 0.3')
    for features in ['liga','liga,ss01']:
        items=rows+seq
        lines=shape(file,items,features)
        valid(len(lines)==len(items),'Numero di righe errato')
        total=0
        for row,line in zip(items,lines):
            target=[seq.index(s) for s in re.findall(r'[A-ZΑ-Ω](?:͡[A-ZΑ-Ω])+',row)]
            result=list(map(int,re.findall(r'nexus(\d+)=',line)))
            valid(result==target and 'uni0361' not in line and '.notdef' not in line,(row,line))
            total+=len(result)
        valid(total-len(seq)==1015,'Copertura nessi')
    valid('nexus' not in shape(file,['ROMA P AE NT M͡A͡Z'])[0],'Nesso improprio')
    valid('uni0050' in shape(file,['P'])[0] and 'P.closed' in shape(file,['P'],'ss01')[0],'P isolata')
    valid('uni03A1' in shape(file,['Ρ'],'ss01')[0],'Rho greca')
    valid(shape(file,['AV'])!=shape(file,['AV'],'-kern'),'Kerning assente')
    for text in ['ΒΑΣΙΛΕΩΣ ΑΛΕΞΑΝΔΡΟΥ','𐨨𐨱𐨪𐨗𐨯 𐨟𐨿𐨪𐨟𐨪𐨯','𑀫𑀳𑀸𑀭𑀸𑀚𑀲','𐤖𐤗','[ABC] (D) | 0123456789 àèéìòù']:
        valid('.notdef' not in shape(file,[text])[0],text)
from fontTools.pens.areaPen import AreaPen
def check_joins(font):
    """A joined sign has one exterior contour and only genuine counters."""
    import pathops
    glyphs=font.getGlyphSet()
    for i,text in enumerate(seq):
        key='nexus'+str(i)
        glyph=font['glyf'][key]
        valid((glyph.yMin,glyph.yMax)==(0,700),'Altezza: '+text)
        valid(len(set(glyph.coordinates))==len(glyph.coordinates),'Punti duplicati: '+text)
        path=pathops.Path()
        glyphs[key].draw(path.getPen())
        contours=list(path.contours)
        valid(sum(c.clockwise for c in contours)==1,'Parti disgiunte: '+text)
        valid(all(c.area>1000 for c in contours),'Microcavità: '+text)
        simple=pathops.simplify(path,clockwise=True)
        valid(len(list(simple.contours))==len(contours) and abs(simple.area-path.area)<5,
              'Sovrapposizioni: '+text)

for bold in (False,True):
 baseline={}
 for base in ['Legendae','Legendae-Crawford','Legendae-Symbols']:
  face=base+('-Bold' if bold else '')
  regular=TTFont(ROOT/'font'/(base+'.ttf'))
  for path in [Path('font',face+'.ttf'),Path('web',face+'.woff2')]:
    result=ots.sanitize(str(path),capture_output=True)
    valid(result.returncode==0 and not result.stderr,result.stderr)
    f=TTFont(path);cmap=f.getBestCmap()
    valid(f['OS/2'].fsType==0 and abs(f['head'].fontRevision-(1.1 if bold else 1))<0.0001,face)
    valid({i for i in cmap if 0xe000<=i<=0xf8ff}==set(map(ord,ids.values())) and not reserved.intersection(cmap),'Codice riservato visibile')
    valid(regular.getBestCmap()==cmap,face)
    valid(f['OS/2'].usWeightClass==(700 if bold else 400),face)
    valid(f['name'].getDebugName(1)==regular['name'].getDebugName(1),face)
    valid(f['name'].getDebugName(2)==('Bold' if bold else 'Regular'),face)
    valid(bool(f['head'].macStyle&1)==bool(f['OS/2'].fsSelection&32)==bold,face)
    gs=f.getGlyphSet()
    if bold:
        rg=regular.getGlyphSet()
        for key in [cmap[ord(ch)] for ch in ids.values()]+[k for k in gs.keys() if k.startswith('nexus')]:
            areas=[]
            for src in (rg,gs):
                pen=AreaPen(src)
                src[key].draw(pen)
                areas.append(abs(pen.value))
            valid(areas[1]>areas[0],(face,key,areas))
    for ident,ch in ids.items():
        if path.suffix=='.ttf':
            pen=AreaPen(gs)
            gs[cmap[ord(ch)]].draw(pen)
            valid(pen.value<0,'Orientamento: '+ident)
        glyph=f['glyf'][cmap[ord(ch)]]
        valid(glyph.numberOfContours>0 and glyph.yMax-glyph.yMin>40 and glyph.xMax-glyph.xMin>15,ident)
        sig=(tuple(glyph.coordinates),tuple(glyph.endPtsOfContours),tuple(v&1 for v in glyph.flags),f['hmtx'][cmap[ord(ch)]])
        valid(baseline.setdefault(ident,sig)==sig,ident)
    if base!='Legendae-Symbols':
        check_joins(f)
        with tempfile.TemporaryDirectory() as tmp:
            dest=Path(tmp,'test.ttf');f.flavor=None;f.save(dest)
            check(dest,cmap)
    print(path,len(cmap),'codici, OTS OK, registro OK')
print(len(ids),'segni invarianti fra le tre famiglie per ciascun peso.',len(rows),'legende RRC, 1015 nessi, 89 sequenze OK.')
