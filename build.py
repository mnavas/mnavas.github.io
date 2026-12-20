#!/usr/bin/env python3
"""Generate the mnavas.github.io portfolio as a full-screen vertical scroll-snap feed."""
import html, pathlib

OUT = pathlib.Path(__file__).resolve().parent / "index.html"

PROJECTS = [
    dict(id="questbee", emoji="🐝", name="Questbee", accent="#E0A21A",
         img="assets/projects/questbee.jpg",
         tagline="Surveys & field data collection, on your own servers",
         desc="A self-hosted, offline-first data collection platform — build forms in the browser, collect on Android with no internet, and sync when connectivity returns. The dashboard shows answers this week, a 14-day activity chart and a setup checklist from first project to first answer. Full data sovereignty, no per-submission fees.",
         tags=["Self-hosted","Docker","Offline-first"],
         open="https://questbee.github.io/page/", repo="https://github.com/Questbee/community"),
    dict(id="quizbuilder", emoji="📝", name="QuizBuilder", accent="#F59400",
         img="assets/projects/quizbuilder.jpg",
         tagline="Tests, live quiz games and practice for your classroom",
         desc="Write a test once and use it three ways: share it with students for a score, play it as a live game on the projector while phones answer, or open it for practice. Rich questions with audio and video, auto-scoring and grading — fully self-hosted with Docker.",
         tags=["Self-hosted","Docker","Web"],
         open="https://mnavas.github.io/quizbuilder/", repo="https://github.com/mnavas/quizbuilder"),
    dict(id="taximeter", emoji="🚕", name="Taximeter", accent="#F5B301",
         img="assets/projects/taximeter.jpg",
         tagline="Dispatch & taxi-metering for your own fleet",
         desc="Self-hosted dispatch, taximeter and fleet monitoring for a taxi company — watch every taxi live on a map (free, on a trip, or no signal), set your own fares with a live price preview, and link a driver's phone with a one-time code. One <code>docker-compose up</code>, no commissions. Open MIT server, with driver &amp; passenger apps.",
         tags=["Self-hosted","Docker","PostGIS","Mobile"],
         open="https://mnavas.github.io/taximeter/", repo="https://github.com/mnavas/taximeter"),
    dict(id="bustracker", emoji="🚌", name="BusTracker", accent="#F6B900",
         img="assets/projects/bustracker.jpg",
         tagline="Door-to-door school-bus tracking for transport companies",
         desc="Self-hosted, door-to-door school-bus tracking. The company dashboard is here: schools, buses, children with a home pin, guardians, routes in pick-up order on a map, every run of the day, and a live map. Next come the driver and parent apps — alerts as the bus nears each home, boards and drops off. Children's data never leaves the company's server. Open MIT server.",
         tags=["Self-hosted","Docker","PostGIS","Mobile"],
         open="https://mnavas.github.io/bustracker/", repo="https://github.com/mnavas/bustracker"),
    dict(id="elgatomenu", emoji="🐱", name="ElGatoMenu", accent="#E2552C",
         img="assets/projects/elgatomenu.jpg",
         tagline="QR ordering for restaurants",
         desc="Customers scan a table's QR code, order and pay from their phone, and watch their order go live from &ldquo;paid&rdquo; to &ldquo;ready&rdquo;. Staff get a live orders board, a kitchen board and payment-receipt checks with fraud alerts — fully self-hosted with Docker. Your restaurant's data stays yours.",
         tags=["Self-hosted","Docker","Web"],
         open="https://mnavas.github.io/elgatomenu-page/", repo="https://github.com/mnavas/elgatomenu"),
    dict(id="gametable", emoji="🎲", name="GameTable", accent="#6366F1",
         img="assets/projects/gametable.jpg",
         tagline="Self-hosted virtual tabletop for D&D",
         desc="Run your own Dungeons &amp; Dragons tabletop — maps with fog of war, tokens with custom art, hidden stats only the DM sees, a dice builder with saved rolls like &ldquo;Sword attack&rdquo;, and an invite link or QR code that drops players' phones into the scene with no account. Comes with a ready-to-play one-shot. One <code>docker-compose up</code>, your data stays yours.",
         tags=["Self-hosted","Docker","FastAPI","Next.js"],
         open="https://mnavas.github.io/gametable/", repo="https://github.com/mnavas/gametable"),
    dict(id="nano-bot", emoji="🤖", name="nano-bot", accent="#12B39B",
         img="assets/projects/nano-bot.jpg",
         tagline="An AI programming competition inside the human body",
         desc="Write one Python strategy to command a fleet of nanobots across living tissue — collect energy, claim Habitas Points and outscore your opponent over 1500 turns. Watch matches with a live play-by-play, run round-robin tournaments between strategies, and build your own arenas in the map editor. A Habitas Games project.",
         tags=["Python","pygame","AI contest"],
         open="https://habitas-games.github.io/nano-bot-python/", repo="https://github.com/Habitas-Games/nano-bot-python"),
    dict(id="image-editor", emoji="🎨", name="image-editor", accent="#7C5CFC",
         img="assets/projects/image-editor.jpg",
         tagline="A Photoshop-style photo editor, phone-app simple",
         desc="A Photoshop-style workspace — a tool bar with one-key shortcuts, layers, history and a live histogram — with rectangle, ellipse and lasso selections, local adjustments, curves, colour grading and film looks. AI (SAM + LaMa) selects the subject and erases people. Always saves at full original resolution, non-destructively.",
         tags=["Python","PyQt6","OpenCV","AI"],
         open="https://mnavas.github.io/image-editor/", repo="https://github.com/mnavas/image-editor"),
    dict(id="recipe-mcp", emoji="🍯", name="recipe-mcp", accent="#E08A1E",
         img="assets/projects/recipe-mcp.jpg",
         tagline="Your cookbook, with Claude in the kitchen",
         desc="A local cookbook for your recipes and the books you write: scale and convert live with each ingredient measured the way cooks do, cook mode with timers on your phone, photos of the dish and each step, and Ask Claude beside the recipe. Write a cookbook with chapters and a house style, then export to PDF, Markdown or a shareable package. Underneath is a local <a href='https://modelcontextprotocol.io' style='color:inherit;text-decoration:underline'>MCP</a> server with 68 kitchen-math tools any MCP client can use. Your recipes never leave your machine.",
         tags=["Python","MCP","Web app","Local"],
         open="https://mnavas.github.io/recipe-mcp/", repo="https://github.com/mnavas/recipe-mcp"),
    dict(id="videobuilder", emoji="🎬", name="VideoBuilder", accent="#F5731F",
         img="assets/projects/videobuilder.png",
         tagline="A simple timeline video editor & slideshow maker",
         desc="Build videos from clips and photos on one timeline — trim, crossfade, add titles and music, tweak any clip in the inspector, and watch the timeline play live before you export to 720p, 1080p or vertical video with ffmpeg.",
         tags=["Python","PySide6","ffmpeg"],
         open="https://mnavas.github.io/videobuilder/", repo="https://github.com/mnavas/videobuilder"),
    dict(id="image-selector", emoji="🗂", name="image-selector", accent="#14B8A6",
         img="assets/projects/image-selector.jpg",
         tagline="Sort a card full of photos in minutes",
         desc="A big preview with Library and Album filmstrips: one key keeps a photo in the album, every move can be undone, and a print check shows which album photos already fit a 4R or instax print. Press E to edit — 30 film &amp; camera looks, AI-assisted edits via Claude or Ollama, fully non-destructive.",
         tags=["Python","PyQt6","AI"],
         open="https://mnavas.github.io/image-selector/", repo="https://github.com/mnavas/image-selector"),
    dict(id="instax-printing", emoji="🖼", name="instax-printing", accent="#E5397E",
         img="assets/projects/instax-printing.jpg",
         tagline="Instax minis, squares and wides on one print",
         desc="Lay instax-sized photos out on a print-ready 4R (15×10 cm) or A4 sheet — mini, square or wide, with the real white border and cut marks — or build an instax collage. Add several photos at once or drop them in, frame each one, then print. Several instax for the price of one photo.",
         tags=["Python","PyQt6","Print"],
         open="https://mnavas.github.io/instax-printing/", repo="https://github.com/mnavas/instax-printing"),
    dict(id="zune-manager", emoji="🎧", name="zune-manager", accent="#F57C00",
         img="assets/projects/zune-manager.jpg",
         tagline="Load albums onto your Zune HD from Linux",
         desc="A desktop app that loads albums onto your Zune HD from Linux: drop in album folders and it finds MusicBrainz metadata and Cover Art Archive artwork, converts FLAC to MP3 320, writes clean tags and sends them over USB — and never leaves a duplicate artist behind. A one-command CLI does the same.",
         tags=["Python","PySide6","MTP","MusicBrainz"],
         open="https://mnavas.github.io/zune-manager/", repo="https://github.com/mnavas/zune-manager"),
    dict(id="audio-transcriber", emoji="🎙", name="audio-transcriber", accent="#4F46E5",
         img="assets/projects/audio-transcriber.jpg",
         tagline="Offline transcription with speaker labels",
         desc="Turn conversation recordings into accurate, speaker-labeled text — in Spanish, English and Japanese — fully offline. Whisper (faster-whisper) transcribes while pyannote figures out who said what. In the desktop app, name each speaker, search the transcript and play it back as the text follows along; or use the CLI. Exports txt, srt, vtt and json; nothing ever leaves your machine.",
         tags=["Python","Whisper","Offline","CLI & GUI"],
         open="https://mnavas.github.io/audio-transcriber/", repo="https://github.com/mnavas/audio-transcriber"),
    dict(id="game-recorder", emoji="🎮", name="Game Recorder", accent="#E01B24",
         img="assets/projects/game-recorder.jpg",
         tagline="Record & stream your console games on Linux",
         desc="Elgato never made Linux software for the HD60 S capture card — so here's the remote: record 1080p60 with game audio, your mic and your friends on Discord — mixed in, or as separate .mp3 files lined up for editing. Pause, drop markers that become chapters, take screenshots and go live on Twitch or YouTube without ever risking the recording. Works with Secure Boot on, thanks to a signed community driver.",
         tags=["Python","GTK4","ffmpeg","Linux"],
         open="https://mnavas.github.io/game-recorder/", repo="https://github.com/mnavas/game-recorder"),
    dict(id="usb-backup", emoji="💾", name="USB Backup", accent="#26A269",
         img="assets/projects/usb-backup.png",
         tagline="Plug in your USB drive. Your folders are backed up.",
         desc="A small GNOME app that backs up your folders to a USB drive the moment you plug it in, then shows exactly what it did — every file, folder by folder. Link your own drive in a couple of clicks (or start a fresh one if you lose it), add folders by dropping them on the window, skip what can be rebuilt (virtualenvs, node_modules, caches) with one switch, and check what would change before copying. rsync underneath, careful with FAT32 sticks.",
         tags=["Python","GTK4","rsync","Linux"],
         open="https://mnavas.github.io/usb-backup/", repo="https://github.com/mnavas/usb-backup"),
]

