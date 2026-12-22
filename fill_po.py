# Fills the mod's zh-cn catalogue from the pot that `oymap mod pot` wrote, with the translations port327.py kept.
# Usage: python3 fill_po.py <pot> <mod folder>
import sys, json, re
pot, mod = sys.argv[1], sys.argv[2]
ZH = json.load(open('/tmp/exiles_zh.json', encoding='utf-8'))
# The game draws only the characters of its Chinese font's list (languages/zh-cn/engine/fonts/truetype/*.charset.txt,
# kept as art/zh_charset.txt); any other becomes a question mark. So these words are said another way.
SUB = [('羊倌兄弟会', '牧羊人兄弟会'), ('兄弟会的牧羊人', '兄弟会的牧者'), ('羊倌圈', '牧羊圈'), ('羊倌', '牧羊人'), ('老饕', '老馋鬼'), ('没有眼睑', '没有眼皮'), ('瘪了几处', '凹了几处'), ('一穗燕麦', '一束燕麦'), ('一瘸一拐', '一步一拐'),
       ('白色的茧', '白色丝包'), ('茧', '丝包'), ('手里还攥着', '手里还紧握着'), ('攥着', '握着'), ('胯下', '身下'), ('蹬稳', '踩稳'), ('蹬住', '踩住'), ('对峙', '相对而立'), ('辎重车', '行李车'), ('窟窿', '洞眼'),
       ('灌了铅的骰子', '做过手脚的骰子'), ('灌铅骰子', '作弊骰子'), ('树杈里', '树枝中间'), ('跺上去', '踩上去'), ('一点点惭愧', '一点点不好意思'), ('使劲一拽', '使劲一拉'), ('停下了咀嚼', '停下了嘴')]
def sayable(t):
    for a, b in SUB: t = t.replace(a, b)
    return t
CHARSET = set(open('art/zh_charset.txt', encoding='utf-8').read()) | set('\n')
from zh_polish import polish
ZH = {k: polish(sayable(v)) for k, v in ZH.items()}
unq = lambda s: s.replace('\\"', '"').replace('\\n', '\n').replace('\\t', '\t').replace('\\\\', '\\')
esc = lambda s: s.replace('\\', '\\\\').replace('"', '\\"').replace('\n', '\\n')
entries, cur, key = [], None, None
for line in open(pot, encoding='utf-8'):
    line = line.rstrip('\n')
    m = re.match(r'^(msgctxt|msgid|msgstr) "(.*)"$', line)
    if m:
        if m.group(1) == 'msgctxt' or (m.group(1) == 'msgid' and (cur is None or 'msgid' in cur)):
            cur = {}; entries.append(cur)
        key = m.group(1); cur[key] = unq(m.group(2)); continue
    m = re.match(r'^"(.*)"$', line)
    if m and cur is not None: cur[key] += unq(m.group(1))
out = ['msgid ""\nmsgstr ""\n"Project-Id-Version: the_exiles\\n"\n"MIME-Version: 1.0\\n"\n'
       '"Content-Type: text/plain; charset=UTF-8\\n"\n"Content-Transfer-Encoding: 8bit\\n"\n"Language: zh-cn\\n"\n']
missing = []
for e in entries:
    en = e.get('msgid', '')
    if not en: continue
    cn = ZH.get(en)
    if cn is None: missing.append(en); continue
    ctx = f'msgctxt "{esc(e["msgctxt"])}"\n' if 'msgctxt' in e else ''
    out.append(f'\n{ctx}msgid "{esc(en)}"\nmsgstr "{esc(cn)}"\n')
import glob
seen = {e.get('msgid') for e in entries}
for f in sorted(glob.glob(mod + '/maps/*.lua')):   # the buttons of a choice box: the pot does not collect them
    for a in re.findall(r'Answer = (?:tr\()?"((?:[^"\\]|\\.)*)"', open(f, encoding='utf-8').read()):
        if a in seen: continue
        seen.add(a)
        if a in ZH: out.append(f'\nmsgid "{esc(a)}"\nmsgstr "{esc(ZH[a])}"\n')
        else: missing.append('choice: ' + a)
open(mod + '/languages/zh-cn/text/mod.po', 'w', encoding='utf-8').write(''.join(out))
_odd = sorted({c for l in out for m in re.findall(r'^msgstr "(.*)"$', l, re.M) for c in m if c not in CHARSET and c != '\\'})
if _odd: print('!!! not in the game\'s Chinese font:', ''.join(_odd))
print('po: %d translated, %d missing' % (len(out) - 1, len(missing)))
for en in missing: print('  missing:', en[:110])
