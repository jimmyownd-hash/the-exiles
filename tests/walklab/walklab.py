import subprocess,json,math,sys
class Core:
    def __init__(s):
        s.p=subprocess.Popen(['/home/claude/oy327/openyamm-studio/build/oymap','serve','--assets','assets_dev'],cwd='/home/claude/oy327',stdin=subprocess.PIPE,stdout=subprocess.PIPE,stderr=subprocess.DEVNULL,text=True); s.n=0
    def __call__(s,m,**p):
        s.n+=1; s.p.stdin.write(json.dumps({'jsonrpc':'2.0','id':s.n,'method':m,'params':p})+'\n'); s.p.stdin.flush()
        while True:
            r=json.loads(s.p.stdout.readline())
            if r.get('id')==s.n:
                if 'error' in r: raise Exception(r['error'])
                return r['result']
D='/home/claude/oy327/assets_dev/engine/data_tables/decoration_data.txt'
N=math.pi/2; F=1/60
def pos(r): return r['pose']['position']
def tests(C,eye,S,G,X,ys,yg,base,stepw):
    def go(x,y,z): C('walk.place',eye=[x,y,z+eye]); return pos(C('walk.step',yaw_radians=N,buttons=0,seconds=F,frames=60))
    out={}
    for name,b in (('walk',1),('run',17)):
        ok=[]
        for i,h in enumerate(S):
            go(X+i*stepw,ys-500,base); z=pos(C('walk.step',yaw_radians=N,buttons=b,seconds=F,frames=130 if b==1 else 50))
            mx=max([z[2]]+[0]); ok.append((h,round(z[2]-base),round(z[1]-ys)))
        out['step_'+name]=ok
    for name,b in (('walk',1),('run',17)):
        ok=[]
        for i,h in enumerate(S):
            best=0
            for d in range(60,520,40):
                go(X+i*stepw,ys-256-d,base); C('walk.step',yaw_radians=N,buttons=b|32,seconds=F); 
                for k in range(90):
                    r=C('walk.step',yaw_radians=N,buttons=b,seconds=F)
                    q=pos(r)
                    if r['pose']['grounded'] and abs(q[2]-base-h)<2 and ys-256<q[1]<ys+256: best=1; break
                if best: break
            ok.append((h,best))
        out['jump_'+name]=ok
    p0=go(X-200,ys-600,base); peak=0; n=0; C('walk.step',yaw_radians=N,buttons=32+1,seconds=F)
    for name,b in (('stand',0),('walk',1),('run',17)):
        p0=go(X-250,ys-900,base); r=C('walk.step',yaw_radians=N,buttons=b|32,seconds=F); peak=pos(r)[2]; n=1
        while not r['pose']['grounded'] and n<300: r=C('walk.step',yaw_radians=N,buttons=b,seconds=F); peak=max(peak,pos(r)[2]); n+=1
        out['hop_'+name]=dict(peak=round(peak-p0[2],1),dist=round(pos(r)[1]-p0[1],1),sec=round(n*F,3))
    for name,b in (('walk',1),('run',17)):
        p0=go(X-250,ys-900,base); C('walk.step',yaw_radians=N,buttons=b,seconds=F,frames=30); a=pos(C('walk.step',yaw_radians=N,buttons=b,seconds=F)); e=pos(C('walk.step',yaw_radians=N,buttons=b,seconds=F,frames=60)); out['speed_'+name]=round(e[1]-a[1],1)
    for name,b in (('walk',1),('run',17)):
        ok=[]
        for i,g in enumerate(G):
            best=0
            for off in range(-60,45,8):   # jump when the middle is this far past the edge
                go(X+i*stepw,yg-300,base+400); r=None
                for k in range(200):
                    r=C('walk.step',yaw_radians=N,buttons=b,seconds=F)
                    if pos(r)[1]>=yg+off: break
                r=C('walk.step',yaw_radians=N,buttons=b|32,seconds=F)
                for k in range(120):
                    r=C('walk.step',yaw_radians=N,buttons=b,seconds=F); q=pos(r)
                    if q[2]<base+300: break
                    if q[1]>yg+g+60 and r['pose']['grounded']: best=1; break
                if best: break
            ok.append((g,best))
        out['gap_'+name]=ok
    return out
