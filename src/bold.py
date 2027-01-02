"""Build static Bold companions from the unmodified 1.0 Regular masters."""
from collections import Counter
from fontTools.ttLib import TTFont
from fontTools.pens.ttGlyphPen import TTGlyphPen
from fontTools.pens.recordingPen import DecomposingRecordingPen
from fontTools.pens.cu2quPen import Cu2QuPen
import pathops as po
from register import ROOT

def contours(p):
    return sorted((c.clockwise,c.area) for c in p.contours if c.area>20)

def outline(glyph,gs):
    drawing=DecomposingRecordingPen(gs)
    glyph.draw(drawing)
    p=po.Path()
    drawing.replay(p.getPen())
    return p

def increase(path,width,nexus):
    # Unite the stroke with the fill before rounding. Limit sharp mitres.
    edge=path.transform(1,0,0,1,0,0)
    edge.stroke(width,po.LineCap.BUTT_CAP,po.LineJoin.MITER_JOIN,1.6)
    edge.convertConicsToQuads()
    thick=po.op(path,edge,po.PathOp.UNION,clockwise=True)
    # Keep cap and baseline alignment. Allow small marks to grow vertically.
    left,bottom,right,top=path.bounds
    lo,hi=thick.bounds[1::2]
    if nexus: bottom,top=0,700
    sy=(top-bottom)/(hi-lo) if top-bottom>380 else 1
    thick=thick.transform(1,0,0,sy,0,(top+bottom-sy*(hi+lo))/2)
    pen=TTGlyphPen(None)
    thick.draw(Cu2QuPen(pen,0.5))
    # A rounded mitre can collapse to one point at font resolution.
    if nexus:
        pen.points=[(round(x),round(y)) for x,y in pen.points]
        for i in range(len(pen.points)-1,0,-1):
            if i-1 in pen.endPts or pen.points[i]!=pen.points[i-1]:continue
            j=i if pen.types[i-1] else i-1
            del pen.points[j],pen.types[j]
            pen.endPts=[v-(v>=i) for v in pen.endPts]
    return pen.glyph()

def draw(g):
    p=po.Path()
    g.draw(p.getPen(),None)
    return p

def expand(path,target,nexus):
    ref=contours(path)
    for w in dict.fromkeys([target,round(target*.85),round(target*.7),round(target*.55),round(target*.4),10,7,4,2]):
        try:
            g=increase(path,w,nexus)
            result=draw(g)
            after=contours(result)
            if len(after)!=len(ref) or any(a!=b or (not a and y<x*.32) for (a,x),(b,y) in zip(ref,after)):
                continue
            if result.area<=path.area:continue
            if nexus:
                if len(set(g.coordinates))!=len(g.coordinates) or min(y for a,y in after)<=1000:continue
                simple=po.simplify(result,clockwise=True)
                if len(list(simple.contours))!=len(ref) or abs(simple.area-result.area)>=5:continue
            return g,w
        except (po.PathOpsError,ValueError,ZeroDivisionError):
            continue
    return None,0

def build():
    shared={}
    for face in ['Legendae','Legendae-Crawford','Legendae-Symbols']:
        original=ROOT/'font'/(face+'.ttf')
        f=TTFont(original,recalcTimestamp=False)
        gs=TTFont(original).getGlyphSet()
        signs={v for k,v in f.getBestCmap().items() if 0xe000<=k<=0xf8ff}
        stats=Counter()
        for key in f.getGlyphOrder():
            if key in shared:
                f['glyf'][key],f['hmtx'][key]=shared[key]
                continue
            if not f['glyf'][key].numberOfContours:continue
            path=outline(gs[key],gs)
            if not len(path):continue
            nexus=key.startswith('nexus')
            target=30 if key in signs else (37 if nexus else 42)
            if face.endswith('Crawford') and key not in signs:target=35 if nexus else 40
            path=po.simplify(path,clockwise=True)
            if 'uniEC23'<=key<='uniEC2A':
                # Price series with an almost tangent device inside a ring.
                # Inset only the device so its terminals remain clear.
                inset=po.Path()
                for c in path.contours:
                    if c.bounds[2]-c.bounds[0]<550:
                        c=c.transform(.875,0,0,.875,50,43.75)
                    inset.addPath(c)
                path=inset
                target=26
            glyph,w=expand(path,target,nexus)
            stats['sign' if key in signs else 'nexus' if nexus else 'text',w]+=1
            if not glyph and key not in signs and not nexus:
                # Overlapping accent components may unite at the heavy weight.
                glyph,w=increase(path,target,False),target
            if not glyph:raise ValueError((face,key))
            width,lsb=f['hmtx'][key]
            advance=round(w*.6) if width else 0
            glyph.coordinates.translate((advance//2,0))
            glyph.recalcBounds(None)
            f['glyf'][key]=glyph
            f['hmtx'][key]=(width+advance,glyph.xMin)
            if key in signs:shared[key]=glyph,f['hmtx'][key]
        print(face,stats,flush=True)
        name=f['name']
        family=name.getDebugName(1)
        ps=family.replace(' ','')+'-Bold'
        labels={2:'Bold',3:'1.100;DMNT;'+ps,4:family+' Bold',5:'Version 1.100',6:ps}
        for n in list(name.names):
            if n.nameID in labels:
                name.setName(labels[n.nameID],n.nameID,n.platformID,n.platEncID,n.langID)
        f['head'].macStyle=1
        f['head'].fontRevision=1.1
        os=f['OS/2']
        os.usWeightClass=700
        os.fsSelection=0xA0
        os.recalcAvgCharWidth(f)
        os.usWinAscent=max(os.usWinAscent,max(getattr(f['glyf'][k],'yMax',0) for k in f.getGlyphOrder()))
        os.usWinDescent=max(os.usWinDescent,max(-getattr(f['glyf'][k],'yMin',0) for k in f.getGlyphOrder()))
        f.save(ROOT/'font'/(face+'-Bold.ttf'))
        f.flavor='woff2'
        f.save(ROOT/'web'/(face+'-Bold.woff2'))

if __name__=='__main__':build()
