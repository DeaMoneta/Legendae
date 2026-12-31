"""Il registro è append-only. Gli identificativi restano riservati anche dopo il ritiro."""
import csv,json,hashlib
from pathlib import Path
ROOT=Path(__file__).resolve().parent.parent
def valid(condition,reason):
    if not condition: raise ValueError(reason)
def read_register():
    data=json.loads((ROOT/'registro.json').read_text(),object_pairs_hook=unique_keys)
    legacy,old_chars=json.loads((ROOT/'src/legacy.json').read_text())
    for ident,code in legacy.items():
        valid(data.get(ident)==code,'Codice 0.3 alterato: '+ident)
    # Impronta della mappa 1.0 in ordine canonico, indipendente dalle righe del CSV.
    frozen={key:code for key,code in data.items() if key in legacy}
    digest=hashlib.sha256(json.dumps(sorted(frozen.items())).encode()).hexdigest()
    valid(digest=="29bf540900f20880919ee3b8c97c2586b6e8661185532f3a80008c42eea07be7","La mappa della 1.0 è stata alterata")
    rows=list(csv.DictReader((ROOT/'Simboli.csv').open(encoding='utf-8-sig')))
    mapping={}; used=set()
    for row in rows:
        key=row['Serie']+':'+row['ID']
        ch=row['Glifo']
        valid(len(ch)==1 and 0xE000<=ord(ch)<=0xF8FF,'Fuori PUA: '+key)
        valid(data.get(key)==row['Codice']==f'U+{ord(ch):04X}','Conflitto CSV: '+key)
        valid(ch not in used and key not in mapping,'Duplicato: '+key)
        mapping[key]=ch;used.add(ch)
    valid(mapping.keys()==data.keys(),'Indice e registro non allineati')
    return mapping
def unique_keys(pairs):
    valid(len(dict(pairs))==len(pairs),'ID duplicato')
    return dict(pairs)

