# usage: extra.py : upload the larger second archives of a film (one-time slots in /tmp/up/u.json) and note them for build.py
import json,subprocess as s,hashlib,base64,os,sys
PF='PROJECT_FILES/'
E={'magnets':[(f'magnets-blender-frames-{i}.tar',f'magnets/rebuild/blender-frames-{i}.tar',f'blender-frames-{i}.tar','optional: original Blender pictures, for the closest match') for i in(1,2,3)],
   'dark-matter':[('dark-matter-simulation-data.tar.gz','dark-matter/simulation-data.tar.gz','simulation-data.tar.gz','optional: recorded simulation results, to skip step 2')],
   'renormalization':[(f'renormalization-render-data.tar.gz.0{i}',f'renormalization/render-data.tar.gz.0{i}',f'render-data.tar.gz.0{i}','recorded simulation results, unpacked by unpack.sh') for i in range(6)],
   'cosmic-inflation':[('cosmic-inflation-hall-pictures.tar','cosmic-inflation/hall-pictures.tar','hall-pictures.tar','optional: finished Blender pictures of the tea hall, saves about 50 minutes')],
   'entropy':[('entropy-egg-simulation.bin.xz','entropy/rebuild/egg-simulation.bin.xz','egg-simulation.bin.xz','optional: recorded egg simulation, only for remaking the pictures on a different processor')],
   'shrinking':[('shrinking-plates-close-up.tar','shrinking/rebuild/plates-close-up.tar','plates-close-up.tar','optional: six more finished Blender skin pictures, unpack over the first archive; without it setup.sh installs Blender and build.sh makes them again')],
   'molecule':[(f'molecule-motion.tar.part{i}',f'molecule/rebuild/motion.tar.part{i}',f'motion.tar.part{i}','needed: recorded motion of the molecules') for i in(1,2)]}
h='/tmp/w/rbextra.json';D=json.load(open(h)) if os.path.exists(h) else {}; U=json.load(open('/tmp/up/u.json'))
for f in sys.argv[1:] or E:
    L=[]
    for name,src,save,why in E[f]:
        b=open(PF+src,'rb').read()
        r=json.loads(s.run(['curl','-fsS','--retry','3','-X','PUT','-H','Content-Type: '+('application/gzip' if name.endswith('gz') else 'application/x-tar'),'-T',PF+src,U[f'{f}/{name}']],check=True,capture_output=True,text=True).stdout)
        assert r['md5Hash']==base64.b64encode(hashlib.md5(b).digest()).decode(); print('ok',name,len(b))
        L.append(dict(url=f'https://storage.googleapis.com/science-explainer-films/physics/{f}/opus5.6-medium/{name}',name=save,size=len(b),sha=hashlib.sha256(b).hexdigest(),why=why))
    D[f]=L; json.dump(D,open(h,'w'),indent=1)
