from register import ROOT
import csv,json,unicodedata as ud
from fontTools.ttLib import TTFont
from pathlib import Path
from collections import defaultdict
from register import read_register
available=read_register()
groups=defaultdict(list)
for row in csv.DictReader((ROOT/'Simboli.csv').open(encoding='utf-8-sig')):
 s,k,n,l,ch,r,u,c=row.values()
 if s+':'+k not in available:continue
 label={'pella':'Hellenistic · Alexander','bigr':'Hellenistic · Baktria','segni':'Hellenistic · Simboli'}[s]
 if s=='bigr':title=n.replace(' Monogram ',' ').replace('Bopearachchi','Bop.').replace('Kharoshthi','Khar.')
 elif s=='pella':title=k.split('.')[-1]
 else:title=n
 groups[label].append([ch,title,c])
for i,v in enumerate((ROOT/'nessi.txt').read_text().split()):
 groups['Roman Republic' if i<84 else 'Hellenistic · Legature'].append([v,v.replace('͡',''),'lat.' if i<84 else 'gr.'])
for cp in sorted(TTFont(ROOT/'font/Legendae.ttf').getBestCmap()):
 if 0xe000<=cp<=0xf8ff:continue
 ch=chr(cp);cat=ud.category(ch)
 if cat[0] in 'CZ':ch='';name=ud.name(chr(cp),'Control').lower()
 else:name=''
 if cat.startswith('M'):ch='◌'+ch
 groups['Unicode'].append([ch,name,f'U+{cp:04X}'])
order=['Roman Republic','Hellenistic · Alexander','Hellenistic · Baktria','Hellenistic · Simboli','Hellenistic · Legature','Unicode']
(ROOT/'src/atlas.json').write_text(json.dumps([[k,groups[k]] for k in order],ensure_ascii=False))
