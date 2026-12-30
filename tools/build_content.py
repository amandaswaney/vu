#!/usr/bin/env python3
"""Turns content/*.txt into web/data.json and lists every spoken line in build/jobs.json.
Optional: --bank path/to/listening-bank.json rebuilds content/listen.json."""
import hashlib, json, re, sys
from pathlib import Path
R = Path(__file__).resolve().parent.parent
C = R / 'content'
# voice, rate, pitch
V = {
 'L': ('fr-CA-SylvieNeural', '+4%', '+12Hz'), 'B': ('fr-CA-SylvieNeural', '-14%', '-14Hz'), 'I': ('fr-FR-YvetteNeural', '+0%', '+0Hz'),
 'T': ('fr-CA-AntoineNeural', '+0%', '-4Hz'), 'S': ('fr-CA-ThierryNeural', '+4%', '+6Hz'), 'P': ('fr-CA-JeanNeural', '-2%', '-4Hz'),
 'G': ('fr-FR-YvesNeural', '-8%', '-8Hz'), 'D': ('fr-BE-CharlineNeural', '+0%', '-6Hz'), 'R': ('fr-CA-JeanNeural', '-10%', '-14Hz'),
 'N': ('fr-CH-ArianeNeural', '+0%', '+0Hz'), 'J': ('fr-BE-CharlineNeural', '+2%', '+6Hz'), 'C': ('fr-CH-FabriceNeural', '-8%', '+4Hz'),
 'X': ('fr-FR-YvetteNeural', '-6%', '-6Hz'), 'E': ('fr-CH-ArianeNeural', '+0%', '+4Hz'), 'M': ('fr-CH-ArianeNeural', '-4%', '-4Hz'),
 'H': ('fr-CA-JeanNeural', '+0%', '+0Hz'), 'K': ('fr-CA-JeanNeural', '-2%', '-4Hz'), 'W': ('fr-BE-GerardNeural', '+0%', '+0Hz'),
 'F2': ('fr-FR-YvetteNeural', '-4%', '-10Hz'), 'F3': ('fr-CA-SylvieNeural', '-6%', '-4Hz'), 'F4': ('fr-CA-SylvieNeural', '+2%', '+38Hz'),
 'M2': ('fr-CA-ThierryNeural', '+6%', '+4Hz'), 'M3': ('fr-CA-AntoineNeural', '-4%', '-12Hz'), 'M4': ('fr-FR-YvesNeural', '+0%', '+4Hz'),
 'M5': ('fr-BE-GerardNeural', '+0%', '+2Hz'),
}
jobs, gloss, errors = {}, {}, []

def typo(s):
    s = s.replace("'", '\u2019')
    s = re.sub(r' ([?!;])', '\u00a0\\1', s)
    s = re.sub(r' ([:»%$])', '\u00a0\\1', s)
    return s.replace('« ', '«\u00a0')

def say(who, plain):
    plain = re.sub(r'[«»]', '', plain).replace('…', '...').replace('???', ' ?').replace('??', ' ?').strip()
    v = V.get(who) or V['X']
    k = hashlib.sha1('|'.join(v + (plain,)).encode()).hexdigest()[:12]
    jobs[k] = {'key': k, 'v': v[0], 'rate': v[1], 'pitch': v[2], 'text': plain}
    return k

def line(raw, who=None, voice=True):
    if ' // ' not in raw: errors.append(raw); raw += ' // ?'
    fr, en = raw.split(' // ', 1)
    for w, g in re.findall(r'\{([^|}]+)\|([^}]+)\}', fr): gloss.setdefault(w.lower(), [g, topic[0]])
    plain = re.sub(r'\{([^|}]+)\|[^}]+\}', r'\1', fr)
    o = {'fr': typo(fr), 'en': en.strip().replace("'", '\u2019')}
    if voice and who: o['a'] = say(who, plain)
    return o

topic = ['']
def rows(f): return [l.rstrip('\n') for l in (C / f).read_text().splitlines() if l.strip()]

