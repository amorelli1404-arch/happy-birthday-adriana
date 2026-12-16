"""
Locked birthday surprise in pure Python (tkinter, nothing to install).

Run:  python birthday.py

1. A lock box (no words). Type the birthday as DD/MM/YYYY and press Enter
   or the key button. Only 17/12/2008 opens it.
2. The lock pops open and falls, then a 13.5 second drop down through the sky:
   messages and polaroid photos (photos/ folder) take turns passing by, and it
   lands on a big blooming orange flower as "Happy Birthday Adriana" drops in.

3. An envelope arrives; click it to open a letter that types itself out.

Music: put the song in this folder as  oxygen.mp3  (plays on Windows, looping).
Esc quits, R replays after landing.
"""

import math
import random
import sys
import tkinter as tk
from datetime import date, datetime
from pathlib import Path

SONG_FILE = Path(__file__).with_name("oxygen.mp3")
LETTER = ("Happy 18th Adriana,\n\n"
          "You mean a lot to me. I wish you the best in the future, "
          "and I'll always be happy to help.\n\n"
          "Hope you enjoyed the gift.\n\n"
          "Much love,")
SIGNATURE = "your friend Riccardo"
HAND = "Segoe Print"

WIDTH, HEIGHT = 900, 680
FRAME_MS = 16
FPS = 1000 / FRAME_MS
SECRET_BIRTHDAY = date(2008, 12, 17)
DATE_FORMATS = ("%d/%m/%Y", "%d-%m-%Y", "%d.%m.%Y", "%Y-%m-%d", "%d %m %Y")
PLACEHOLDER = "dd / mm / yyyy"

DROP_FRAMES = int(13.5 * FPS)          # the drop: messages and photos take turns passing by
WORLD_SCREENS = 10                     # sky is 10 screens tall
MESSAGE_FRAMES = int(2.7 * FPS)
MESSAGES = [                           # (text, frame it starts appearing during the drop)
    ("Happy Birthday", int(0.5 * FPS)),
    ("You are an amazing friend", int(4.3 * FPS)),
    ("Wish you the best", int(8.1 * FPS)),
]
PHOTO_FRAMES = int(2.6 * FPS)
PHOTOS = [                             # (file, frame it starts, tilt direction)
    ("photo1.png", int(2.4 * FPS), -1),
    ("photo2.png", int(6.2 * FPS), 1),
    ("photo3.png", int(10.0 * FPS), -1),
]
PHOTO_DIR = Path(__file__).with_name("photos")
ENVELOPE_AT = 300                      # frames after landing before the envelope slides in
TYPE_FRAMES_PER_CHAR = 2.3
PAPER_W, PAPER_H = 520, 470
PETAL_COLORS = ["#ff8a4c", "#ff7fa0", "#ffb38a", "#ffc6d3", "#ff5e3a", "#ffd36b"]
SKY_STOPS = ["#ffe9d4", "#ffd2b5", "#ffb59c", "#ff9fa6", "#ff8fae", "#ffb0bf", "#ffc9c9"]
CREAM, BERRY = "#fff3e6", "#9c3a4a"
SCRIPT = "Segoe Script"

# (petal count, length, width factor, rotation offset, base colour, tip colour, delay frames)
RINGS = [
    (16, 230, .34, 0,  "#ff5e3a", "#ff9fb4", 0),
    (15, 204, .34, 12, "#ff6338", "#ffb29a", 12),
    (13, 170, .35, 5,  "#ff7040", "#ffc0a0", 24),
    (11, 132, .37, 17, "#ff7d45", "#ffd0b0", 36),
    (9,  94,  .40, 8,  "#ff8c4c", "#ffe1c4", 48),
    (7,  60,  .45, 25, "#ff9a55", "#fff0dc", 58),
]


def ease_in_out(t):
    t = max(0.0, min(1.0, t))
    return t * t * (3 - 2 * t)


def ease_out_back(t):
    t = max(0.0, min(1.0, t))
    c = 1.6
    return 1 + (c + 1) * (t - 1) ** 3 + c * (t - 1) ** 2