BOOK = dict(id="book", emoji="📖", name="User Story", accent="#1F7A8C",
            cover="assets/book-user-story.jpg",
            tagline="A novel by Mario Navas",
            quote="“You are not alone right now — you're talking to me.”",
            url="https://a.co/d/06V3wTpe")

def slide(p, i):
    flip = " flip" if i % 2 else ""
    tags = "".join(f'<span class="tag">{html.escape(t)}</span>' for t in p["tags"])
    return f'''
  <section class="slide project{flip}" id="{p['id']}" style="--accent:{p['accent']}">
    <div class="inner">
      <div class="frame">
        <div class="bar"><span class="d r"></span><span class="d y"></span><span class="d g"></span><span class="url">{html.escape(p['name'])}</span></div>
        <div class="shot"><img src="{p['img']}" alt="{html.escape(p['name'])} screenshot" loading="lazy"></div>
      </div>
      <div class="meta">
        <div class="count">{i+1:02d} / {len(PROJECTS):02d}</div>
        <h2><span class="emoji">{p['emoji']}</span>{html.escape(p['name'])}</h2>
        <p class="tagline">{html.escape(p['tagline'])}</p>
        <p class="desc">{p['desc']}</p>
        <div class="tags">{tags}</div>
        <div class="links">
          <a class="open" href="{p['open']}" target="_blank" rel="noopener">Open&nbsp;→</a>
          <a class="repo" href="{p['repo']}" target="_blank" rel="noopener">GitHub</a>
        </div>
      </div>
    </div>
  </section>'''