def story():
    eps, ep, cur, opt = [], None, None, None
    n = 0
    for l in rows('story.txt'):
        ind = l.startswith('  '); t = l.strip(); clue = None
        m = re.match(r'\*([AB]) ', t)
        if m: clue, t = m[1], t[3:]
        if t.startswith('@ep '):
            _, title, top = t[4:].split('|'); topic[0] = top
            ep = {'id': len(eps) + 1, 'title': typo(title), 'topic': top, 'posts': [], 'chats': [], 'concl': []}; eps.append(ep)
        elif t.startswith('@intro '): ep['intro'] = line(t[7:], 'X')
        elif t.startswith('@post '):
            w, when, scene, likes = t[6:].split('|'); cur = {'who': w, 'when': typo(when), 'scene': scene, 'likes': likes, 'lines': [], 'com': []}; ep['posts'].append(cur)
        elif t.startswith('@c '):
            w, r = t[3:].split(': ', 1); o = line(r, w); o['who'] = w
            n += 1; o['id'] = f"{ep['id']}-{n}"
            if clue: o['clue'] = clue
            cur['com'].append(o)
        elif t.startswith('@chat '):
            i, name, w = t[6:].split('|'); cur = {'id': i, 'name': typo(name), 'who': w, 's': []}; ep['chats'].append(cur); opt = None
        elif t.startswith('@ask '): ep['ask'] = line(t[5:], 'X')
        elif t.startswith('@hint '): ep['hint'] = line(t[6:], 'X')
        elif t.startswith('@solve '): ep['solve'] = line(t[7:], 'X')
        elif t.startswith('@end '): ep['end'] = line(t[5:], 'X')
        elif t[:2] in ('+ ', '- '): o = line(t[2:], 'X'); o['ok'] = t[0] == '+'; ep['concl'].append(o)
        elif 's' in cur:
            if t.startswith('> '):
                o = line(t[2:], None); o['r'] = []
                if cur['s'] and 'opt' in cur['s'][-1]: cur['s'][-1]['opt'].append(o)
                else: cur['s'].append({'opt': [o]})
                opt = o
            else:
                w, r = t.split(': ', 1); vn = r.startswith('~ ')
                if vn: r = r[2:]
                o = line(r, w); o['who'] = w; n += 1; o['id'] = f"{ep['id']}-{n}"
                if vn: o['vn'] = 1
                if clue: o['clue'] = clue
                (opt['r'] if ind else cur['s']).append(o)
        else:
            o = line(t, cur['who']); n += 1; o['id'] = f"{ep['id']}-{n}"
            if clue: o['clue'] = clue
            cur['lines'].append(o)
    for e in eps:
        got = set()
        for p in e['posts']: got |= {x.get('clue') for x in p['lines'] + p['com']}
        for c in e['chats']:
            for s in c['s']:
                if 'opt' in s:
                    k = [{x.get('clue') for x in o['r']} - {None} for o in s['opt']]
                    if any(k) and any(x != k[0] for x in k): errors.append(f"ep {e['id']}: a clue is only on some answers")
                    got |= k[0]
                else: got.add(s.get('clue'))
        if not {'A', 'B'} <= got: errors.append(f"ep {e['id']} misses a clue")
        if sum(c['ok'] for c in e['concl']) != 1: errors.append(f"ep {e['id']} conclusions")
    return eps

def cases():
    out, c = [], None
    for l in rows('cases.txt'):
        if l.startswith('@case '):
            i, w, title, top, lv = l[6:].split('|'); topic[0] = top
            c = {'id': i, 'who': w, 'title': typo(title), 'topic': top, 'n': int(lv), 'ev': [], 'say': [], 'after': []}; out.append(c); mode = ''
        elif l.startswith('@intro '): c['intro'] = line(l[7:], 'X')
        elif l.startswith('@ev '):
            i, title, r = l[4:].split('|', 2); w = None
            m = re.match(r'([A-Z]): ', r)
            if i == 'audio': w = m[1]; r = r[3:]; w = 'W' if c['id'] == 'reunion' else w
            o = line(r, w or 'X'); o.update(id=i, title=typo(title)); 
            if w: o['who'] = w
            c['ev'].append(o)
        elif l.startswith('@witness '): c['wit'] = l[9:].strip(); mode = 'say'
        elif l.startswith('@win '): c['win'] = line(l[5:], 'X'); mode = 'after'
        elif mode == 'say':
            m = re.match(r'\*(\w+) ', l); o = line(l[m.end():] if m else l, c['wit'])
            if m: o['lie'] = m[1]
            c['say'].append(o)
        else:
            w, r = l.split(': ', 1); o = line(r, w); o['who'] = w; c['after'].append(o)
    for c in out:
        if [s['lie'] for s in c['say'] if 'lie' in s][0] not in [e['id'] for e in c['ev']]: errors.append(c['id'])
    return out