def mix(c1, c2, f):
    a = [int(c1[i:i + 2], 16) for i in (1, 3, 5)]
    b = [int(c2[i:i + 2], 16) for i in (1, 3, 5)]
    return "#%02x%02x%02x" % tuple(int(x + (y - x) * f) for x, y in zip(a, b))


def parse_birthday(text):
    for fmt in DATE_FORMATS:
        try:
            return datetime.strptime(text.strip(), fmt).date()
        except ValueError:
            continue
    return None


# ----------------------------------------------------------------- petals
class Petal:
    def __init__(self, x, y, kind):
        a = random.uniform(0, math.tau)
        s = random.uniform(3, 10)
        self.x, self.y, self.kind = x, y, kind
        self.w = random.uniform(6, 12)
        self.rot = random.uniform(0, math.tau)
        self.color = random.choice(PETAL_COLORS)
        if kind == "burst":
            self.vx, self.vy, self.life = math.cos(a) * s, math.sin(a) * s - 3, 200
        elif kind == "rush":                      # we're falling, so petals rush upward
            self.vx, self.vy, self.life = random.uniform(-.4, .4), random.uniform(-15, -8), 160
        else:
            self.vx, self.vy, self.life = random.uniform(-.5, .5), random.uniform(.6, 1.6), 900

    def step(self):
        self.rot += 0.07
        self.x += self.vx + (math.sin(self.rot) * .7 if self.kind != "rush" else 0)
        self.y += self.vy
        if self.kind != "rush":
            self.vx *= 0.985
            self.vy = min(self.vy + 0.05, 2.4)
        self.life -= 1

    @property
    def alive(self):
        return self.life > 0 and -60 < self.y < HEIGHT + 40

    def draw(self, c):
        if self.kind == "rush":
            c.create_oval(self.x - 3, self.y - self.w * 2, self.x + 3, self.y + self.w * 2,
                          fill=self.color, outline="")
            return
        dx, dy = math.cos(self.rot) * self.w, math.sin(self.rot) * self.w * .5
        c.create_polygon(self.x - dx, self.y - dy, self.x - dy, self.y + dx * .5, self.x + dx, self.y + dy,
                         self.x + dy, self.y - dx * .5, fill=self.color, outline="", smooth=True)


# ----------------------------------------------------------------- flower
def petal_points(cx, cy, length, width, angle):
    """Outline of a pointed petal growing from (cx, cy) in direction angle."""
    pts = []
    steps = 14
    side = []
    for i in range(steps + 1):
        t = i / steps
        half = width * math.sin(math.pi * t ** 0.85) * (1.05 - 0.35 * t)
        side.append((t * length, half))
    outline = side + [(d, -h) for d, h in reversed(side)]
    ca, sa = math.cos(angle), math.sin(angle)
    for d, h in outline:
        pts += [cx + d * ca - h * sa, cy + d * sa + h * ca]
    return pts


class Music:
    """Loops oxygen.mp3 using Windows' built-in MCI player (no installs). Silent elsewhere."""

    def __init__(self, path):
        self.ok = sys.platform == "win32" and path.exists()
        if not self.ok:
            print(f"(music) put the song at {path} to hear it")
            return
        import ctypes
        self._mci = ctypes.windll.winmm.mciSendStringW
        self._send(f'open "{path}" type mpegvideo alias song')

    def _send(self, command):
        error = self._mci(command, None, 0, 0)
        if error:
            print(f"(music) MCI error {error} for: {command}")
            self.ok = False

    def play(self):
        if self.ok:
            self._send("play song repeat")

    def stop(self):
        if self.ok:
            self._send("close song")