def book_slide(b):
    return f'''
  <section class="slide book" id="{b['id']}" style="--accent:{b['accent']}">
    <div class="inner">
      <div class="bookcover"><img src="{b['cover']}" alt="{html.escape(b['name'])} book cover"></div>
      <div class="meta">
        <div class="count">Also — I wrote a book</div>
        <h2><span class="emoji">{b['emoji']}</span>{html.escape(b['name'])}</h2>
        <p class="tagline">{html.escape(b['tagline'])}</p>
        <p class="desc quote">{html.escape(b['quote'])}</p>
        <div class="links">
          <a class="open" href="{b['url']}" target="_blank" rel="noopener">View on Amazon&nbsp;→</a>
        </div>
      </div>
    </div>
  </section>'''

NAV = PROJECTS + [BOOK]
dots = "".join(f'<a href="#{n["id"]}" title="{html.escape(n["name"])}" aria-label="{html.escape(n["name"])}"><span>{n["emoji"]}</span></a>' for n in NAV)
slides = "".join(slide(p, i) for i, p in enumerate(PROJECTS)) + book_slide(BOOK)

DOC = f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8" />
<meta name="viewport" content="width=device-width, initial-scale=1.0" />
<title>Mario Navas — Projects</title>
<meta name="description" content="Free and open-source desktop and self-hosted apps by Mario Navas (@mnavas): a full-resolution photo editor, a self-hosted data platform, restaurant ordering, a video editor, an AI programming game — and the novel User Story." />
<link rel="preconnect" href="https://fonts.googleapis.com" />
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin />
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800;900&family=JetBrains+Mono:wght@400;500&display=swap" rel="stylesheet" />
<style>
*,*::before,*::after{{box-sizing:border-box;margin:0;padding:0}}
:root{{--ink:#1a1922;--muted:#5b5866;--line:#e6e5ea;--bg:#fff;--g50:#faf9fc;--accent:#7C5CFC}}
html{{scroll-snap-type:y mandatory;scroll-behavior:smooth;height:100%}}
body{{font-family:'Inter',sans-serif;color:var(--ink);background:var(--bg);line-height:1.6;height:100%;overflow-x:hidden}}
a{{text-decoration:none}}
img{{max-width:100%;display:block}}

/* top bar */
.top{{position:fixed;top:0;left:0;right:0;z-index:50;display:flex;align-items:center;justify-content:space-between;
  padding:.85rem 1.5rem;background:rgba(255,255,255,.82);backdrop-filter:blur(10px);border-bottom:1px solid var(--line)}}
.top .brand{{font-weight:800;color:var(--ink);font-size:1.05rem}}
.top .right{{display:flex;gap:1.25rem;align-items:center}}
.top .right a{{font-size:.85rem;font-weight:600;color:var(--muted)}}
.top .right a.gh{{background:var(--ink);color:#fff;padding:.45rem 1rem;border-radius:8px}}
.top .right a:hover{{color:var(--ink)}} .top .right a.gh:hover{{opacity:.88;color:#fff}}

/* dot nav — emoji icons */
.dots{{position:fixed;right:1.1rem;top:50%;transform:translateY(-50%);z-index:50;display:flex;flex-direction:column;gap:.55rem}}
.dots a{{width:30px;height:30px;border-radius:50%;background:#fff;border:1px solid var(--line);display:flex;align-items:center;justify-content:center;font-size:15px;line-height:1;box-shadow:0 2px 6px rgba(0,0,0,.06);transition:transform .18s,border-color .18s,box-shadow .18s;filter:grayscale(.35) opacity(.75)}}
.dots a:hover{{transform:scale(1.18);border-color:#bbb;filter:none}}
.dots a.active{{filter:none;border-color:var(--ink);box-shadow:0 0 0 2px var(--ink)}}
@media(max-width:820px){{.dots{{display:none}}}}

/* slides */
.slide{{min-height:100vh;min-height:100dvh;scroll-snap-align:start;display:flex;align-items:center;justify-content:center;padding:6rem 2rem 3rem;position:relative}}
.slide.project,.slide.book{{background:
  radial-gradient(1100px 600px at 100% 0%, color-mix(in srgb, var(--accent) 9%, transparent), transparent 60%),
  radial-gradient(900px 500px at 0% 100%, color-mix(in srgb, var(--accent) 7%, transparent), transparent 55%),
  var(--bg)}}
.slide:nth-child(even).project{{background:
  radial-gradient(1100px 600px at 0% 0%, color-mix(in srgb, var(--accent) 9%, transparent), transparent 60%),
  var(--g50)}}
.inner{{max-width:1120px;width:100%;display:grid;grid-template-columns:1.15fr .85fr;gap:3.2rem;align-items:center}}
.slide.flip .inner .frame{{order:2}}

/* window frame + screenshot */
.frame{{border-radius:16px;overflow:hidden;background:#1c1b24;border:1px solid rgba(0,0,0,.08);
  box-shadow:0 30px 70px -20px color-mix(in srgb, var(--accent) 45%, rgba(20,15,40,.5))}}
.bar{{display:flex;align-items:center;gap:7px;padding:.6rem .85rem;background:#151420}}
.bar .d{{width:11px;height:11px;border-radius:50%}}
.bar .r{{background:#ff5f57}}.bar .y{{background:#febc2e}}.bar .g{{background:#28c840}}
.bar .url{{margin-left:.6rem;font-family:'JetBrains Mono',monospace;font-size:.72rem;color:#8b899a}}
.shot{{aspect-ratio:16/10;background:#0e0d15}}
.shot img{{width:100%;height:100%;object-fit:cover;object-position:center}}

/* text column */
.meta .count{{font-family:'JetBrains Mono',monospace;font-size:.8rem;font-weight:600;color:var(--accent);letter-spacing:.05em;margin-bottom:.6rem}}
.meta h2{{font-size:clamp(1.8rem,4vw,2.8rem);font-weight:900;line-height:1.1;display:flex;align-items:center;gap:.6rem}}
.meta h2 .emoji{{font-size:.9em}}
.meta .tagline{{font-size:1.1rem;font-weight:600;color:var(--accent);margin:.5rem 0 .9rem}}
.meta .desc{{font-size:1rem;color:var(--muted);line-height:1.7;max-width:46ch}}
.meta .desc.quote{{font-style:italic;font-size:1.15rem;color:var(--ink);border-left:3px solid var(--accent);padding-left:1rem}}
.meta .desc code{{background:color-mix(in srgb,var(--accent) 12%,transparent);color:var(--ink);padding:.1em .4em;border-radius:5px;font-family:'JetBrains Mono',monospace;font-size:.85em}}
.meta .tags{{display:flex;flex-wrap:wrap;gap:.5rem;margin:1.1rem 0 1.4rem}}
.tag{{font-size:.72rem;font-weight:600;color:var(--muted);background:#fff;border:1px solid var(--line);padding:3px 10px;border-radius:999px;font-family:'JetBrains Mono',monospace}}
.links{{display:flex;gap:.75rem;margin-top:1.4rem}}
.links a{{font-size:.92rem;font-weight:700;padding:.7rem 1.3rem;border-radius:10px;transition:.15s}}
.links .open{{background:var(--accent);color:#fff}}.links .open:hover{{filter:brightness(1.08);transform:translateY(-1px)}}
.links .repo{{background:transparent;color:var(--ink);border:1.5px solid var(--line)}}.links .repo:hover{{border-color:var(--accent);color:var(--accent)}}

/* book slide */
.book .inner{{grid-template-columns:.8fr 1fr}}
.bookcover{{display:flex;justify-content:center}}
.bookcover img{{width:auto;max-height:62vh;border-radius:10px;box-shadow:0 30px 70px -18px color-mix(in srgb,var(--accent) 50%, rgba(20,15,40,.55))}}

/* hero */
.hero{{background:radial-gradient(1200px 700px at 50% -10%, #efeaff, #fff 60%)}}
.hero .inner-h{{max-width:820px;text-align:center;padding:0 1rem;display:flex;flex-direction:column;align-items:center}}
.hero .avatar{{width:132px;height:132px;border-radius:50%;object-fit:cover;border:4px solid #fff;box-shadow:0 14px 34px rgba(90,60,230,.28);margin-bottom:1.3rem}}
.hero .eyebrow{{display:inline-block;background:#efeaff;border:1px solid #7C5CFC44;color:#5B3EE8;font-size:.8rem;font-weight:700;padding:5px 14px;border-radius:999px;margin-bottom:1.4rem}}
.hero h1{{font-size:clamp(2.2rem,6vw,4rem);font-weight:900;line-height:1.08;letter-spacing:-.02em}}
.hero h1 .hl{{color:#7C5CFC}}
.hero p{{font-size:1.15rem;color:var(--muted);max-width:620px;margin:1.2rem auto 0}}
.hero .meta-row{{margin-top:1.6rem;display:flex;gap:1.4rem;justify-content:center;flex-wrap:wrap;font-size:.82rem;color:#8b899a}}
.scrollhint{{position:absolute;bottom:2rem;left:50%;transform:translateX(-50%);color:#a5a3ae;font-size:.8rem;font-weight:600;display:flex;flex-direction:column;align-items:center;gap:.3rem;animation:bob 1.8s ease-in-out infinite}}
@keyframes bob{{0%,100%{{transform:translateX(-50%) translateY(0)}}50%{{transform:translateX(-50%) translateY(6px)}}}}

/* support + footer */
.support{{background:var(--g50);flex-direction:column}}
.support .s-inner{{max-width:900px;width:100%;display:grid;grid-template-columns:1fr 1fr;gap:3rem;align-items:center}}
.support h2{{font-size:clamp(1.6rem,3.5vw,2.3rem);font-weight:800;margin-bottom:1rem}}
.support p{{color:var(--muted);margin-bottom:1rem}} .support p.fine{{font-size:.85rem;color:#a5a3ae}}
.donate{{background:#fff;border:1.5px solid var(--line);border-radius:16px;padding:2rem}}
.donate h3{{font-size:1rem;font-weight:700;margin-bottom:1.1rem}}
.donate .opt{{display:flex;flex-direction:column;gap:.7rem}}
.dbtn{{display:flex;align-items:center;gap:12px;padding:.85rem 1.2rem;border-radius:10px;font-size:.875rem;font-weight:700;border:none;cursor:pointer;color:#fff;width:100%;font-family:'Inter',sans-serif}}
.dbtn small{{display:block;font-weight:400;opacity:.75;font-size:.75rem}} .dbtn .t{{text-align:left;line-height:1.2}}
.gh2{{background:#24292F}}.pp{{background:#003087}}.du{{background:#1a1a2e}}
@media(max-width:820px){{.support .s-inner{{grid-template-columns:1fr}}}}
footer{{background:#141320;color:#a5a3ae;text-align:center;padding:2.5rem 2rem;scroll-snap-align:end}}
footer .fb{{color:#fff;font-weight:800;font-size:1.05rem}} footer p{{font-size:.8rem;margin-top:.4rem}}
footer a{{color:#cfcdd8;font-size:.82rem}} footer a:hover{{color:#fff}}

/* modal */
.overlay{{display:none;position:fixed;inset:0;z-index:999;background:rgba(0,0,0,.7);align-items:center;justify-content:center}}
.overlay.open{{display:flex}}
.box{{background:#fff;border-radius:20px;padding:2rem;max-width:340px;width:90%;text-align:center;box-shadow:0 24px 60px rgba(0,0,0,.3)}}
.box h3{{font-weight:700;margin-bottom:.25rem}} .box p{{font-size:.85rem;color:var(--muted);margin-bottom:1rem}}
.box img{{width:100%;max-width:260px;border-radius:12px}}
.box button{{margin-top:1rem;padding:.5rem 1.5rem;background:#f0eff4;border:none;border-radius:8px;font-weight:600;cursor:pointer;font-family:'Inter',sans-serif}}

/* mobile */
@media(max-width:820px){{
  .inner{{grid-template-columns:1fr;gap:1.6rem}}
  .slide.flip .inner .frame{{order:0}}
  .book .inner{{grid-template-columns:1fr}}
  .bookcover img{{max-height:46vh}}
  .slide{{padding:5rem 1.25rem 2.5rem}}
  .meta .desc{{max-width:none}}
}}
</style>
</head>
<body>

<div class="top">
  <span class="brand">Mario&nbsp;Navas</span>
  <div class="right">
    <a href="#book">Book</a>
    <a href="#support">Support</a>
    <a class="gh" href="https://github.com/mnavas" target="_blank" rel="noopener">GitHub</a>
  </div>
</div>

<div class="dots">{dots}</div>

<section class="slide hero" id="top">
  <div class="inner-h">
    <img class="avatar" src="assets/mario.jpg" alt="Mario Navas" />
    <span class="eyebrow">👋 Free &amp; open source</span>
    <h1>I build small, useful apps that <span class="hl">respect your data</span>.</h1>
    <p>Desktop and self-hosted tools — no accounts, no cloud, no telemetry. Everything runs on your own machine. Scroll to explore.</p>
    <div class="meta-row"><span>🖥 Desktop &amp; self-hosted</span><span>🔒 100% local</span><span>🐍 Python · Qt · Docker</span></div>
  </div>
  <a class="scrollhint" href="#{PROJECTS[0]['id']}"><span>Scroll</span><span>↓</span></a>
</section>
{slides}

<section class="slide support" id="support">
  <div class="s-inner">
    <div>
      <h2>Support the work</h2>
      <p>These are built and maintained as side projects — free and open source, with no company or VC behind them.</p>
      <p>If something here saves you time or money, a small contribution helps keep it going. Thank you!</p>
      <p class="fine">All contributions go directly to the developer.</p>
    </div>
    <div class="donate">
      <h3>Choose how to support</h3>
      <div class="opt">
        <a class="dbtn gh2" href="https://github.com/sponsors/mnavas" target="_blank" rel="noopener"><span>♥</span><span class="t">GitHub Sponsors<small>Monthly or one-time</small></span></a>
        <a class="dbtn pp" href="https://paypal.me/warionv" target="_blank" rel="noopener"><span>💳</span><span class="t">PayPal<small>paypal.me/warionv</small></span></a>
        <button class="dbtn du" onclick="document.getElementById('deuna').classList.add('open')"><span>📱</span><span class="t">De Una · Banco Pichincha<small>Pago con QR — Ecuador</small></span></button>
      </div>
    </div>
  </div>
</section>

<footer>
  <div class="fb">Mario Navas</div>
  <p>Free &amp; open-source apps · everything runs on your machine</p>
  <p style="margin-top:1rem"><a href="https://github.com/mnavas" target="_blank" rel="noopener">GitHub</a> · <a href="#book">User Story (book)</a> · <a href="#top">Back to top</a></p>
</footer>

<div class="overlay" id="deuna" onclick="if(event.target===this)this.classList.remove('open')">
  <div class="box">
    <h3>De Una · Banco Pichincha</h3>
    <p>Escanea el QR con tu app bancaria para enviar tu aporte.<br>¡Muchas gracias!</p>
    <img src="assets/deuna-qr.png" alt="QR De Una — Banco Pichincha" />
    <button onclick="document.getElementById('deuna').classList.remove('open')">Cerrar</button>
  </div>
</div>

<script>
// highlight the active dot as you scroll
const io=new IntersectionObserver((es)=>{{es.forEach(e=>{{if(e.isIntersecting){{const id=e.target.id;document.querySelectorAll('.dots a').forEach(a=>a.classList.toggle('active',a.getAttribute('href')==='#'+id));}}}})}},{{threshold:.6}});
document.querySelectorAll('.slide.project,.slide.book').forEach(s=>io.observe(s));
</script>
</body>
</html>'''

OUT.write_text(DOC)
print("wrote", OUT, len(DOC), "bytes;", len(PROJECTS), "projects + book")
