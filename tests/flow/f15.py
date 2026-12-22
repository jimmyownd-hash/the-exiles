import re,math
M='/home/claude/exiles_build/out/mods/the_exiles/maps/'
def press(m,x,y,z,tx,ty,tz,name):
    yaw=math.degrees(math.atan2(ty-y,tx-x))%360; pit=math.degrees(math.atan2(tz-(z+160),math.hypot(tx-x,ty-y)))
    lua(CL); raw('press_interact: {pose: {map: %s.blv, x: %d, y: %d, z: %d, yaw_degrees: %.1f, pitch_degrees: %.1f}, expect: {kind: event_target, name: "%s"}}'%(m,x,y,z,yaw,pit,name)); adv(0.3)
CL='for i=1,6 do if not close() then break end end'
for m,pts in (('dragoon_stable',{'tack':(-1380,900),'armory':(-3632,1530),'hoard':(-6870,1088)}),('unsworn_hideout',{'dice':(-704,1540),'fence':(1000,1456),'strong_a':(-1360,3472),'strong_b':(-1360,3648)}),('shepherds_fold',{'coffer':(1184,1520),'alms':(1184,1520),'cot':(-660,-1700)})):
    mp(m+'.blv'); s=open(M+m+'.scene.yml').read()
    for n,(px,py) in pts.items():
        x,y,z=map(int,re.search(r'source_name: %s\n    position:\n      x: (-?\d+)\n      y: (-?\d+)\n      z: (-?\d+)'%n,s).groups())
        press(m,px,py,z,x,y,z+45,'Chest'); raw('assert: {chest_view: {open: true}}'); lua(CL)
q(150105); q(150110); q(150106); mp('dragoon_stable.blv'); press('dragoon_stable',-6900,1376,-320,-7024,1376,-300,'A heap of bridles'); adv(0.5); lua(CL+'; stow()'); raw('assert: {inventory_any_member: [{item_id: 14119, count: 1}]}')