def draw_flower(c, cx, cy, g, spin, scale=1.0):
    """g = frames since the bloom started."""
    for n, length, wf, rot, base, tip, delay in RINGS:
        k = ease_out_back((g - delay) / 70)
        if k <= 0:
            continue
        ring_spin = spin + math.radians(rot) - (1 - min(k, 1)) * 1.2
        L = length * k * scale
        for i in range(n):
            a = ring_spin + i * math.tau / n - math.pi / 2
            for layer, f in ((0, 1.0), (1, .7), (2, .42)):   # tip colour -> base colour = fake gradient
                col = mix(tip, base, layer / 2)
                c.create_polygon(petal_points(cx, cy, L * f, L * wf * (1 - layer * .12), a),
                                 fill=col, outline=mix(base, "#a02828", .3) if layer == 0 else "",
                                 smooth=True)
    core = ease_out_back((g - 80) / 40)
    if core > 0:
        breathe = 1 + .06 * math.sin(g * .05)
        r = 40 * core * breathe * scale
        for rr, col in ((r, "#ff9a3c"), (r * .8, "#ffd36b"), (r * .45, "#fff3b0")):
            c.create_oval(cx - rr, cy - rr, cx + rr, cy + rr, fill=col, outline="")
        dot = max(1, 3 * scale)
        for k in range(30):
            a = k * 2.39996
            d = (5 + math.sqrt(k) * 5.5) * core * scale
            sx, sy = cx + math.cos(a) * d, cy + math.sin(a) * d
            c.create_oval(sx - dot, sy - dot, sx + dot, sy + dot,
                          fill="#ff7a2e" if k % 3 == 0 else "#ffb02e", outline="")


