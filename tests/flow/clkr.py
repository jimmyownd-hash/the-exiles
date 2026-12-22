import re,json
T=json.load(open('/tmp/clk.json'));P=json.load(open('/tmp/clkp.json'));ok={};s=open('/tmp/sc.log',errors='replace').read()
for a,b in re.findall(r'HV (\d+)\|([^\n]*)',s): ok.setdefault(int(a),[]).append(b.strip())
for e in P:
    t=T.get(str(e)); want=[x for x in (t[1],t[2]) if x] if t else []
    if not any(w.replace('\\"','"') in h for h in ok.get(e,[]) for w in want): print('MISS',e,t,sorted(set(ok.get(e,[])))[:4])
print(len(ok),'seen of',len(P)); print(s[-200:] if 'passed' not in s else 'passed')
