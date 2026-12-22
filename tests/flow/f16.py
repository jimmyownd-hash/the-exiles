CL='for i=1,6 do if not close() then break end end'
mp('dragoon_stable.blv'); raw('set_pose: {map: dragoon_stable.blv, x: -900, y: 0, z: -64, yaw_degrees: 180}')
lua('log("NEAR0 "..hostiles(700).." of "..hostiles(9000))')
import re
s=open('/home/claude/exiles_build/out/mods/the_exiles/maps/dragoon_stable.scene.yml').read(); b=s[s.index('actors:'):]
A=[m for m in re.findall(r'- actor_index: (\d+)[\s\S]*?x: (-?\d+)\n\s+y: (-?\d+)',b)]
w=[a for a in A if a[1:]==('-2720','96')][:1]; print(w, len(A))
raw('damage_actor: {actor_index: %s, amount: 3}'%w[0][0])
for k in range(5): raw('advance_runtime: {seconds: 3}'); lua(CL+'; log("NEAR%d "..hostiles(700))'%(k+1))
