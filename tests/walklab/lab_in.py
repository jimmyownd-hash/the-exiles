import sys; sys.path.insert(0,'/tmp'); from walklab import *
C=Core(); r=C('walk.load',map='/tmp/labb/lab.blv',state='/tmp/labb/lab.walk.yml',decorations=D); print(r['party'])
S=[46,47,48,49,50,132,134,136,137,138,139,140,141,142,144]
G=[320,328,336,344,352,360,368,640,648,656,664,672,680,688,696]
for k,v in tests(C,160,S,G,400,1000,2856,0,512).items(): print(k,v)
W=[(73,208),(74,208),(75,208),(76,208),(96,208),(128,158),(128,159),(128,160),(128,164),(128,168),(128,176),(128,192)]
for i,(w,h) in enumerate(W):
    C('walk.place',eye=[456+i*600,6200,160]); print((w,h), pos(C('walk.step',yaw_radians=N,buttons=1,seconds=F,frames=90))[1]>6500)
