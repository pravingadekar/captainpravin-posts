# Masterclass design brief (user, 5 Dec 2026)

User: "masterclass ke liye ye design flow karo ... long video pe focus kar ... bg sound toh same use karte ho, wo nahi chahiye, mast pro design chahiye." Will reopen a session on 6 Dec 2026 morning to make it; if OK, then try After Effects too.

Reference: Nova FX Trader IG reel https://www.instagram.com/reel/DfoysgOB1pC/ ("DAY 7: How to open a chart on TradingView", 76 s, 9:16).
Use it only as STYLE inspiration. Never copy their clips, screen recordings, logo, name or text (YT_POLICY rule 2). Our brand tag: "CAPTAIN PRAVIN".

## Status
- 5 Dec: first sample `lesson01_sample/sample_lesson01.mp4` was made in the older dark-cinematic style (Nova YouTube long videos). The user now wants THIS reel's design instead. Keep the script/voice, redo the visuals.
- Course outline: `COURSE_PLAN.md` (42 lessons).
- 6 Dec: paper-design sample made: `lesson01_v2/sample_lesson01_v2.mp4` (27 s) with `tools/hf_masterclass_paper.py` (scene kinds hook / exchange / pair / roadmap) and new music from `tools/masterclass_music.py`. Superseded by v3.
- 6 Dec: combined-style sample `lesson01_v3/sample_lesson01_v3.mp4` (32 s): money scene (green, counter, cash stack) → paper phone scene → dark chart scene (arrows, callouts, info card) → red warning scene → notebook recap. Scene kinds money / exchange_paper / chart / warning / notebook in `tools/hf_masterclass_paper.py`. Waiting for the user's feedback before making the full lesson.

- 6 Dec: full Lesson 1 made: `lesson01/video.mp4` (~6:44, 7 parts) with `tools/hf_masterclass_full.py` (generic scene kinds, one HyperFrames project per part, joined with ffmpeg). Thumbnail `lesson01/thumb/`, upload text `lesson01/upload.md`.

## Ending of every lesson (user, 6 Dec 2026)
User: "last mein logo ko interesting dikha aur subscribe karne bolo ... aage bahut acche video aane wale hain, poora basic to advance, PRO level ... user ko engaged rakho".
Every lesson ends with: recap → next-lesson teaser → course journey (timeline of the 5 levels, "42 LESSONS · ZERO SE PRO") →
`subscribe` scene (channel card, cursor clicks SUBSCRIBE → SUBSCRIBED, bell rings, "AGLA LESSON MISS NAHI HOGA") → comment question.
Policy: never offer anything in return for subscribing, and never promise profit; "poori samajh" / "PRO level knowledge" is fine.

## Combined style (user, 6 Dec 2026: "sab ka combination bana, bas acha hona chahiye")
Three references mixed, one lesson uses all of them, scene by scene:
- IG reel DfoysgOB1pC → **paper scenes**: intros, explanations, section titles (cream paper, yellow torn strips, banner, green-key captions).
- YouTube Short JNxmjDDfVSk ("90% traders paisa kyun ganwate", Nova) → **money scenes**: dark green gradient, huge glowing green numbers that count up, cash-stack props, formula cards with a check icon; **warning scene**: deep red bg with a big ⚠ sign. (It also uses a 3D cartoon trader character; we skip that until we have a good image tool.)
- YouTube long video 0cqIxcQrjUY (Nova, 7 candlestick patterns) → **chart scenes**: dark navy chart panel, candles with red/green arrows and callout labels ("SELLERS NE NEECHE DHAKELA" type), a right-side info card with bullet rows; **recap**: lined notebook paper with ticked points ("POORI BAAT").
- After Effects: dropped on 6 Dec (not installed here, and the user won't run anything by hand: "AE sab tu karega toh kar, otherwise time waste mat kar"). `tools/ae_masterclass_lib.jsx` is a parked draft.

## Target format
Long video, 16:9 1920x1080, 8-12 min per lesson (sample first: ~30-40 s). Shorts can be cut from it later.

## Look (what the reel does, adapted to 16:9)
1. **Paper background:** off-white/cream paper texture (#f3efe6) with torn-paper edges. Bright yellow (#f7c51e) torn paper strips at corners, top and bottom, moving slightly (parallax).
2. **Second background:** dark green (#0f3d24 to #1f7a3f) with big blurred green "$" / brush shapes, used for screen/app demo scenes.
3. **3D props in the middle:** laptop / tablet / phone mockups showing a candlestick chart, a big black 3D "?" with a yellow outline, a big 3D "LESSON 1" / "DAY 1" number in black with a yellow extrusion. Props pop in with a bounce, a slight 3D tilt and a slow float.
4. **Caption style (main thing):** bold italic condensed UPPERCASE Hinglish (Roman script), white with a thick black outline, ONE key word on a bright green (#22c55e) highlight box with black text. 2-4 words at a time, at the bottom third, changing quickly with the voice. (Example idea: "CHART KHOLNA *NAHI* AATA".)
5. **Section title:** black bold italic text on a yellow brush-stroke banner at the top (e.g. "SEARCH ASSET").
6. **Diagrams:** a tablet frame with one big candle; yellow label tags (Open / Close / High / Low) with a small grey sub-label under each, joined to the candle by thin lines; each label slides in one by one.
7. **Brand tag:** small black pill bottom-right "CAPTAIN PRAVIN" with a green slash.
8. **Pace:** a cut or a punch-in zoom every 2-3 s. Whoosh / pop / swoosh SFX on each change. Paper rustle on torn-paper moves.

## Sound (user rule)
- Do NOT reuse the same background track. Every video gets its own new original music (vary tempo, key, instruments, mood: upbeat lo-fi, light corporate, soft hip-hop beat). Never copyrighted music.
- Keep a log in `masterclass/music_log.md` (which track or settings each video used) so none repeats.
- Voice: Sarvam `sunny_hi_reels` (bulbul:v4-flash, pace 1.1, temp 0.9), picked by the user on 6 Dec 2026 for the masterclass only (`tools/masterclass_assets.py` default). Comparison: `voice_test/voice_compare_sunny_vs_ratan.mp4`.

## Build plan for 6 Dec
1. Re-make the Lesson 1 sample (~30-40 s) in this design with HyperFrames (`tools/hf_masterclass.py`, new "paper" theme): paper bg + yellow torn strips, 3D laptop/? props, green-highlight Hinglish captions, yellow title banner, candle-label diagram, new music track.
2. Show the user. If OK: full Lesson 1 (8-12 min).
3. Then, as the user asked, try the same look in After Effects with an ExtendScript (.jsx) that builds the comp (layers, keyframes, text styles). The user runs it via File > Scripts > Run Script File.
