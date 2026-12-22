import json,re,math,subprocess,sys,yaml
R='/home/claude/exiles_build/out/mods/the_exiles/maps/'; m=sys.argv[1]; stem=m.split('.')[0]; out=m.endswith('odm')
subprocess.run(['/home/claude/oy327/openyamm-studio/build/oymap','export',R+m,'--out','/tmp/x.json'],stdout=subprocess.DEVNULL,cwd='/home/claude/oy327')
d=json.load(open('/tmp/x.json'))['map']; lua=open(R+stem+'.lua',encoding='utf-8').read()
T={}
for a in re.finditer(r'^-- (\S+)\nRegisterEvent\((\d+), "((?:[^"\\]|\\.)*)"(.*?)\nend(?:, "((?:[^"\\]|\\.)*)")?\)',lua,re.M|re.S): T[int(a[2])]=(a[1],a[3],a[5])
if out:
    t=d['terrain'];N=128;H=t['height_map']
    def land(x,y):
        gx=x/512+64;gy=64-y/512;i=min(max(int(gx),0),126);j=min(max(int(gy),0),126);fx=gx-i;fy=gy-j;h=lambda a,b:H[b*N+a]*32
        return h(i,j)*(1-fx)*(1-fy)+h(i+1,j)*fx*(1-fy)+h(i,j+1)*(1-fx)*fy+h(i+1,j+1)*fx*fy
P={}
def add(e,c,n,z0): P.setdefault(e,[]).append((c,n,z0))
def faces(V,F):
    for f in F:
        e=f.get('cog_triggered') or 0
        if not e: continue
        p=[V[i] for i in f['vertices']]; c=[sum(q[k] for q in p)/len(p) for k in range(3)]; n=[x/65536 for x in f['plane_normal']]; ar=max(math.dist(p[0],q) for q in p); add(e,c,n,min(q[2] for q in p))
if out:
    for b in d['bmodels']: faces(b['vertices'],b['faces'])
else: faces(d['vertices'],d['faces'])
sc=yaml.safe_load(open(R+stem+'.scene.yml',encoding='utf-8')); hid=set()
for e in (sc.get('entities') or d.get('entities') or []):
    ev=e.get('event_id_primary') or 0; ev=ev if 0<ev<30000 else (e.get('event_id_secondary') or 0); p=e['position']; p=p if isinstance(p,list) else [p['x'],p['y'],p['z']]
    if ev: add(ev,[p[0],p[1],p[2]+40],[0,0,1],p[2])
S=[];K=[]
ONLY=set(map(int,sys.argv[2].split(',')))
P={e:L for e,L in P.items() if e in ONLY}
for e,L in sorted(P.items()):
    print(e,[(tuple(round(v) for v in c),z0) for c,n,z0 in L][:3])
    poses=[]
    for c,n,z0 in L:
        flat=math.hypot(n[0],n[1])
        ds=[(n[0]/flat,n[1]/flat)] if flat>.5 else [(math.cos(k*math.pi/4),math.sin(k*math.pi/4)) for k in range(8)]
        for u in ds:
            for r in (110,190) if not out else (150,240):
                x,y=c[0]+u[0]*r,c[1]+u[1]*r; z=land(x,y) if out else z0
                for dz in (24,40,56,72,96):
                  z=z0-dz
                  poses.append((x,y,z,math.degrees(math.atan2(-u[1],-u[0]))%360,math.degrees(math.atan2(c[2]-z-160,r))))
    step=max(1,len(poses)//60); poses=poses[::step][:70]
    for q in poses: K.append((e,q))
y='''id: clk
title: clicks
world: mm6
mode: faithful
mods: {fixture: /home/claude/exiles_build/out/mods}
steps:
  - new_game_flow: {start_map: pillarpass.odm}
  - setup_shortcut: {kind: immortal, value: true}
  - advance_runtime: {seconds: 0.3, present_dialogs: true}
  - play_lua: {source: "for i=1,6 do if not close() then break end end"}
'''
if not out: y+='  - load_map: {map: %s}\n  - advance_runtime: {seconds: 0.3, present_dialogs: true}\n  - play_lua: {source: "for i=1,6 do if not close() then break end end; clear_hostiles(30000)"}\n'%m
else: y+='  - play_lua: {source: "clear_hostiles(90000)"}\n'
for e,q in K: y+='  - set_pose: {map: %s, x: %d, y: %d, z: %d, yaw_degrees: %.1f, pitch_degrees: %.1f}\n  - play_lua: {source: "for i=1,3 do if not close() then break end end; log(\\"HV %d|\\"..hover())"}\n'%((m,)+q+(e,))
open('/tmp/clk.yml','w').write(y); json.dump({str(k):v for k,v in T.items()},open('/tmp/clk.json','w')); json.dump(sorted(P),open('/tmp/clkp.json','w')); print(m,len(P),'events with a thing to click,',len(K),'poses')
