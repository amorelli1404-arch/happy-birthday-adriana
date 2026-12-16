# Happy Birthday Adriana 🌸

A locked birthday surprise: enter her birthday to open the lock, fall through the sky past messages and photos while "Oxygen" by Johnny Huynh plays, land on a blooming orange flower, then open the letter.

## Run it (localhost)

Needs Python 3 (nothing to install).

```bash
cd happy-birthday
python -m http.server 8765 --bind 127.0.0.1
```

Then open **http://localhost:8765** and click the 🔑 button yourself (browsers only allow music to start from a real click).

> The page has to be served from localhost — YouTube won't play the music if `index.html` is opened directly as a file.

## Python version

```bash
python birthday.py
```

Same lock, drop, photos, flower and letter, drawn with tkinter.

## Files

| File | What it is |
|------|------------|
| `index.html` | The full web version (HTML + CSS + JavaScript in one file) |
| `birthday.py` | The Python / tkinter version |
| `photos/photo*.jpg` | Photos for the web version |
| `photos/photo*.png` | Smaller copies for the Python version |

## Music

The web version streams the official video from YouTube.
If you put an `oxygen.mp3` next to `index.html`, both versions use that instead (offline).
