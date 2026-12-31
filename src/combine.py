from pathlib import Path
from fontTools.merge import Merger
from fontTools import subset
from fontTools.ttLib import TTFont
from fontTools.ttLib.scaleUpem import scale_upem

def combine(src,folder,style):
    files=[str(src)]
    taken=set(TTFont(src).getBestCmap())
    if style=='Symbols':return TTFont(src)
    editorial='NotoSans-Light' if style=='Crawford' else 'NotoSerif-Regular'
    for script,blocks in [(editorial,[(32,126),(160,0x24f),(0x300,0x3ff),(0x1e00,0x1fff),(0x2000,0x206f),(0x20a0,0x20cf),(0x2150,0x2188),(0x2190,0x2199),(0x2212,0x2212),(0x25cc,0x25cc)]),('Kharoshthi',[(0x10a00,0x10a5f)]),('Brahmi',[(0x11000,0x1107f)]),('Phoenician',[(0x10900,0x1091f)])]:
        f=TTFont(script+'.ttf')
        if f['head'].unitsPerEm!=1000:scale_upem(f,1000)
        codes={v for a,b in blocks for v in range(a,b+1)}-taken
        opts=subset.Options()
        opts.glyph_names=True;opts.hinting=False
        opts.layout_features=['kern','mark','mkmk','ccmp','locl'] if script==editorial else ['*']
        sub=subset.Subsetter(options=opts);sub.populate(unicodes=codes)
        sub.subset(f)
        taken.update(f.getBestCmap())
        path=str(folder/(script+'-sub.ttf'))
        f.save(path);files.append(path)
    return Merger().merge(files)