# ----------------------------------------------------------------- app
class BirthdayApp:
    def __init__(self, root):
        self.root = root
        self.c = tk.Canvas(root, width=WIDTH, height=HEIGHT, highlightthickness=0)
        self.c.pack()
        self.petals = []
        self.state = "locked"         # locked -> opening -> dropping -> landed
        self.t = 0
        self.shake = 0
        self.lock_y = 0.0
        self.lock_vy = 0.0
        self.shackle = 0.0
        self.envelope_opened = False
        self.letter_open = False
        self.letter_t = 0
        self.music = Music(SONG_FILE)
        self.photos = []
        for name, start, tilt in PHOTOS:
            path = PHOTO_DIR / name
            if path.exists():
                self.photos.append((tk.PhotoImage(file=str(path)), start, tilt))
            else:
                print(f"(photos) missing {path}")
        self.make_entry()
        root.bind("<Key-r>", lambda _e: self.start_drop() if self.state == "landed" and not self.letter_open else None)
        root.protocol("WM_DELETE_WINDOW", self.quit)
        root.bind("<Escape>", lambda _e: self.quit())
        self.c.bind("<Button-1>", self.on_click)
        self.loop()

    def quit(self):
        self.music.stop()
        self.root.destroy()

    # ---------- envelope + letter ----------
    def envelope_box(self):
        g = self.t - self.land_t - ENVELOPE_AT
        k = ease_out_back(g / 70)
        bob = math.sin(self.t * .05) * 6 if k >= 1 else 0
        w, h = 260, 170
        cx, cy = WIDTH / 2, HEIGHT - 120 + (1 - min(k, 1)) * 320 + bob
        return cx - w / 2, cy - h / 2, cx + w / 2, cy + h / 2, k

    def on_click(self, event):
        if self.state != "landed" or self.t - self.land_t < ENVELOPE_AT + 70:
            return
        if self.letter_open:
            px1, py1 = WIDTH / 2 + PAPER_W / 2, HEIGHT / 2 + PAPER_H / 2
            if px1 - 50 < event.x < px1 and py1 - 50 < event.y < py1:      # the ✕ corner
                self.letter_open = False
            else:
                self.letter_t = -10_000                                     # finish typing now
            return
        x0, y0, x1, y1, _k = self.envelope_box()
        if x0 < event.x < x1 and y0 < event.y < y1:
            if not self.envelope_opened:
                self.envelope_opened = True
                self.petals += [Petal((x0 + x1) / 2, (y0 + y1) / 2, "burst") for _ in range(70)]
                self.letter_t = self.t + 55
            else:
                self.letter_t = -10_000
            self.letter_open = True

    def draw_envelope(self):
        c = self.c
        x0, y0, x1, y1, k = self.envelope_box()
        if k <= 0:
            return
        cx = (x0 + x1) / 2
        c.create_rectangle(x0 + 6, y0 + 12, x1 + 6, y1 + 12, fill="#e98f98", outline="")     # shadow
        c.create_rectangle(x0, y0, x1, y1, fill="#efc3ab", outline="")
        if self.envelope_opened:
            peek = min(1.0, (self.t - self.letter_t + 55) / 40)
            c.create_rectangle(x0 + 18, y0 + 10 - peek * 80, x1 - 18, y1 - 20, fill="#fffaf1", outline="")
            c.create_polygon(x0, y0, x1, y0, cx, y0 - 95, fill="#eeb49a", outline="")      # flap flipped up
        c.create_polygon(x0, y0, cx, y0 + (y1 - y0) * .56, x1, y0, x1, y1, x0, y1, fill="#fbd8c3", outline="")
        if not self.envelope_opened:
            c.create_polygon(x0, y0, x1, y0, cx, y0 + (y1 - y0) * .62, fill="#f4c0a6", outline="#e3a68c")
            pulse = 3 * math.sin(self.t * .1)
            sy = y0 + (y1 - y0) * .6
            r = 28 + pulse
            c.create_oval(cx - r - 6, sy - r - 6, cx + r + 6, sy + r + 6, outline="#ffffff", width=2)
            c.create_oval(cx - 28, sy - 28, cx + 28, sy + 28, fill="#c9314d", outline="#a2223b", width=3)
            c.create_text(cx, sy, text="R", font=(HAND, 20, "bold"), fill="#ffd9cf")

    def draw_letter(self):
        c = self.c
        if not self.letter_open or self.t < self.letter_t - 20:
            return
        c.create_rectangle(0, 0, WIDTH, HEIGHT, fill="#6e232d", stipple="gray50", outline="")
        x0, y0 = WIDTH / 2 - PAPER_W / 2, HEIGHT / 2 - PAPER_H / 2
        x1, y1 = x0 + PAPER_W, y0 + PAPER_H
        c.create_rectangle(x0 + 8, y0 + 14, x1 + 8, y1 + 14, fill="#b0606a", outline="")
        c.create_rectangle(x0, y0, x1, y1, fill="#fffaf1", outline="#e8cfc0")
        for ly in range(int(y0 + 78), int(y1 - 20), 36):
            c.create_line(x0 + 20, ly, x1 - 20, ly, fill="#ffd2dc")
        draw_flower(c, x1 - 10, y0 + 8, 400, spin=.3, scale=.22)
        typed = max(0, int((self.t - self.letter_t) / TYPE_FRAMES_PER_CHAR))
        body = LETTER[:typed]
        item = c.create_text(x0 + 36, y0 + 46, text=body, anchor="nw", width=PAPER_W - 72,
                             font=(HAND, 15), fill="#5b2a35")
        signed = SIGNATURE[:max(0, typed - len(LETTER))]
        bottom = c.bbox(item)[3] if body else y0 + 46
        if signed:
            c.create_text(x0 + 36, bottom + 4, text=signed, anchor="nw", font=(HAND, 17, "bold"), fill="#c9314d")
        elif typed < len(LETTER) and self.t % 30 < 15:
            last = c.bbox(item) if body else (x0 + 36, y0 + 46, x0 + 36, y0 + 76)
            c.create_line(last[2] + 3, last[3] - 30, last[2] + 3, last[3] - 6, fill="#c9314d", width=2)
        c.create_text(x1 - 25, y1 - 25, text="✕", font=("Segoe UI", 14), fill="#c9314d")

    # ---------- lock box widgets ----------
    def make_entry(self):
        self.entry = tk.Entry(self.root, font=("Segoe UI", 15, "bold"), justify="center", width=13,
                              fg="#c9a092", bg=CREAM, relief="flat", insertbackground=BERRY)
        self.entry.insert(0, PLACEHOLDER)
        self.entry.bind("<FocusIn>", self.clear_placeholder)
        self.entry.bind("<Return>", lambda _e: self.try_unlock())
        self.key = tk.Button(self.root, text="\U0001F511", font=("Segoe UI Emoji", 14), bg=CREAM,
                             activebackground="white", relief="flat", cursor="hand2", command=self.try_unlock)
        self.entry_win = self.c.create_window(0, 0, window=self.entry)
        self.key_win = self.c.create_window(0, 0, window=self.key)

    def clear_placeholder(self, _e):
        if self.entry.get() == PLACEHOLDER:
            self.entry.delete(0, "end")
            self.entry.config(fg=BERRY)

    def try_unlock(self):
        if self.state != "locked":
            return
        if parse_birthday(self.entry.get()) == SECRET_BIRTHDAY:
            self.music.play()
            self.state = "opening"
            self.t = 0
            self.petals += [Petal(WIDTH / 2, HEIGHT / 2 - 60, "burst") for _ in range(90)]
            self.c.delete(self.entry_win, self.key_win)
            self.root.focus_set()
        else:
            self.shake = 30

    # ---------- drawing: lock ----------
    def draw_lock(self):
        c = self.c
        cx = WIDTH / 2 + math.sin(self.shake * 1.1) * self.shake * .6
        cy = HEIGHT / 2 + 40 + self.lock_y + math.sin(self.t * .05) * 6 * (self.state == "locked")
        tilt = self.lock_y * .02
        self.sky_gradient(["#ffe1c6", "#ffb59c", "#ff8fae"], 0, 1)
        # shackle (lifts + swings when opened)
        lift = self.shackle * 40
        sx = cx + self.shackle * 18
        for w, col in ((34, "#f3c2a3"), (26, "#ffe6d2")):
            c.create_arc(sx - 85, cy - 205 - lift, sx + 85, cy - 35 - lift, start=0, extent=180,
                         style="arc", outline=col, width=w)
            c.create_line(sx - 85, cy - 120 - lift, sx - 85, cy - 90, fill=col, width=w)
            if self.shackle < .1:
                c.create_line(sx + 85, cy - 120 - lift, sx + 85, cy - 90, fill=col, width=w)
        # body
        x0, y0, x1, y1 = cx - 140 + tilt, cy - 100, cx + 140 + tilt, cy + 130
        r = 46
        top_col, bottom_col = "#ffb07a", "#ff7fa0"
        self.round_rect(x0, y0 + 8, x1, y1 + 10, r, "#e9607a")              # shadow edge
        self.round_rect(x0, y0, x1, y0 + 2 * r + 4, r, top_col)
        self.round_rect(x0, y1 - 2 * r - 4, x1, y1, r, bottom_col)
        bands = 20
        for i in range(bands):
            f = i / bands
            yy = y0 + r + (y1 - y0 - 2 * r) * f
            c.create_rectangle(x0, yy, x1, yy + (y1 - y0 - 2 * r) / bands + 1,
                               fill=mix(top_col, bottom_col, f), outline="")
        c.create_line(x0 + r, y0 + 6, x1 - r, y0 + 6, fill="#ffd2b0", width=5, capstyle="round")
        # keyhole (glows gold when opened)
        kc = "#ffd36b" if self.state != "locked" else BERRY
        c.create_oval(cx - 17 + tilt, cy - 62, cx + 17 + tilt, cy - 28, fill=kc, outline="")
        c.create_rectangle(cx - 7 + tilt, cy - 40, cx + 7 + tilt, cy - 8, fill=kc, outline="")
        if self.state == "locked":
            c.coords(self.entry_win, cx - 26, cy + 50)
            c.coords(self.key_win, cx + 100, cy + 50)
            self.entry.config(highlightthickness=3 if self.shake else 0, highlightbackground="#ff3d5e",
                              highlightcolor="#ff3d5e")

    def round_rect(self, x0, y0, x1, y1, r, fill):
        pts = [x0 + r, y0, x1 - r, y0, x1, y0, x1, y0 + r, x1, y1 - r, x1, y1,
               x1 - r, y1, x0 + r, y1, x0, y1, x0, y1 - r, x0, y0 + r, x0, y0]
        self.c.create_polygon(pts, smooth=True, fill=fill, outline="")

    # ---------- drawing: drop ----------
    @staticmethod
    def sky_color(stops, f):
        seg = max(0.0, min(1.0, f)) * (len(stops) - 1)
        k = min(int(seg), len(stops) - 2)
        return mix(stops[k], stops[k + 1], seg - k)

    def sky_gradient(self, stops, top_f, bottom_f, bands=34):
        for i in range(bands):
            col = self.sky_color(stops, top_f + (bottom_f - top_f) * i / bands)
            y0 = i * HEIGHT / bands
            self.c.create_rectangle(0, y0, WIDTH, y0 + HEIGHT / bands + 1, fill=col, outline="")

    def camera(self):
        progress = min(1.0, self.t / DROP_FRAMES)
        # accelerate, then glide in to land softly
        e = progress ** 2 * (3 - 2 * progress) if progress < 1 else 1
        return e * (WORLD_SCREENS - 1) * HEIGHT

    def draw_drop(self):
        c = self.c
        cam = self.camera()
        total = WORLD_SCREENS * HEIGHT
        self.sky_gradient(SKY_STOPS, cam / total, (cam + HEIGHT) / total)
        speed = abs(self.camera_speed())
        for x, wy, r, kind in self.sky_things:
            y = wy - cam
            if -250 < y < HEIGHT + 250:
                if kind == "orb":
                    here = self.sky_color(SKY_STOPS, wy / total)
                    for k in range(6):                       # soft glow: rings fading into the sky
                        rr = r * (1 - k / 6)
                        col = mix(here, "#fff6ef", (k + 1) / 8)
                        c.create_oval(x - rr, y - rr, x + rr, y + rr, fill=col, outline="")
                else:
                    tw = 2 + 2 * math.sin(self.t * .2 + x)
                    tail = min(120, speed * 3)
                    c.create_line(x, y, x, y + tail, fill="#fff4ea", width=2)
                    c.create_oval(x - tw, y - tw, x + tw, y + tw, fill="white", outline="")
        self.draw_photos()
        self.draw_messages(cam / total)
        landing = (WORLD_SCREENS - 1) * HEIGHT - cam
        if self.state == "landed":
            g = self.t - self.land_t
            draw_flower(c, WIDTH / 2, landing + HEIGHT * .86, g, spin=g * .002)
            self.draw_title(g, landing + HEIGHT * .2)

    def draw_messages(self, sky_f):
        """Each message rises up from below, holds, then flies up past you as you fall."""
        if self.state != "dropping" and self.t > DROP_FRAMES:
            return
        sky = self.sky_color(SKY_STOPS, sky_f + .05)
        for text, start in MESSAGES:
            p = (self.t - start) / MESSAGE_FRAMES
            if not 0 < p < 1:
                continue
            if p < .18:                                   # arriving from below, growing
                k = ease_in_out(p / .18)
                y, size, fade = HEIGHT * (.5 + .4 * (1 - k)), 26 + 34 * k, k
            elif p < .76:                                 # readable
                k = (p - .18) / .58
                y, size, fade = HEIGHT * (.5 - .04 * k), 60, 1
            else:                                         # flying up and away
                k = ease_in_out((p - .76) / .24)
                y, size, fade = HEIGHT * (.46 - .6 * k), 60 + 20 * k, 1 - k
            font = (SCRIPT, int(size), "bold")
            self.c.create_text(WIDTH / 2 + 3, y + 5, text=text, font=font, width=WIDTH - 120,
                               justify="center", fill=mix(sky, "#ff6f91", fade))
            self.c.create_text(WIDTH / 2, y, text=text, font=font, width=WIDTH - 120,
                               justify="center", fill=mix(sky, "#ffffff", fade))

    def draw_photos(self):
        """Polaroids rise up from below, hold for a moment, then fly up past you."""
        if self.state != "dropping":
            return
        c = self.c
        for img, start, tilt in self.photos:
            p = (self.t - start) / PHOTO_FRAMES
            if not 0 < p < 1:
                continue
            if p < .18:
                y = HEIGHT * (.5 + .7 * (1 - ease_in_out(p / .18)))
            elif p < .78:
                y = HEIGHT * (.5 - .05 * (p - .18) / .6)
            else:
                y = HEIGHT * (.45 - .9 * ease_in_out((p - .78) / .22))
            x = WIDTH / 2 + tilt * 14
            w, h = img.width(), img.height()
            pad, chin = 10, 34
            c.create_rectangle(x - w / 2 - pad + 8, y - h / 2 - pad + 12, x + w / 2 + pad + 8,
                               y + h / 2 + chin + 12, fill="#e98f98", outline="")           # shadow
            c.create_rectangle(x - w / 2 - pad, y - h / 2 - pad, x + w / 2 + pad, y + h / 2 + chin,
                               fill="#fffdf8", outline="#f1e4da")
            c.create_image(x, y, image=img)
            tx, ty = x, y - h / 2 - pad
            c.create_polygon(tx - 48, ty - 10, tx + 46, ty - 16, tx + 48, ty + 10, tx - 46, ty + 16,
                             fill="#ffc6d3", outline="")                                       # tape

    def camera_speed(self):
        if self.t >= DROP_FRAMES:
            return 0
        now = self.camera()
        self.t -= 1
        prev = self.camera()
        self.t += 1
        return now - prev

    def draw_title(self, g, y):
        c = self.c
        font = (SCRIPT, 56, "bold")
        spacing = 48
        n = 0
        for line, line_y in (("Happy Birthday", y - 20), ("Adriana", y + 75)):
            x0 = WIDTH / 2 - (len(line) - 1) * spacing / 2
            for i, ch in enumerate(line):
                k = ease_out_back((g - 110 - n * 5) / 40)
                n += 1
                if ch == " " or k <= 0:
                    continue
                yy = line_y - (1 - min(k, 1)) * 170
                c.create_text(x0 + i * spacing + 3, yy + 5, text=ch, font=font, fill="#ff7fa0")
                c.create_text(x0 + i * spacing, yy, text=ch, font=font, fill="white")
        if g == 230:
            self.petals += [Petal(WIDTH / 2, HEIGHT * .8, "burst") for _ in range(110)]

    # ---------- state changes ----------
    def start_drop(self):
        self.state = "dropping"
        self.t = 0
        self.envelope_opened = False
        self.letter_open = False
        total = WORLD_SCREENS * HEIGHT
        self.sky_things = (
            [(random.uniform(0, WIDTH), random.uniform(0, total - HEIGHT), random.uniform(20, 70), "orb")
             for _ in range(45)] +
            [(random.uniform(0, WIDTH), random.uniform(0, total - HEIGHT), 0, "spark") for _ in range(120)]
        )

    # ---------- main loop ----------
    def loop(self):
        self.t += 1
        self.shake = max(0, self.shake - 1)
        if self.state == "opening":
            self.shackle = min(1.0, self.shackle + .06)
            if self.t > 25:
                self.lock_vy += 1.1
                self.lock_y += self.lock_vy
            if self.lock_y > HEIGHT:
                self.start_drop()
        if self.state == "dropping" and self.t >= DROP_FRAMES - 50:
            self.state, self.land_t = "landed", self.t

        if self.state == "dropping" and len(self.petals) < 80:
            self.petals.append(Petal(random.uniform(0, WIDTH), HEIGHT + 20, "rush"))
        elif self.state != "dropping" and len(self.petals) < 35 and random.random() < .35:
            self.petals.append(Petal(random.uniform(0, WIDTH), -20, "drift"))
        for p in self.petals:
            p.step()
        self.petals = [p for p in self.petals if p.alive]

        keep = {self.entry_win, self.key_win} if self.state == "locked" else set()
        for item in self.c.find_all():
            if item not in keep:
                self.c.delete(item)
        if self.state in ("locked", "opening"):
            self.draw_lock()
        else:
            self.draw_drop()
        if self.state == "landed":
            self.draw_envelope()
        for p in self.petals:
            p.draw(self.c)
        if self.state == "landed":
            self.draw_letter()
        self.root.after(FRAME_MS, self.loop)


def main():
    root = tk.Tk()
    root.title("\U0001F512")
    root.resizable(False, False)
    BirthdayApp(root)
    root.mainloop()


if __name__ == "__main__":
    main()
