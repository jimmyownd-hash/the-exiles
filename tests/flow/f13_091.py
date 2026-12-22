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
P={88:(-9784,-6963,1575),96:(10747,-13107,1386),102:(11566,7066,2314),108:(17864,-15360,202),114:(-776,-20480,557)}
def near(i): raw('set_pose: {map: pillarpass.odm, x: %d, y: %d, z: %d, yaw_degrees: 270}'%P[i]); raw('advance_runtime: {seconds: 0.3}')
q(150063); q(150002)
near(88); hit(88,45,'beats his club'); hit(88,35,'lost his helmet'); hit(88,1000)
near(96); hit(96,55,'sheds his skin'); hit(96,90,'the grass hisses'); hit(96,1000)
near(108); hit(108,40,'He likes a long view'); hit(108,30,'spits three times'); hit(108,1000)
near(114); hit(114,20,'It is not a fireball'); hit(114,25,'since Tuesday'); hit(114,20,"wake up"); hit(114,1000)
near(102); raw('save_game: {name: w0}')
hit(102,40,'from somewhere else'); hit(102,40); isset(150156); 
raw('advance_runtime: {seconds: 0.3, present_dialogs: true}'); raw('select_topic: {match_label: "Who are you"}'); adv(0.2)
raw('select_topic: {match_label: "There is work"}'); adv(0.3); isset(150158); lua(CL+'; stow()'); tick(2)
raw('assert: {inventory_any_member: [{item_id: 14110, count: 1}]}'); raw('assert: {actor_count: {monster_id: 20521, hostile: true, max: 0}}')
raw('save_game: {name: w1}'); raw('load_game: {name: w1}'); adv(0.5)
talk(7142,'A roof'); talk(7142,'The others'); talk(7142,'Come with us'); talk(7142,'What do you think'); talk(7142,'Go back to the camp')
# let go: venison after a while
raw('load_game: {name: w0}'); adv(0.5); hit(102,40); hit(102,40); raw('advance_runtime: {seconds: 0.3, present_dialogs: true}')
raw('select_topic: {match_label: "Go, and rob nobody"}'); adv(0.3); isset(150157); lua(CL+'; stow()'); tick(2)
le("evt.SetGlobalVar('mod_x',1)")
raw('set_pose: {map: pillarpass.odm, x: 800, y: 4800, z: 1540, yaw_degrees: 0}'); tick(1)
raw('console: {line: "time advance 5"}'); look('A deer lies')
# refused: she fights and falls
raw('load_game: {name: w0}'); adv(0.5); hit(102,40); hit(102,40); raw('advance_runtime: {seconds: 0.3, present_dialogs: true}')
raw('select_topic: {match_label: "Pick up your knife"}'); adv(0.3); lua(CL); isset(150159); tick(2); raw('assert: {actor_count: {monster_id: 20521, hostile: true, min: 1}}')
hit(102,1000); raw('assert: {actor_count: {monster_id: 20521, max: 0}}')
# the winter grain, the spoon, Kilburn a year later
for n in (150004,150006,150008,150010,150065,150067,150101,150111,150103,150113,150069,150127,150128,150081,150083,150023,150131,150137): q(n)
talk(7135,'Ride with'); talk(7137,'Join the Fold'); talk(7134,'Join the Guild',[150160]); lua(CL+'; stow()'); talk(7134,'Join the Guild'); talk(7139,'The winter grain',[150161]); talk(7102,'Guthbert')
lua(CL)
for t in ('Ask me again, and I will read','lived to be seventy','Ask me about Guthbert','a cairn with a knife','chapel tower','the last day of the last month','only spiders','Ask me again, and I will read'): page(t)
mp('outd3.odm')
for x,y,z,t in ((-4740,19300,2000,'Your boundary pillar'),(16400,14800,2200,'Somebody must have managed'),(17900,14800,2200,'has one ear'),(16080,-14700,300,'washed and folded'),(4560,-8200,300,'forty flowers' if 0 else 'taller than a shepherd')):
    raw('set_pose: {map: outd3.odm, x: %d, y: %d, z: %d, yaw_degrees: 0}'%(x,y,z)); lua(CL); look(t)
