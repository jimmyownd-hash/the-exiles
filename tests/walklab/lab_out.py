import sys; sys.path.insert(0,'/tmp'); from walklab import *
C=Core(); r=C('walk.load',map='/tmp/olabb/olab.odm',state='/tmp/olabb/olab.walk.yml',terrain='/tmp/olabb/olab.walk.terrain',decorations=D); print(r['party'],r['pose'])
S=[24,25,26,27,28,29,30,31,32,112,114,116,118,119,120,121,122,123,124]
G=[352,360,368,376,640,656,664,672,680,688,696]
E=r['party']['eye_height']
C('walk.place',eye=[-9728,200,640+E]); print(pos(C('walk.step',yaw_radians=N,buttons=0,seconds=F,frames=60)))
for k,v in tests(C,E,S,G,-9728,1024,4352,640,1024).items(): print(k,v)
