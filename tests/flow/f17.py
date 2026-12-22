CL='for i=1,6 do if not close() then break end end'
def T(txt): lua(CL); raw('speak_npc: {source_id: 7106}'); adv(0.2); raw('select_topic: {match_label: "Shells"}'); adv(0.3); raw('assert: {dialog: {text_contains: "%s"}}'%txt)
import yaml,math
SO=yaml.safe_load(open('/home/claude/exiles_build/out/mods/the_exiles/maps/pillarpass.scene.yml'))['initial_state']['sprite_objects']
def pick(i):
    p=SO[i]['position']; x,y,z=p['x']-90,p['y'],p['z']+4
    raw(('interact_target: {kind: world_item, world_item_index: %d, pose: {map: pillarpass.odm, x: %d, y: %d, z: %d, yaw_degrees: 0, pitch_degrees: -50}}')%(i,x,y,z)); adv(.2)
for i in (14143,14144,14145,14146,14147,14148,14149,14150,14151): raw('assert: {world_item_state: {item_id: %d, present: true}}'%i)
pick(64); raw('assert: {inventory_any_member: [{item_id: 14148, count: 1}]}')
pick(53); raw('assert: {inventory_any_member: [{item_id: 14143, count: 1}]}')
T('not five yet'); T('Not five yet. She asks')
for i in (52,51,50): pick(i)
T('by size')
pick(49); pick(48); T('Five!'); isset(150162); raw('assert: {inventory_any_member: [{item_id: 14143, count: 1}], held_item: {active: true, item_id: 14152}}'); T('two kings')
