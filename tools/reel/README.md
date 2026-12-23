Ein Master für alles: MASTER.md (cutbase.py, cutfast.py, mixrap.py, runfast.sh; Relaunch: cutweb.py, film2.js, runweb.sh). Film noir (noir.py) ist verworfen, nicht mehr verwenden. Darunter die erste Fassung vom 22.12.2026.

# Reel-Stil (Dezember 2026, von XNDL abgenommen: "genau so")
Hochkant 1080x1920, 30 fps, unter 60 s, harte Schnitte auf Kick und Snare der eigenen Musik.
- Schwarz, #c01616, Knochenweiss. Anton gross, Zeilen auf volle Breite, Woerter gestapelt.
- Dreck: angefressene Fotokopie-Schrift, Korn, Kratzer, Staub, Falten, Halbton-Raster, gerissene Papierkanten, verrutschter Rotdruck und zerrissene Streifen auf dem Schnitt.
- Klebezettel mit Adresse oder Zahl, leicht schief. Echte Seitenaufnahmen, die auf den Beat springen, dort weniger Dreck, damit man sie lesen kann.
- Kurze schwarze Pause vor dem zweiten Drop. Ende: Voegel, Adressen, Musiknennung.
- "UAR begins": 75 bpm (die Datei hiess zuerst falsch "beast_from_the_east_88bpm"), Drops bei 45,36 s und 71,1 s.
Ablauf: srv.py starten, `node film.js` filmt die Seiten, `python3 cut.py 0 1728 out.mp4` rendert, davor 6 Bilder leeres Papier aus `pre.py`, Ton mit ffmpeg dazu (Start 38,76 s, also 0,2 s vor der ersten Kick, 0,12 s einblenden; nie in den Anschlag schneiden). Pfade zeigen auf /home/claude/clip.
