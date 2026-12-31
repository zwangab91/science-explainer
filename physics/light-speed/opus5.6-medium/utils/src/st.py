import os;ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
import json,sys
c={x['id']:x for x in json.load(open(ROOT+'/out/cues.json'))['cues']}
print(' '.join(f"{c[a.split(':')[0]]['start']+(float(a.split(':')[1]) if ':' in a else 0)*(c[a.split(':')[0]]['end']-c[a.split(':')[0]]['start']):.2f}" for a in sys.argv[1:]))
