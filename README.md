# Disparue

An Android game in French. A woman named Léa vanishes from a small building in Montréal, and you have her phone.

Three places share one story, one wallet and one evidence wall:

- **The phone**: posts, chats and voice notes over eight nights. Pin what sounds wrong, then connect two lines that can't both be true.
- **The building**: six tenants, six small mysteries, and a facade you restore floor by floor.
- **The antique shop**: customers with doubtful stories, orders to fill, and postcards to collect.

Everyday Canadian French, spoken by recorded voices, across 14 topics. Tap any line for its meaning and sound. Live phone calls and writing are optional and use your own free Gemini key, which stays on the phone.

## How it is built

| Folder | What is in it |
| --- | --- |
| `content/` | The story, cases, customers, vocabulary and overheard scenes, in plain text |
| `web/` | The game itself, in plain HTML, CSS and JavaScript |
| `app/` | A thin Android shell: files, microphone, live voice, one daily message |
| `art/` | Blender scripts that model and render every picture |
| `tools/` | Turns the content into data and records the voices |
| `test/` | Plays the whole game in a browser and measures the design rules |

```sh
python3 tools/build_content.py          # content -> web/data.json
python3 tools/voices.py                 # records lines that are new (needs edge-tts)
python3 art/scenes.py && python3 art/export.py   # needs bpy and Pillow
NODE_PATH=$(npm root -g) node test/play.cjs      # needs Playwright
gradle assembleRelease                  # needs the Android SDK
```

To sign a release, put a `keystore.properties` file with `file`, `pass` and `alias` in this folder. It is ignored by git.

Voices: Microsoft neural voices, recorded with edge-tts. Typeface: Bricolage Grotesque, SIL Open Font License.
