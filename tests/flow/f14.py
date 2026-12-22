CL='for i=1,6 do if not close() then break end end'
def st(t): lua("assert(string.find(status(), '%s', 1, true), 'status: ' .. status())" % t)
def le(s): raw("lua_event: {source: \"%s\"}" % s.replace('"','\\"'))
CL_='for i=1,6 do if not close() then break end end'
def look(t,n=9):
    lua("remember('s','')")
    for _ in range(n): raw('advance_runtime: {seconds: 0.3}'); lua(CL+"; remember('s', recall('s')..' '..status())")
    lua("assert(string.find(recall('s'), '%s', 1, true), 'status: '..recall('s'))" % t)
def hit(i, hp, text=None):
    raw('damage_actor: {actor_index: %d, amount: %d}'%(i,hp))
    if text: look(text)
    else: raw('advance_runtime: {seconds: 0.9}')
def tick(n=1):
    for _ in range(n): raw('advance_runtime: {seconds: 2.2}'); lua(CL)
def page(text): raw('speak_npc: {source_id: 7109}'); adv(0.2); raw('select_topic: {match_label: "The vanguard"}'); adv(0.2); raw('assert: {dialog: {text_contains: "%s"}}'%text); lua(CL)

mp('dragoon_stable.blv')
raw('execute_event: {id: 39}'); raw('advance_runtime: {seconds: 0.3}'); raw('assert: {chest_view: {open: true, chest_id: 0}}'); lua('take_chest(); wait(0.3); '+CL)
raw('execute_event: {id: 40}'); raw('advance_runtime: {seconds: 0.3}'); raw('assert: {chest_view: {open: true, chest_id: 1}}'); lua('take_chest(); wait(0.3); '+CL)
raw('execute_event: {id: 41}'); raw('advance_runtime: {seconds: 0.3}'); raw('assert: {chest_view: {open: true, chest_id: 2}}'); lua('take_chest(); wait(0.3); '+CL)
raw('assert: {inventory_any_member: [{item_id: 14142, count: 1}]}')
mp('unsworn_hideout.blv')
raw('execute_event: {id: 51}'); raw('advance_runtime: {seconds: 0.3}'); raw('assert: {chest_view: {open: true, chest_id: 3}}'); lua('take_chest(); wait(0.3); '+CL)
raw('execute_event: {id: 52}'); raw('advance_runtime: {seconds: 0.3}'); raw('assert: {chest_view: {open: true, chest_id: 1}}'); lua('take_chest(); wait(0.3); '+CL)
raw('execute_event: {id: 53}'); raw('advance_runtime: {seconds: 0.3}'); raw('assert: {chest_view: {open: true, chest_id: 4}}'); lua('take_chest(); wait(0.3); '+CL)
raw('execute_event: {id: 54}'); raw('advance_runtime: {seconds: 0.3}'); raw('assert: {chest_view: {open: true, chest_id: 5}}'); lua('take_chest(); wait(0.3); '+CL)
raw('assert: {inventory_any_member: [{item_id: 14140, count: 1}]}')
mp('shepherds_fold.blv')
raw('execute_event: {id: 31}'); raw('advance_runtime: {seconds: 0.3}'); raw('assert: {chest_view: {open: true, chest_id: 0}}'); lua('take_chest(); wait(0.3); '+CL)
raw('execute_event: {id: 32}'); raw('advance_runtime: {seconds: 0.3}'); raw('assert: {chest_view: {open: true, chest_id: 1}}'); lua('take_chest(); wait(0.3); '+CL)
raw('execute_event: {id: 33}'); raw('advance_runtime: {seconds: 0.3}'); raw('assert: {chest_view: {open: true, chest_id: 2}}'); lua('take_chest(); wait(0.3); '+CL)
raw('assert: {inventory_any_member: [{item_id: 14141, count: 1}]}')
mp('pillarpass.odm'); talk(7143,'A story',[150136]); talk(7143,'A story')