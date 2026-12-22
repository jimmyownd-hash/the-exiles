import yaml, subprocess, sys, shutil, os
W='/tmp/upg'; shutil.rmtree(W, ignore_errors=True); os.makedirs(W+'/user/saves')
def run(label, mods, steps, binary):
    p=f'{W}/{label}.yml'; yaml.safe_dump({'id':label,'title':label,'world':'mm6','mode':'faithful','mods':{'fixture':mods},'steps':steps}, open(p,'w'), sort_keys=False, allow_unicode=True)
    r=subprocess.run([binary,'--asset-root','/home/claude/oy327/assets_dev','--user-data',W+'/user','--headless-run-scenario',p,'--scenario-no-color'],cwd='/home/claude/oy327',capture_output=True,text=True,env={**os.environ,'SDL_AUDIODRIVER':'dummy'})
    o=r.stdout+r.stderr; open(f'{W}/{label}.log','w').write(o); print(label, r.returncode, [l[:260] for l in o.split('\n') if 'FAIL' in l or 'Scenario failure' in l or 'Scenario passed' in l or l.startswith('PLAY ') and '> ' in l][:12])
sv=lambda n:{'save_game':{'name':n,'path':f'{W}/user/saves/{n}.oysav'}}
ld=lambda n,**k:{'load_game':{'path':f'{W}/user/saves/{n}.oysav',**k}}
adv=lambda t:{'advance_runtime':{'seconds':t,'present_dialogs':True}}
close={'play_lua':{'source':'for i=1,6 do if not close() then break end end'}}
new=[{'new_game_flow':{'start_map':'pillarpass.odm'}},{'setup_shortcut':{'kind':'immortal','value':True}},adv(.5)]
q=[{'console':{'line':f'qbit set {n}'}} for n in (150063,150002,150004,150006,150008,150010,150065,150067,150101,150105)]
OLD,NEW=sys.argv[1],sys.argv[2]
run('old',OLD,new+q+[{'grant_item':{'item_id':14118}},{'grant_item':{'item_id':14126}},adv(1),close,sv('camp'),{'load_map':{'map':'unsworn_hideout.blv'}},adv(1),close,sv('hide'),{'load_map':{'map':'dragoon_stable.blv'}},adv(1),close,sv('stab')],sys.argv[3])
new2=[{'new_game_flow':{'start_map':'pillarpass.odm'}},adv(.5),close]
chk=[adv(1),close,{'assert':{'qbit_set':[150063,150010,150065,150101]}},{'assert':{'inventory_any_member':[{'item_id':14118,'count':1},{'item_id':14126,'count':1}]}}]
run('camp',NEW,new2+[ld('camp',approve_mod_upgrade=True)]+chk+[{'assert':{'map':'pillarpass.odm'}},{'speak_npc':{'source_id':7101}},adv(.2),{'select_topic':{'match_label':'Your orders'}},adv(.5),{'assert':{'state_dump_named_global_var':{'name':'mod_ending:the_exiles:first_year','value':1}}},close,sv('camp2'),ld('camp2'),adv(1)],sys.argv[4])
run('hide',NEW,new2+[ld('hide',approve_mod_upgrade=True)]+chk+[{'console':{'line':'actor behavior','expect_contains':'the_exiles/guildmaster hp=300/300'}},{'load_map':{'map':'pillarpass.odm'}},adv(1)],sys.argv[4])
run('stab',NEW,new2+[ld('stab',approve_mod_upgrade=True)]+chk+[{'console':{'line':'actor behavior','expect_contains':'the_exiles/old_glutton'}},{'load_map':{'map':'shepherds_fold.blv'}},adv(1),{'load_map':{'map':'foothillcave.blv'}},adv(1)],sys.argv[4])
