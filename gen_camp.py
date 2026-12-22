# Adds the camp-as-town rows to the generated mod (run after gen.py). Rule from the user (2026-12-20): hirelings are
# low-rank only and teachers are as New Sorpigal's: Expert rank only, no Master, no rare professions (Wind Master ...).
# House types other than House, and an NPC's profession, follow house_data.txt / npc.txt columns: the mod format's
# keys for them are NOT yet confirmed by the author's release (marked DRAFT).
T='out/mods/the_exiles/tables/'
tent='"1596"'
houses=[(2104,'Temple',"Healer's Tent",'val: 10\n  a: 2   # DRAFT: New Sorpigal Temple (325) prices'),
        (2105,'Training','Drill Ground','val: 10\n  a: 1   # DRAFT: New Sorpigal Training Grounds (1583) prices'),
        (2106,'Weapon Shop',"The Smith's Forge",'val: 1.5\n  a: 1   # DRAFT: The Knife Shoppe (22), New Sorpigal: treasure level 1 stock')]
houses+=[(2110+i,'House','Retainer\'s Tent','') for i in range(1,7)]
s='# Camp-as-town houses. Prices and stock copy New Sorpigal\'s own rows.\n'
for n,t,name,extra in houses:
    s+=f"- number: {n}\n  type_index: {n}\n  type: {t}\n  map: 9682\n  video: {tent}\n  name: {name}\n"+(f"  {extra}\n" if extra else '')
open(T+'houses.yml','a').write(s)
# Hirelings: professions of rarity 10 only (npc_professions.txt), the cheap working trades. No Expert/Master Healer,
# Wind/Water/Gate Master, Squire, Chef, Psychic (rarity 30-50), and nothing above 300 gold a week.
hire=[(7111,2111,'Porter',29,100),(7112,2112,'Cook',33,300),(7113,2113,'Guide',5,100),
      (7114,2114,'Horseman',35,100),(7115,2115,'Tinker',25,200),(7116,2116,'Carpenter',63,5)]
names=['Osgar','Hilda','Wat','Edric','Bram','Alden']
s='# Six retainers who can be hired, one in each tent. DRAFT keys: profession, joins.\n'
for (n,h,p,pid,c),nm in zip(hire,names):
    s+=f"- number: {n}\n  name: {nm}\n  house: {h}\n  profession: {pid}   # {p}, {c} gold a week, rarity 10\n  joins: true\n"
open(T+'npcs.yml','a').write(s)
# Teachers: the game's own Expert topics (npc_topic.txt), as New Sorpigal's house teachers have them. No Master topics.
teach=[(7102,1515,'Kilburn: Expert Sword'),(7102,1529,'Kilburn: Expert Shield'),(7105,1533,'Wounded Knight: Expert Chain'),
       (7105,1521,'Wounded Knight: Expert Spear'),(7107,1523,'Huntsman: Expert Bow'),(7107,1565,'Huntsman: Expert Perception'),
       (7103,1557,'Quartermaster: Expert Merchant'),(7115,1559,'Tinker: Expert Repair')]
s='# Teachers: Expert rank only, with the game\'s own teacher topics. Weapons and camp crafts; no magic in this camp.\n'
for n,t,c in teach: s+=f"- {{target: engine:npc/{n}, topics: {t}}}   # {c}\n"
open(T+'npc_topic_slots.yml','a').write(s)
