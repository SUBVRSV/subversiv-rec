# SUBVERSIV*REC. website, Quellen

Branch `main`: fertige Website (GitHub Pages). Branch `source`: alles, woraus sie gebaut wird.

## Bauen
1. Branch `source` nach `/home/claude/sv` auschecken, Branch `main` nach `/home/claude/subversiv-rec`.
2. Audio: `mkdir -p /home/claude/sv/audio && cp /home/claude/subversiv-rec/audio/*.mp3 /home/claude/sv/audio/`
3. `pip install pillow fonttools brotli`, Schriften Anton und Cousine liegen in `main/assets` (npm: @fontsource/anton, @fontsource/cousine in `npm/`).
4. `cd /home/claude/sv && python3 tools/emit.py s` baut nach `site/` und prueft Links.
5. `bash push.sh "Beschreibung"` veroeffentlicht beide Branches.

## Wo steht was
- `tools/data.py`: Releases, Kuenstler mit Discogs-ID, Videos, Bandcamp
- `tools/render.py`: alle Seiten und Texte (About, Impressum, Datenschutz, News-Auswahl, Galerien). `WIP=True` sperrt Suchmaschinen.
- `tools/style.css`, `tools/app.js`: Aussehen und Funktionen
- `tools/insta.py`: holt Bilder eigener Instagram-Posts
- `src/Daten`: Texte der alten WordPress-Seite, `src/Bilder`: alle Bilder (jedes Bild im Ordner erscheint automatisch in der passenden Galerie)

## Regeln
Look beibehalten (Schwarz, #c01616, Weiss, Anton + Cousine, grosse Typo als Block). Nichts verkaufen. Keine Live-Remixe. Bilder nicht beschneiden. Kuenstler korrekt zu Discogs verlinken, XNDL immer auf artist/xndl. GREIF ist ein eigenes Projekt. Mail-Eintraege (MX) der Domains nie aendern.

## Story´ism und Instagram
- Instagram´ism zeigt ALLE Posts von @xndl, kein Hashtag noetig: `python3 tools/insta_posts.py` holt neue dazu (oeffentlich sichtbar sind nur die letzten 6, also regelmaessig ausfuehren), dann bauen und pushen.
- Story´ism: nur eigene Storys mit mindestens einem Hashtag: #xndl #subversivrec #subversivrts #stoichproject. Nie fremde Reels.
- `python3 tools/insta_tags.py xndl` listet die neuesten oeffentlichen Posts und markiert Treffer. Storys sind nicht oeffentlich abrufbar, die schickt XNDL als Datei.
- Video als `ig/video/NAME.mp4` plus Standbild `NAME.jpg` ablegen und in `tools/render.py` oben in `IGV` eintragen (neueste zuerst).
- `BASE` in `tools/render.py` beim Domainumzug anpassen (Linkvorschau).

## Domain und Umzug (Dezember 2026)
- subvrsv.de zeigt per A-Eintraegen auf GitHub Pages (Projekt SUBVRSV.github.io, Datei CNAME). Dadurch liegt dieses Projekt automatisch unter https://subvrsv.de/subversiv-rec/.
- Startseite von subvrsv.de: `tools/klammer.html`, beim Bauen nach `root/` geschrieben, von dort nach SUBVRSV.github.io kopieren (CNAME dort nie loeschen).
- Mail: MX, SPF, DKIM, DMARC und autodiscover bei IONOS nie anfassen. `tools/mailcheck.sh` zeigt den aktuellen Stand.
- Alte Seite subversiv-rec.offbeaters.de: Regeln fuer die Umleitung liegen in `tools/htaccess-alt.txt`.
- `tools/links.py` (Instagram, Bandcamp, YouTube je Kuenstler ueber Wikidata und MusicBrainz) und `tools/ytnew.py` (neuestes Video) bei Bedarf neu laufen lassen.


## Dachseite subvrsv.de
`tools/klammer.html` ist die Vorlage, `emit.py` baut daraus `root/`. Das Vogel-Video liegt als `birds-web.mp4` + `birds.jpg` (Schleife ohne Sprung, Schwarz angeglichen, ohne Ton). `root/` in das Repo SUBVRSV.github.io kopieren, dort CNAME und die Google-Datei nie loeschen.

## xndl.de
Eigenstaendige Seite, Repo SUBVRSV/xndl.de. Texte und Links stehen oben in `tools/xndl.py`, `python3 tools/xndl.py` baut `xndl/index.html`. Danach den Inhalt von `xndl/` ins Repo kopieren.