def shop():
    out, c = [], None
    topic[0] = 'Shopping'
    for l in rows('shop.txt'):
        if l.startswith('@seller '):
            n, v, obj, label, ask = l[8:].split('|'); c = {'who': typo(n), 'v': v, 'obj': obj, 'label': typo(label), 'ask': int(ask), 'tags': [], 'say': [], 'deal': []}; out.append(c)
        elif l.startswith('@tag '): c['tags'].append(line(l[5:]))
        elif l.startswith('@deal '): c['q'] = line(l[6:], c['v'])
        elif l.startswith('@out '): c['out'] = line(l[5:], c['v'])
        elif l[:2] in ('+ ', '- '): o = line(l[2:]); o['ok'] = l[0] == '+'; c['deal'].append(o)
        else:
            m = re.match(r'\*(\d) ', l); o = line(l[3:] if m else l, c['v'])
            if m: o['lie'] = int(m[1]) - 1
            c['say'].append(o)
    return out

def vocab():
    out, t = [], None
    vs = ['F2', 'M2', 'F3', 'M3', 'J', 'M5', 'I', 'S', 'N', 'C']
    for l in rows('vocab.txt'):
        if l.startswith('# '): fr, en = l[2:].split('|'); t = {'fr': fr, 'en': en, 'w': []}; out.append(t); continue
        w, g, s, e = l.split('|')
        if not re.search(r'\[[^\]]+\]', s): errors.append(l)
        v = vs[(len(t['w']) + len(out)) % len(vs)]
        t['w'].append({'w': typo(w), 'g': g, 's': typo(s), 'e': e.replace("'", '\u2019'), 'v': v, 'a': say(v, re.sub(r'[\[\]]', '', s)), 'aw': say(v, w)})
    return out

def listen():
    f = C / 'listen.json'
    if '--bank' in sys.argv:
        b = json.load(open(sys.argv[sys.argv.index('--bank') + 1]))['bank']; out = []
        for d in b:
            if not d.get('q'): continue
            q = d['q'][0]
            if not all(re.search('[a-zà-ÿ]{2}', o) for o in q['o']): continue
            out.append({'id': d['id'], 'type': d['type'], 'lv': d['lv'], 'lines': d['lines'], 'q': q['q'], 'o': q['o'], 'a': q['a'], 'e': q['e']})
        f.write_text(json.dumps(out, ensure_ascii=False, indent=0))
    out = json.loads(f.read_text())
    for k, d in enumerate(out):
        cast, pool = {}, ['F3', 'M3', 'I', 'M5', 'N', 'S']
        pool = pool[k % 6:] + pool[:k % 6]
        ls = []
        for r, t in d['lines']:
            cast.setdefault(r, pool[len(cast) % 6]); ls.append({'who': r, 'fr': typo(t), 'a': say(cast[r], t)})
        d['lines'] = ls; d['q'] = typo(d['q']); d['o'] = [typo(x) for x in d['o']]
    return out

data = {'eps': story(), 'cases': cases(), 'shop': shop(), 'vocab': vocab(), 'listen': listen(), **json.loads((C / 'live.json').read_text())}
for c in data['calls'] + data['writes']:
    for k in ('title', 'who', 'ad', 'prompt', 'goal'):
        if k in c: c[k] = typo(c[k]) if k != 'goal' else c[k].replace("'", '\u2019')
    if 'want' in c: c['want'] = [typo(w) for w in c['want']]
for c in data['calls']: c['a'] = say(c['voice'], c['open']); c['open'] = typo(c['open'])
data['cards'] = [dict(scene=l.split('|', 1)[0], **line(l.split('|', 1)[1], 'B')) for l in rows('cards.txt')]
data['gloss'] = gloss
(R / 'build').mkdir(exist_ok=True)
(R / 'build/jobs.json').write_text(json.dumps(list(jobs.values()), ensure_ascii=False))
(R / 'web/data.json').write_text(json.dumps(data, ensure_ascii=False, separators=(',', ':')))
print(len(jobs), 'spoken lines;', sum(len(t['w']) for t in data['vocab']), 'topic words;', len(gloss), 'story words;', len(data['listen']), 'overheard scenes')
if errors: print('PROBLEMS', *errors, sep='\n  '); sys.exit(1)
