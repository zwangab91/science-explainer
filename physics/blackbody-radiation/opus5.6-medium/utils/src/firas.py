# web/firas.json from the published COBE/FIRAS table: frequency (1/cm), brightness (MJy/sr), uncertainty (kJy/sr)
import json
rows=[l.split() for l in open('firas.txt') if len(l.split())==3 and not l.startswith('#')]
json.dump([[float(r[0]),float(r[1]),float(r[2])] for r in rows],open('web/firas.json','w'))
