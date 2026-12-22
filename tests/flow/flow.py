import re,sys
out=[]
def raw(s): out.append('  - '+s)
def lua(s): raw('play_lua: {source: "%s"}'%s.replace('"','\\"'))
def adv(t=0.5): raw('advance_runtime: {seconds: %s, present_dialogs: true}'%t)
def talk(npc,label,sets=(),clear=()):
    lua('for i=1,6 do if not close() then break end end'); raw('speak_npc: {source_id: %d}'%npc); adv(0.2)
    raw('select_topic: {match_label: "%s"}'%label); adv(0.3)
    raw('state_dialog'); 
    if sets: raw('assert: {qbit_set: [%s]}'%', '.join(map(str,sets)))
    if clear: raw('assert: {qbit_clear: [%s]}'%', '.join(map(str,clear)))
def q(n): raw('console: {line: "qbit set %d"}'%n)
def click(e,t=0.6): lua('click(%d); wait(%s); log("%d> "..status()); close(); close()'%(e,t,e))
def isset(*a): raw('assert: {qbit_set: [%s]}'%', '.join(map(str,a)))
def door(n,st): lua('if door_state(%d) ~= "%s" then error("door %d is "..door_state(%d)) end'%(n,st,n,n))
def choice(ev,label):
    lua('for i=1,6 do if not close() then break end end'); raw('execute_event: {id: %d}'%ev); adv(0.2); raw('select_topic: {match_label: "%s"}'%label); adv(4); lua('for i=1,6 do if not close() then break end end')
def mp(m,pos=None):
    lua('for i=1,6 do if not close() then break end end'); raw('load_map: {map: %s}'%m); adv(0.3)
    lua('for i=1,6 do if not close() then break end end')
    if pos: raw('set_pose: {map: %s, x: %d, y: %d, z: %d, yaw_degrees: 0}'%((m,)+tuple(pos))); adv(0.5)
def exitto(ev,m,x,y,r=300,ask=True):
    lua('for i=1,6 do if not close() then break end end; wait(0.5); close()'); raw('execute_event: {id: %d}'%ev); raw('advance_runtime: {seconds: 0.3, present_dialogs: true}')
    out.append('  - MAYBE'); (ask or ev in (59, 292, 301, 371)) and raw('select_topic: {match_label: "Enter"}' if ev in (59, 292, 301, 371) else 'select_topic: {kind: map_transition_confirm, action_id: 0}'); raw('advance_runtime: {seconds: 2, follow_map_move: true}'); raw('assert: {map: %s, party_position: {x: %d, y: %d, radius: %d}}'%(m,x,y,r)); lua('for i=1,6 do if not close() then break end end')
exec(open(sys.argv[1]).read())
h='''id: flow
title: guild flow
world: mm6
mode: faithful
mods: {fixture: /home/claude/exiles_build/out/mods}
steps:
  - new_game_flow: {start_map: pillarpass.odm}
  - setup_shortcut: {kind: immortal, value: true}
  - advance_runtime: {seconds: 0.5, present_dialogs: true}
'''
open(sys.argv[2],'w').write(h+'\n'.join(l for l in out if 'state_dialog' not in l and 'MAYBE' not in l)+'\n')
