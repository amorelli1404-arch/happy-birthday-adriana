https://amorelli1404-arch.github.io/happy-birthday-adriana/ 
HTML 
<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>🔒</title>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link href="https://fonts.googleapis.com/css2?family=Dancing+Script:wght@700&family=Caveat:wght@500;700&display=swap" rel="stylesheet">
<style>
  :root {
    --deep: #ff5e3a;
    --orange: #ff8a4c;
    --peach: #ffb38a;
    --pink: #ff7fa0;
    --blush: #ffc6d3;
    --cream: #fff3e6;
    --gold: #ffd36b;
    --script: "Dancing Script", "Segoe Script", "Brush Script MT", cursive;
    --hand: "Caveat", "Segoe Print", "Bradley Hand", cursive;
    --drop-ms: 13500ms;
  }
  * { box-sizing: border-box; margin: 0; padding: 0; }
  html, body { height: 100%; overflow: hidden; }
  body { background: #ffd2b5; font-family: system-ui, sans-serif; }
  canvas#petals { position: fixed; inset: 0; pointer-events: none; z-index: 20; }

  /* ================= LOCK BOX (no words) ================= */
  #lockScreen {
    position: fixed; inset: 0; z-index: 30; display: grid; place-items: center;
    background:
      radial-gradient(circle at 50% 110%, rgba(255, 211, 107, .7), transparent 55%),
      linear-gradient(165deg, #ffe1c6 0%, #ffb59c 50%, #ff8fae 100%);
    transition: background-color 1s;
  }
  #lockScreen.gone { opacity: 0; pointer-events: none; transition: opacity .8s ease .6s; }

  .lock { position: relative; width: 270px; display: flex; flex-direction: column; align-items: center;
          animation: hover 3.5s ease-in-out infinite; }
  @keyframes hover { 50% { transform: translateY(-10px); } }

  .shackle {
    width: 160px; height: 120px; margin-bottom: -30px;
    border: 26px solid #ffe6d2; border-bottom: none; border-radius: 90px 90px 0 0;
    box-shadow: inset 0 6px 0 rgba(255,255,255,.7), 0 -2px 0 #f3c2a3;
    transform-origin: 85% 100%;
    transition: transform .6s cubic-bezier(.3, 1.6, .5, 1);
  }
  .lock-body {
    position: relative; width: 270px; height: 230px; border-radius: 48px;
    background: linear-gradient(160deg, #ffb07a 0%, var(--orange) 40%, var(--pink) 100%);
    box-shadow:
      inset 0 10px 0 rgba(255,255,255,.35),
      inset 0 -14px 0 rgba(200, 60, 70, .2),
      0 24px 50px rgba(190, 70, 80, .35);
    display: flex; flex-direction: column; align-items: center; justify-content: center; gap: 20px;
  }
  .keyhole { position: relative; width: 34px; height: 54px; }
  .keyhole::before { content: ""; position: absolute; top: 0; left: 0; width: 34px; height: 34px; border-radius: 50%; background: #9c3a4a; }
  .keyhole::after  { content: ""; position: absolute; top: 24px; left: 10px; width: 14px; height: 30px; border-radius: 0 0 7px 7px; background: #9c3a4a; }
  .lock.open .keyhole::before, .lock.open .keyhole::after { background: var(--gold); box-shadow: 0 0 22px var(--gold); }

  .field { display: flex; gap: 8px; }
  .field input {
    width: 168px; padding: 10px 12px; font: 600 1rem system-ui, sans-serif; color: #9c3a4a;
    border: none; border-radius: 16px; background: var(--cream); outline: none; text-align: center;
    box-shadow: inset 0 3px 0 rgba(156, 58, 74, .15);
    transition: box-shadow .2s;
  }
  .field input:focus { box-shadow: inset 0 3px 0 rgba(156,58,74,.15), 0 0 0 4px rgba(255, 243, 230, .6); }
  .field button {
    width: 46px; border: none; border-radius: 16px; cursor: pointer;
    background: var(--cream); color: var(--deep); font-size: 1.3rem;
    box-shadow: 0 5px 0 #e9b49b; transition: transform .1s, box-shadow .1s;
  }
  .field button:hover  { background: #fff; }
  .field button:active { transform: translateY(4px); box-shadow: 0 1px 0 #e9b49b; }

  .lock.wrong { animation: shake .5s ease; }
  .lock.wrong .field input { box-shadow: 0 0 0 4px #ff3d5e; }
  @keyframes shake {
    15%, 55% { transform: translateX(-16px) rotate(-3deg); }
    35%, 75% { transform: translateX(16px) rotate(3deg); }
  }
  .lock.open .shackle { transform: translateY(-34px) rotate(24deg); }
  .lock.falling { animation: fallAway 1s cubic-bezier(.6, 0, .9, .4) .55s forwards; }
  @keyframes fallAway { to { transform: translateY(110vh) rotate(25deg); } }

  /* ================= THE 10 SECOND DROP ================= */
  #drop { position: fixed; inset: 0; overflow: hidden; }
  #world {
    position: absolute; top: 0; left: 0; width: 100%; height: 1000vh;
    background: linear-gradient(180deg,
      #ffe9d4 0%, #ffd2b5 18%, #ffb59c 40%, #ff9fa6 62%, #ff8fae 80%, #ffb0bf 92%, #ffc9c9 100%);
    transition: transform var(--drop-ms) cubic-bezier(.5, 0, .2, 1);
  }
  .orb {
    position: absolute; border-radius: 50%; filter: blur(8px);
    background: radial-gradient(circle, rgba(255,255,255,.8), rgba(255,200,170,0) 70%);
  }
  .spark {
    position: absolute; width: 6px; height: 6px; border-radius: 50%;
    background: #fff; box-shadow: 0 0 10px 3px rgba(255, 230, 180, .9);
    animation: twinkle 1.6s ease-in-out infinite alternate;
  }
  @keyframes twinkle { from { opacity: .2; transform: scale(.6); } to { opacity: 1; transform: scale(1.2); } }
  .streak {
    position: absolute; width: 2px; border-radius: 2px;
    background: linear-gradient(rgba(255,255,255,0), rgba(255,255,255,.75));
  }

  /* landing: the flower + message */
  .landing {
    position: absolute; left: 0; bottom: 0; width: 100%; height: 100vh;
    display: flex; flex-direction: column; align-items: center; justify-content: flex-start;
  }
  .landing h1 {
    position: relative; z-index: 3; margin-top: 7vh;
    font-family: var(--script); font-weight: 700; text-align: center; line-height: 1;
    font-size: clamp(3.2rem, 12vw, 8rem); color: #fff;
    text-shadow: 0 3px 0 var(--pink), 0 12px 34px rgba(190, 60, 70, .45);
    padding: 0 12px;
  }
  .landing h1 .word { display: inline-block; white-space: nowrap; }
  .landing h1 .word span { display: inline-block; opacity: 0; transform: translateY(-160px) rotate(-14deg) scale(.6); }
  .landed .landing h1 .word span { animation: letterDrop 1s cubic-bezier(.3, 1.6, .5, 1) forwards; }
  @keyframes letterDrop { to { opacity: 1; transform: none; } }

  .flower-wrap {
    position: absolute; left: 50%; bottom: -14vmin; width: min(108vmin, 760px); aspect-ratio: 1;
    transform: translateX(-50%);
  }
  .flower-wrap svg { width: 100%; height: 100%; overflow: visible; filter: drop-shadow(0 18px 30px rgba(180, 60, 50, .3)); }
  .flower-spin { transform-box: fill-box; transform-origin: center; }
  .landed .flower-spin { animation: slowTurn 60s linear 3s infinite; }
  @keyframes slowTurn { to { transform: rotate(360deg); } }

  .ring { transform-box: fill-box; transform-origin: center; transform: scale(.08) rotate(-70deg); opacity: 0; }
  .landed .ring { animation: unfurl 2.2s cubic-bezier(.25, 1.25, .4, 1) forwards; animation-delay: var(--d); }
  @keyframes unfurl { to { transform: scale(1) rotate(0deg); opacity: 1; } }
  .core { transform-box: fill-box; transform-origin: center; transform: scale(0); }
  .landed .core { animation: unfurl 1s cubic-bezier(.3, 1.8, .5, 1) 1.5s forwards, breathe 3s ease-in-out 3s infinite; }
  @keyframes breathe { 50% { transform: scale(1.08); } }
  .halo { opacity: 0; transition: opacity 2.5s ease; }
  .landed .halo { opacity: 1; }

  #replay {
    position: absolute; right: 20px; bottom: 20px; z-index: 4;
    width: 50px; height: 50px; border-radius: 50%; border: 2px solid rgba(255,255,255,.85);
    background: rgba(255,255,255,.25); color: #fff; font-size: 1.4rem; cursor: pointer;
    opacity: 0; transition: opacity 1s ease 4s, background .2s;
  }
  .landed #replay { opacity: 1; }
  #replay:hover { background: rgba(255,255,255,.45); }

  /* ---------- camera sway while falling ---------- */
  /* period chosen so the sway is exactly centred at the moment we land (12.6s / 3.75 cycles) */
  #camera { position: absolute; inset: 0; }
  .falling #camera { animation: sway 3.36s ease-in-out infinite; }
  .landed #camera  { animation: settle .9s ease-out forwards; }
  @keyframes sway {
    0%, 100% { transform: scale(1.07) rotate(-1.4deg) translateX(-10px); }
    50%      { transform: scale(1.07) rotate(1.4deg)  translateX(10px); }
  }
  @keyframes settle { from { transform: scale(1.07); } to { transform: none; } }

  /* soft clouds you fall through */
  .cloud {
    position: absolute; border-radius: 50%; filter: blur(10px);
    background:
      radial-gradient(ellipse at 35% 55%, rgba(255,255,255,.85), rgba(255,255,255,0) 60%),
      radial-gradient(ellipse at 65% 45%, rgba(255,245,235,.8), rgba(255,255,255,0) 62%);
  }

  /* near-camera bokeh that whooshes up past you */
  #near { position: fixed; inset: 0; pointer-events: none; z-index: 18; overflow: hidden; transition: opacity 1s; }
  #near.calm { opacity: 0; }
  .bokeh {
    position: absolute; bottom: -30vh; border-radius: 50%; filter: blur(6px);
    animation: whoosh linear infinite;
  }
  @keyframes whoosh { to { transform: translateY(-170vh); } }

  /* ---------- messages that pass by while falling ---------- */
  #messages { position: fixed; inset: 0; z-index: 25; pointer-events: none; display: grid; place-items: center; }
  .msg {
    grid-area: 1 / 1; text-align: center; padding: 0 6vw;
    font-family: var(--script); font-weight: 700; line-height: 1.1;
    font-size: clamp(3rem, 11vw, 6.5rem); color: #fff;
    text-shadow: 0 4px 0 #ff6f91, 0 0 30px rgba(200, 50, 70, .55), 0 0 60px rgba(255, 120, 90, .5);
    opacity: 0;
    animation: passBy var(--life) cubic-bezier(.3, .7, .4, 1) forwards;
    animation-delay: var(--at);
  }
  @keyframes passBy {
    0%   { opacity: 0; transform: translateY(40vh) scale(.4); filter: blur(14px); }
    18%  { opacity: 1; transform: translateY(0) scale(1); filter: blur(0); }
    76%  { opacity: 1; transform: translateY(-4vh) scale(1.03); filter: blur(0); }
    100% { opacity: 0; transform: translateY(-60vh) scale(1.3); filter: blur(12px); }
  }

  /* ---------- polaroids that pass by while falling ---------- */
  .polaroid {
    grid-area: 1 / 1; position: relative; margin: 0;
    width: min(68vw, 340px); padding: 10px 10px 40px;
    background: #fffdf8; border-radius: 3px;
    box-shadow: 0 20px 40px rgba(120, 40, 50, .35), 0 2px 4px rgba(0,0,0,.12);
    opacity: 0;
    animation: photoPass var(--life) cubic-bezier(.3, .7, .4, 1) forwards;
    animation-delay: var(--at);
  }
  .polaroid.portrait { width: min(54vw, 270px); }
  .polaroid img { display: block; width: 100%; border-radius: 2px; filter: saturate(1.05) contrast(1.02); }
  .tape {
    position: absolute; top: -14px; left: 50%; width: 96px; height: 28px; z-index: 1;
    transform: translateX(-50%) rotate(-4deg);
    background: repeating-linear-gradient(90deg, rgba(255, 190, 205, .82) 0 8px, rgba(255, 210, 220, .82) 8px 16px);
    box-shadow: 0 1px 3px rgba(0,0,0,.12);
  }
  @keyframes photoPass {
    0%   { opacity: 0; transform: translateY(60vh) rotate(calc(var(--tilt) * -3)) scale(.6); filter: blur(10px); }
    18%  { opacity: 1; transform: translateY(0) rotate(var(--tilt)) scale(1); filter: blur(0); }
    78%  { opacity: 1; transform: translateY(-5vh) rotate(calc(var(--tilt) * .6)) scale(1.02); filter: blur(0); }
    100% { opacity: 0; transform: translateY(-75vh) rotate(calc(var(--tilt) * 2.5)) scale(1.15); filter: blur(10px); }
  }

  /* ---------- landing polish ---------- */
  .landed .halo { animation: haloPulse 4s ease-in-out 2.5s infinite; }
  @keyframes haloPulse { 50% { opacity: .55; } }
  .landing h1 .name {
    display: block; margin-top: .05em; font-size: 1.18em; color: #fff4d2;
    text-shadow: 0 3px 0 var(--deep), 0 0 36px rgba(255, 211, 107, .9);
  }
  .landed .landing h1 { animation: titleGlow 3.5s ease-in-out 4s infinite; }
  @keyframes titleGlow { 50% { filter: drop-shadow(0 0 18px rgba(255, 240, 200, .95)); } }

  /* ---------- music toggle ---------- */
  #sound {
    position: fixed; left: 16px; top: 16px; z-index: 45; width: 44px; height: 44px;
    border-radius: 50%; border: 2px solid rgba(255,255,255,.8); background: rgba(255,255,255,.25);
    color: #fff; font-size: 1.1rem; cursor: pointer; backdrop-filter: blur(4px);
  }
  #sound:hover { background: rgba(255,255,255,.45); }
  /* YouTube requires its player to stay visible, so it sits as a small "now playing" card */
  #ytCard {
    position: fixed; left: 14px; bottom: 14px; z-index: 44; width: 200px; aspect-ratio: 16 / 9;
    border-radius: 12px; overflow: hidden; opacity: .9;
    box-shadow: 0 8px 20px rgba(120, 40, 50, .3), 0 0 0 2px rgba(255,255,255,.7);
  }
  #ytCard iframe { width: 100%; height: 100%; border: 0; pointer-events: none; }

  /* ---------- the envelope ---------- */
  .envelope {
    position: fixed; left: 50%; bottom: 5vh; z-index: 26;
    width: min(74vw, 300px); aspect-ratio: 3 / 2;
    transform: translate(-50%, 170%) rotate(-4deg);
    transition: transform 1.3s cubic-bezier(.3, 1.35, .5, 1);
    cursor: pointer; perspective: 900px;
  }
  .envelope.show { transform: translate(-50%, 0) rotate(-4deg); animation: envBob 3s ease-in-out 1.3s infinite; }
  @keyframes envBob { 50% { transform: translate(-50%, -8px) rotate(-2deg); } }
  .envelope:focus-visible { outline: 3px solid #fff; outline-offset: 6px; border-radius: 10px; }
  .env-back, .env-front, .env-flap, .env-paper { position: absolute; }
  .env-back  { inset: 0; border-radius: 10px; background: #efc3ab; box-shadow: 0 22px 40px rgba(150, 50, 60, .35); }
  .env-paper { left: 7%; right: 7%; top: 6%; height: 82%; border-radius: 6px; background: #fffaf1;
               transition: transform .8s ease .45s; }
  .env-front { inset: 0; border-radius: 10px; z-index: 2;
               background: linear-gradient(170deg, #ffe6d4, #f9cdb6);
               clip-path: polygon(0 0, 50% 56%, 100% 0, 100% 100%, 0 100%); }
  .env-flap  { left: 0; right: 0; top: 0; height: 62%; z-index: 3;
               background: linear-gradient(#f6c7ad, #eeb49a);
               clip-path: polygon(0 0, 100% 0, 50% 100%);
               transform-origin: top; transition: transform .7s ease, z-index 0s .35s; }
  .seal {
    position: absolute; left: 50%; top: 60%; width: 58px; height: 58px; margin: -29px 0 0 -29px; z-index: 4;
    border-radius: 47% 53% 50% 50% / 52% 48% 52% 48%;
    background: radial-gradient(circle at 35% 30%, #ff8b7b, #c9314d 62%, #a2223b);
    box-shadow: 0 3px 6px rgba(80, 10, 20, .35), inset 0 0 0 5px rgba(255,255,255,.08);
    display: grid; place-items: center;
    font: 700 1.7rem var(--hand); color: #ffd9cf; text-shadow: 0 -1px 0 rgba(0,0,0,.25);
    animation: sealGlow 1.8s ease-in-out infinite; transition: transform .4s, opacity .4s;
  }
  @keyframes sealGlow { 50% { box-shadow: 0 3px 6px rgba(80,10,20,.35), 0 0 0 10px rgba(255,255,255,.25); } }
  .envelope.opened .seal      { transform: scale(1.4) rotate(25deg); opacity: 0; }
  .envelope.opened .env-flap  { transform: rotateX(180deg); z-index: 0; }
  .envelope.opened .env-paper { transform: translateY(-55%); }

  /* ---------- the letter ---------- */
  #letter {
    position: fixed; inset: 0; z-index: 40; display: grid; place-items: center;
    background: rgba(110, 35, 45, .28); backdrop-filter: blur(4px);
    opacity: 0; pointer-events: none; transition: opacity .6s;
  }
  #letter.open { opacity: 1; pointer-events: auto; }
  .paper {
    position: relative; width: min(88vw, 470px); padding: 46px 36px 40px;
    font-family: var(--hand); font-weight: 500; font-size: clamp(1.4rem, 5vw, 1.8rem);
    line-height: 1.6em; color: #5b2a35;
    background-color: #fffaf1;
    background-image:
      radial-gradient(circle at 20% 15%, rgba(255, 200, 160, .18), transparent 40%),
      repeating-linear-gradient(transparent 0 calc(1.6em - 1px), rgba(255, 127, 160, .28) calc(1.6em - 1px) 1.6em);
    background-position: 0 0, 0 46px;
    border-radius: 4px;
    box-shadow: 0 30px 60px rgba(90, 20, 30, .35), 0 0 0 1px rgba(200, 140, 120, .25);
    transform: translateY(50vh) scale(.3) rotate(-10deg);
    transition: transform 1s cubic-bezier(.3, 1.3, .5, 1);
  }
  #letter.open .paper { transform: rotate(-1.2deg); }
  #letterText { white-space: pre-line; min-height: 9.6em; }
  .caret { display: inline-block; width: 2px; height: 1em; margin-left: 2px; background: #c9314d;
           vertical-align: -.1em; animation: blink .8s steps(1) infinite; }
  @keyframes blink { 50% { opacity: 0; } }
  .sign { font-weight: 700; font-size: 1.15em; color: #c9314d; }
  .pressed { position: absolute; right: -26px; top: -30px; width: 110px; transform: rotate(18deg); opacity: .92;
             filter: drop-shadow(0 6px 8px rgba(120, 40, 40, .25)); }
  .pressed .ring, .pressed .core, .pressed .halo { transform: none; opacity: 1; animation: none; }
  .pressed svg { width: 100%; height: auto; overflow: visible; }
  #closeLetter {
    position: absolute; right: 12px; bottom: 10px; width: 38px; height: 38px; border-radius: 50%;
    border: none; background: transparent; color: #c9314d; font-size: 1.4rem; cursor: pointer; opacity: .6;
  }
  #closeLetter:hover { opacity: 1; background: rgba(201, 49, 77, .08); }

  @media (prefers-reduced-motion: reduce) { :root { --drop-ms: 1500ms; } }
</style>
</head>
<body>

<!-- ============ LOCK BOX ============ -->
<section id="lockScreen">
  <form class="lock" id="lock" autocomplete="off">
    <div class="shackle"></div>
    <div class="lock-body">
      <div class="keyhole"></div>
      <div class="field">
        <input type="date" id="bday" required aria-label="Birthday">
        <button type="submit" aria-label="Unlock">🔑</button>
      </div>
    </div>
  </form>
</section>

<!-- ============ DROP ============ -->
<div id="drop" hidden>
 <div id="camera">
  <div id="world">
    <section class="landing">
      <h1 id="hbd" aria-label="Happy Birthday Adriana"></h1>
      <div class="flower-wrap" id="flower"></div>
    </section>
  </div>
 </div>
 <button id="replay" aria-label="Replay">↺</button>
</div>
<div id="near"></div>

<!-- ============ MUSIC ============ -->
<!-- put the song in this folder as oxygen.mp3 -->
<audio id="song" src="oxygen.mp3" loop preload="auto"></audio>
<button id="sound" aria-label="Mute music" hidden>🔊</button>
<div id="ytCard" hidden><div id="yt"></div></div>

<!-- ============ ENVELOPE + LETTER ============ -->
<div class="envelope" id="envelope" role="button" tabindex="0" aria-label="Open the letter">
  <div class="env-back"></div>
  <div class="env-paper"></div>
  <div class="env-front"></div>
  <div class="env-flap"></div>
  <div class="seal">R</div>
</div>

<div id="letter" role="dialog" aria-modal="true" aria-label="Letter">
  <div class="paper" id="paper">
    <div class="pressed" id="pressed"></div>
    <div id="letterText"></div>
    <button id="closeLetter" aria-label="Close letter">✕</button>
  </div>
</div>
<div id="messages" aria-live="polite"></div>

<canvas id="petals"></canvas>

<script>
  // ---------------- settings ----------------
  const SECRET_BIRTHDAY = "2008-12-17";      // 17 Dec 2008 -> 18 on 17 Dec 2026
  const DROP_MS = 13500;
  const PETAL_COLORS = ["#ff8a4c", "#ff7fa0", "#ffb38a", "#ffc6d3", "#ff5e3a", "#ffd36b"];
  const pick = a => a[Math.floor(Math.random() * a.length)];
  const rand = (a, b) => a + Math.random() * (b - a);

  // ---------------- the big orange flower (SVG) ----------------
  // Each ring is a layer of petals; outer rings are bigger + pinker, inner are smaller + golden.
  const RINGS = [
    { n: 16, len: 190, w: .34, rot: 0,   base: "#ff5e3a", tip: "#ff9fb4", d: 0    },
    { n: 15, len: 168, w: .34, rot: 12,  base: "#ff6338", tip: "#ffb29a", d: .25  },
    { n: 13, len: 140, w: .35, rot: 5,   base: "#ff7040", tip: "#ffc0a0", d: .5   },
    { n: 11, len: 108, w: .37, rot: 17,  base: "#ff7d45", tip: "#ffd0b0", d: .75  },
    { n: 9,  len: 76,  w: .40, rot: 8,   base: "#ff8c4c", tip: "#ffe1c4", d: 1.0  },
    { n: 7,  len: 48,  w: .45, rot: 25,  base: "#ff9a55", tip: "#fff0dc", d: 1.2  },
  ];

  function petalPath(len, w) {
    const W = len * w;
    return `M0,0 C${W},${-len * .18} ${W * 1.15},${-len * .72} 0,${-len}
            C${-W * 1.15},${-len * .72} ${-W},${-len * .18} 0,0 Z`;
  }

  function buildFlower() {
    let defs = "", rings = "";
    RINGS.forEach((r, i) => {
      defs += `<linearGradient id="g${i}" x1="0" y1="1" x2="0" y2="0">
                 <stop offset="0" stop-color="${r.base}"/>
                 <stop offset=".55" stop-color="${r.base}" stop-opacity=".92"/>
                 <stop offset="1" stop-color="${r.tip}"/>
               </linearGradient>`;
      let petals = "";
      for (let k = 0; k < r.n; k++) {
        const a = r.rot + (360 / r.n) * k;
        petals += `<g transform="rotate(${a})">
            <path d="${petalPath(r.len, r.w)}" fill="url(#g${i})" stroke="rgba(160,40,40,.18)" stroke-width="1"/>
            <path d="M0,${-r.len * .12} Q${r.len * .04},${-r.len * .5} 0,${-r.len * .85}"
                  stroke="rgba(255,255,255,.35)" stroke-width="1.6" fill="none"/>
          </g>`;
      }
      rings += `<g class="ring" style="--d:${r.d}s">${petals}</g>`;
    });
    let stamens = "";
    for (let k = 0; k < 34; k++) {
      const a = k * 137.5 * Math.PI / 180, rr = 6 + Math.sqrt(k) * 4.4;
      stamens += `<circle cx="${(Math.cos(a) * rr).toFixed(1)}" cy="${(Math.sin(a) * rr).toFixed(1)}"
                   r="${(3.4 - k * .05).toFixed(1)}" fill="${k % 3 ? "#ffb02e" : "#ff7a2e"}"/>`;
    }
    document.getElementById("flower").innerHTML = `
      <svg viewBox="-220 -220 440 440">
        <defs>
          ${defs}
          <radialGradient id="haloG"><stop offset="0" stop-color="#fff1c9" stop-opacity=".9"/>
            <stop offset="1" stop-color="#ffb38a" stop-opacity="0"/></radialGradient>
          <radialGradient id="coreG"><stop offset="0" stop-color="#fff3b0"/>
            <stop offset=".6" stop-color="#ffd36b"/><stop offset="1" stop-color="#ff9a3c"/></radialGradient>
        </defs>
        <circle class="halo" r="220" fill="url(#haloG)"/>
        <g class="flower-spin">
          ${rings}
          <g class="core"><circle r="34" fill="url(#coreG)"/>${stamens}</g>
        </g>
      </svg>`;
  }

  // ---------------- things you fall past ----------------
  function buildSky() {
    const world = document.getElementById("world");
    world.querySelectorAll(".orb, .spark, .streak, .cloud").forEach(n => n.remove());
    const add = (cls, css) => { const d = document.createElement("div"); d.className = cls; Object.assign(d.style, css); world.prepend(d); };
    for (let i = 0; i < 40; i++) {
      const s = rand(60, 220);
      add("orb", { width: `${s}px`, height: `${s}px`, left: `${rand(-5, 95)}%`, top: `${rand(2, 88)}%`, opacity: rand(.25, .7) });
    }
    for (let i = 0; i < 90; i++) {
      add("spark", { left: `${rand(2, 98)}%`, top: `${rand(1, 90)}%`, animationDelay: `${rand(0, 1.6)}s` });
    }
    for (let i = 0; i < 70; i++) {
      add("streak", { left: `${rand(0, 100)}%`, top: `${rand(5, 85)}%`, height: `${rand(60, 220)}px`, opacity: rand(.3, .8) });
    }
    for (let i = 0; i < 26; i++) {
      const w = rand(40, 80);
      add("cloud", { width: `${w}vw`, height: `${w * .35}vw`, left: `${rand(-35, 75)}%`, top: `${rand(3, 86)}%`, opacity: rand(.5, .9) });
    }
  }

  // ---------------- near-camera bokeh ----------------
  function buildNear() {
    const near = document.getElementById("near");
    near.innerHTML = "";
    near.classList.remove("calm");
    for (let i = 0; i < 14; i++) {
      const b = document.createElement("span");
      const s = rand(40, 140);
      b.className = "bokeh";
      Object.assign(b.style, {
        width: `${s}px`, height: `${s}px`, left: `${rand(-5, 95)}%`,
        background: `radial-gradient(circle, ${pick(PETAL_COLORS)}cc, transparent 70%)`,
        animationDuration: `${rand(1.1, 2.2)}s`, animationDelay: `${-rand(0, 2)}s`,
      });
      near.appendChild(b);
    }
  }

  // ---------------- messages that pass by while falling ----------------
  const MESSAGES = [
    { text: "Happy Birthday",            at: 0.5 },
    { text: "You are an amazing friend", at: 4.3 },
    { text: "Wish you the best",         at: 8.1 },
  ];
  const MESSAGE_LIFE = 2.7;
  const PHOTOS = [
    { src: "photos/photo1.jpg", at: 2.4,  tilt: -5, portrait: false },
    { src: "photos/photo2.jpg", at: 6.2,  tilt: 4,  portrait: true  },
    { src: "photos/photo3.jpg", at: 10.0, tilt: -3, portrait: false },
  ];
  const PHOTO_LIFE = 2.6;
  PHOTOS.forEach(p => { new Image().src = p.src; });      // preload so they're ready mid-fall

  function buildMessages() {
    const box = document.getElementById("messages");
    box.innerHTML = "";
    PHOTOS.forEach(p => {
      const card = document.createElement("figure");
      card.className = p.portrait ? "polaroid portrait" : "polaroid";
      card.style.setProperty("--at", `${p.at}s`);
      card.style.setProperty("--life", `${PHOTO_LIFE}s`);
      card.style.setProperty("--tilt", `${p.tilt}deg`);
      card.innerHTML = `<span class="tape"></span><img src="${p.src}" alt="">`;
      const img = card.querySelector("img");
      img.addEventListener("error", () => { img.src = `${p.src}?retry=${Date.now()}`; }, { once: true });
      box.appendChild(card);
    });
    MESSAGES.forEach(m => {
      const line = document.createElement("div");
      line.className = "msg";
      line.textContent = m.text;
      line.style.setProperty("--at", `${m.at}s`);
      line.style.setProperty("--life", `${MESSAGE_LIFE}s`);
      box.appendChild(line);
    });
  }

  function buildTitle() {
    const hbd = document.getElementById("hbd");
    hbd.innerHTML = "";
    let n = 0;
    "Happy Birthday Adriana".split(" ").forEach(word => {
      const w = document.createElement("span");
      w.className = word === "Adriana" ? "word name" : "word";
      for (const ch of word) {
        const s = document.createElement("span");
        s.textContent = ch;
        s.style.animationDelay = `${2.2 + n++ * .09}s`;
        w.appendChild(s);
      }
      hbd.append(w, " ");
    });
  }

  // ---------------- petals canvas ----------------
  const canvas = document.getElementById("petals");
  const ctx = canvas.getContext("2d");
  let petals = [];
  let mode = "idle";              // idle | falling (we're dropping, so petals rush up) | landed
  const resize = () => { canvas.width = innerWidth; canvas.height = innerHeight; };
  addEventListener("resize", resize); resize();

  function spawn(x, y, kind) {
    const a = Math.random() * Math.PI * 2, s = rand(3, 10);
    const base = { x, y, w: rand(6, 13), rot: rand(0, 6), spin: rand(-.07, .07), sway: rand(0, 6), color: pick(PETAL_COLORS) };
    if (kind === "burst") return { ...base, vx: Math.cos(a) * s, vy: Math.sin(a) * s - 3, g: .06, life: 220 };
    if (kind === "rush")  return { ...base, vx: rand(-.4, .4), vy: rand(-14, -7), g: 0, life: 200 };
    if (kind === "glow")  return { ...base, vx: rand(-.3, .3), vy: rand(-1.6, -.5), g: -0.001, life: rand(120, 260),
                                   w: rand(1.5, 3.5), color: pick(["#fff4d2", "#ffd36b", "#ffffff"]), glow: true };
    return { ...base, vx: rand(-.5, .5), vy: rand(.6, 1.6), g: .01, life: 1000 };
  }
  function frame() {
    ctx.clearRect(0, 0, canvas.width, canvas.height);
    if (mode === "falling" && petals.length < 90) petals.push(spawn(rand(0, canvas.width), canvas.height + 20, "rush"));
    if (mode !== "falling" && petals.length < 35 && Math.random() < .35) petals.push(spawn(rand(0, canvas.width), -20, "drift"));
    if (mode === "landed" && Math.random() < .5) {
      const fr = document.getElementById("flower").getBoundingClientRect();
      petals.push(spawn(fr.left + fr.width / 2 + rand(-fr.width * .3, fr.width * .3), fr.top + fr.height * .5, "glow"));
    }
    petals = petals
      .map(p => ({ ...p, x: p.x + p.vx + Math.sin(p.sway) * .7, y: p.y + p.vy,
                   vy: p.g ? Math.min(p.vy + p.g, 2.4) : p.vy, sway: p.sway + .03, rot: p.rot + p.spin, life: p.life - 1 }))
      .filter(p => p.life > 0 && p.y > -60 && p.y < canvas.height + 40);
    for (const p of petals) {
      if (p.glow) {
        ctx.save();
        ctx.globalAlpha = Math.min(1, p.life / 60) * (.6 + .4 * Math.sin(p.sway * 4));
        ctx.fillStyle = p.color; ctx.shadowColor = "#ffe8a8"; ctx.shadowBlur = 12;
        ctx.beginPath(); ctx.arc(p.x, p.y, p.w, 0, Math.PI * 2); ctx.fill();
        ctx.restore();
        continue;
      }
      const stretch = p.g === 0 ? 2.2 : 1;
      ctx.save(); ctx.translate(p.x, p.y); ctx.rotate(p.g === 0 ? Math.PI / 2 : p.rot);
      ctx.globalAlpha = Math.min(1, p.life / 50);
      ctx.fillStyle = p.color;
      ctx.beginPath(); ctx.ellipse(0, 0, p.w * stretch, p.w * .55, 0, 0, Math.PI * 2); ctx.fill();
      ctx.fillStyle = "rgba(255,255,255,.35)";
      ctx.beginPath(); ctx.ellipse(-p.w * .3, -p.w * .12, p.w * .4, p.w * .18, 0, 0, Math.PI * 2); ctx.fill();
      ctx.restore();
    }
    requestAnimationFrame(frame);
  }
  frame();
  const burst = (x, y, n) => { for (let i = 0; i < n; i++) petals.push(spawn(x, y, "burst")); };

  // ---------------- lock logic ----------------
  const lockScreen = document.getElementById("lockScreen");
  const lock = document.getElementById("lock");
  const input = document.getElementById("bday");

  lock.addEventListener("submit", e => {
    e.preventDefault();
    if (input.value !== SECRET_BIRTHDAY) {
      lock.classList.remove("wrong"); void lock.offsetWidth; lock.classList.add("wrong");
      return;
    }
    lock.classList.remove("wrong");
    lock.classList.add("open");
    const r = lock.getBoundingClientRect();
    burst(r.left + r.width / 2, r.top + 60, 90);
    setTimeout(() => lock.classList.add("falling"), 300);
    lockScreen.classList.add("gone");
    setTimeout(startDrop, 1300);
  });

  // ---------------- the drop ----------------
  const drop = document.getElementById("drop");
  const world = document.getElementById("world");

  function startDrop() {
    lockScreen.hidden = true;
    drop.hidden = false;
    buildSky(); buildFlower(); buildTitle(); buildNear(); buildMessages();
    drop.classList.remove("landed");
    drop.classList.add("falling");
    world.style.transition = "none";
    world.style.transform = "translateY(0)";
    void world.offsetWidth;
    world.style.transition = "";
    mode = "falling";
    requestAnimationFrame(() => { world.style.transform = "translateY(-900vh)"; });
    setTimeout(() => { mode = "landed"; document.getElementById("near").classList.add("calm"); }, DROP_MS - 1400);
    setTimeout(() => { drop.classList.remove("falling"); drop.classList.add("landed"); }, DROP_MS - 900);
    setTimeout(() => burst(innerWidth / 2, innerHeight * .8, 120), DROP_MS + 1600);
  }

  document.getElementById("replay").addEventListener("click", () => { hideEnvelope(); startDrop(); });

  // ---------------- music ----------------
  // Uses oxygen.mp3 if it's in the folder, otherwise streams the official video from YouTube.
  const song = document.getElementById("song");
  const soundBtn = document.getElementById("sound");
  const ytCard = document.getElementById("ytCard");
  const SONG_VOLUME = 0.8;
  const YT_VIDEO_ID = "zxXN2IoNvuI";          // Johnny Huynh - OXYGEN (Official Video)
  const FADE_STEP_MS = 100;
  let ytPlayer = null, ytReady = false, source = null, muted = false;

  // load the YouTube player in the background so it's ready the moment she unlocks
  window.onYouTubeIframeAPIReady = () => {
    ytPlayer = new YT.Player("yt", {
      videoId: YT_VIDEO_ID,
      playerVars: { controls: 0, playsinline: 1, loop: 1, playlist: YT_VIDEO_ID, rel: 0, disablekb: 1 },
      events: {
        onReady: () => { ytReady = true; },
        onError: e => console.warn("YouTube player error", e.data),
      },
    });
  };
  const ytScript = document.createElement("script");
  ytScript.src = "https://www.youtube.com/iframe_api";
  document.head.appendChild(ytScript);

  function fadeIn(setVolume, max) {
    let v = 0;
    const id = setInterval(() => { v = Math.min(max, v + max / 20); setVolume(v); if (v >= max) clearInterval(id); }, FADE_STEP_MS);
  }

  function startMusic() {
    if (source) return;
    const mp3Missing = song.error || song.networkState === HTMLMediaElement.NETWORK_NO_SOURCE;
    if (!mp3Missing) {
      source = "mp3";
      song.volume = 0;
      song.play().then(() => { soundBtn.hidden = false; fadeIn(v => { song.volume = v; }, SONG_VOLUME); })
                 .catch(() => { source = null; startYouTube(); });
      return;
    }
    startYouTube();
  }

  function startYouTube() {
    if (!ytReady) { console.warn("YouTube not ready (offline?) — continuing without music"); return; }
    source = "youtube";
    ytPlayer.setVolume(0);
    ytPlayer.playVideo();                       // called inside the unlock click, so browsers allow sound
    ytCard.hidden = false;
    soundBtn.hidden = false;
    fadeIn(v => ytPlayer.setVolume(v * 100), SONG_VOLUME);
  }

  soundBtn.addEventListener("click", () => {
    muted = !muted;
    if (source === "mp3") song.muted = muted;
    if (source === "youtube") muted ? ytPlayer.mute() : ytPlayer.unMute();
    soundBtn.textContent = muted ? "🔇" : "🔊";
    soundBtn.setAttribute("aria-label", muted ? "Play music" : "Mute music");
  });
  lock.addEventListener("submit", () => { if (input.value === SECRET_BIRTHDAY) startMusic(); });

  // ---------------- envelope + letter ----------------
  const LETTER = [
    "Happy 18th Adriana,",
    "",
    "You mean a lot to me. I wish you the best in the future, and I'll always be happy to help.",
    "",
    "Hope you enjoyed the gift.",
    "",
    "Much love,",
  ].join("\n");
  const SIGNATURE = "your friend Riccardo";
  const ENVELOPE_AFTER_LANDING_MS = 4800;
  const TYPE_MS = 38;

  const envelope = document.getElementById("envelope");
  const letter = document.getElementById("letter");
  const letterText = document.getElementById("letterText");
  let typing = null;

  function showEnvelope() { envelope.classList.remove("opened"); envelope.classList.add("show"); }
  function hideEnvelope() { envelope.classList.remove("show", "opened"); }

  function renderLetter(count) {
    const body = LETTER.slice(0, count);
    const signed = Math.max(0, count - LETTER.length);
    letterText.textContent = body;
    if (signed > 0) {
      const s = document.createElement("span");
      s.className = "sign";
      s.textContent = "\n" + SIGNATURE.slice(0, signed);
      letterText.appendChild(s);
    }
    if (count < LETTER.length + SIGNATURE.length) {
      const caret = document.createElement("span");
      caret.className = "caret";
      letterText.appendChild(caret);
    }
  }

  function typeLetter() {
    const total = LETTER.length + SIGNATURE.length;
    let i = 0;
    clearTimeout(typing);
    letterText.style.minHeight = "";
    renderLetter(total);                                   // measure the finished letter first
    letterText.style.minHeight = `${letterText.offsetHeight}px`;
    const step = () => {
      renderLetter(++i);
      if (i >= total) return;
      const ch = (LETTER + SIGNATURE)[i - 1];
      typing = setTimeout(step, ".,".includes(ch) ? TYPE_MS * 9 : ch === "\n" ? TYPE_MS * 6 : TYPE_MS);
    };
    renderLetter(0);
    typing = setTimeout(step, 900);
  }

  function openLetter() {
    if (envelope.classList.contains("opened")) { letter.classList.add("open"); return; }
    envelope.classList.add("opened");
    const r = envelope.getBoundingClientRect();
    burst(r.left + r.width / 2, r.top + r.height * .6, 70);
    document.getElementById("pressed").innerHTML = document.getElementById("flower").innerHTML;
    setTimeout(() => { letter.classList.add("open"); typeLetter(); }, 1100);
  }
  envelope.addEventListener("click", openLetter);
  envelope.addEventListener("keydown", e => { if (e.key === "Enter" || e.key === " ") { e.preventDefault(); openLetter(); } });

  // tap the paper to finish typing instantly
  document.getElementById("paper").addEventListener("click", e => {
    if (e.target.id === "closeLetter") return;
    clearTimeout(typing);
    renderLetter(LETTER.length + SIGNATURE.length);
  });
  document.getElementById("closeLetter").addEventListener("click", () => letter.classList.remove("open"));

  // envelope arrives a few seconds after we land
  const _startDrop = startDrop;
  startDrop = function () {
    hideEnvelope();
    _startDrop();
    setTimeout(showEnvelope, DROP_MS + ENVELOPE_AFTER_LANDING_MS);
  };
</script>
</body>
</html>



Python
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
