#!/usr/bin/env python3
"""Records build/jobs.json with edge-tts into web/audio. Only missing lines are recorded."""
import asyncio, json, os
from pathlib import Path
import edge_tts
R = Path(__file__).resolve().parent.parent
OUT = R / 'web/audio'; OUT.mkdir(exist_ok=True)
jobs = json.loads((R / 'build/jobs.json').read_text())
keep = {j['key'] for j in jobs}
for f in OUT.glob('*.mp3'):
    if f.stem not in keep: f.unlink()
todo = [j for j in jobs if not (OUT / f"{j['key']}.mp3").exists()]
sem = asyncio.Semaphore(4); bad = []
async def one(j):
    async with sem:
        for a in range(4):
            try:
                b = bytearray()
                async for c in edge_tts.Communicate(j['text'], j['v'], rate=j['rate'], pitch=j['pitch'], proxy=os.environ.get('HTTPS_PROXY')).stream():
                    if c['type'] == 'audio': b += c['data']
                if len(b) < 500: raise ValueError('empty')
                (OUT / f"{j['key']}.mp3").write_bytes(b); return
            except Exception as e:
                err = e; await asyncio.sleep(2 * (a + 1))
        bad.append((j['text'], repr(err)))
async def main(): await asyncio.gather(*(one(j) for j in todo))
asyncio.run(main())
print('recorded', len(todo) - len(bad), 'failed', len(bad), bad[:5])
