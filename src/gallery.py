from register import ROOT,read_register
import csv,json,base64,unicodedata as ud
from fontTools.ttLib import TTFont
from pathlib import Path
d=read_register()
rows=[]
for row in csv.DictReader((ROOT/'Simboli.csv').open(encoding='utf-8-sig')):
 s,k,n,l,ch,r,u,c=row.values()
 rows.append([s,k,n,l,ch,r,u,c])
rrc={r['Testo']:r['Primo esempio RRC'] for r in csv.DictReader((ROOT/'RRC.csv').open())}
for v in (ROOT/'nessi.txt').read_text().split():
 k=v.replace('͡','');ref=rrc.get(v,'')
 rows.append(['rrc' if ref else 'greek',k,k+(' · '+ref if ref else ' · Greco'),'',v,ref,'','U+0361'])
for cp in sorted(TTFont(ROOT/'font/Legendae.ttf').getBestCmap()):
 if 0xe000<=cp<=0xf8ff:continue
 c=chr(cp);name=ud.name(c,'U+%04X'%cp)
 rows.append(['unicode',name,name.title(),'',c,'','',f'U+{cp:04X}'])
samples=['ΒΑΣΙΛΕΩΣ ΑΛΕΞΑΝΔΡΟΥ  '+d['pella:monogram.price.119'],'ΒΑΣΙΛΙΣΣΗΣ ΑΓΑΘΟΚΛΕΙΑΣ','𐨨𐨱𐨪𐨗𐨯 𐨟𐨿𐨪𐨟𐨪𐨯 𐨢𐨿𐨪𐨨𐨁𐨐𐨯 𐨯𐨿𐨟𐨿𐨪𐨟𐨯','𑀫𑀳𑀸𑀭𑀸𑀚𑀲','OPEI · P·BLAS · R͡O͡M͡A · OP͡E͡I͡M͡I']
samples.insert(0,samples.pop())
html=(ROOT/'src/page.html').read_text().replace('@@DATA@@',json.dumps(dict(rows=rows,samples=samples),ensure_ascii=False).replace('<','\\u003c'))
web=ROOT/'web'
(web/'index.html').write_text(html)
css=(web/'legendae.css').read_text()
for path in web.glob('*.woff2'):
 css=css.replace(path.name,'data:font/woff2;base64,'+base64.b64encode(path.read_bytes()).decode())
(ROOT/'Tastiera.html').write_text(html.replace('<link rel="stylesheet" href="legendae.css">','<style>'+css+'</style>'))
