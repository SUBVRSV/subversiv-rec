# Übergabe Offbeaters / SUBVRSV (Stand 24.12.2026)

Für einen neuen Chat: Diese Datei zuerst lesen. Thomas (XNDL) will kurze, direkte Antworten auf Deutsch.

## Seiten und Adressen
| Adresse | Projekt bei GitHub (Konto SUBVRSV) |
|---|---|
| subvrsv.de (Dach) | subvrsv.github.io |
| subvrsv.de/subversiv-rec/ (Label-Archiv) | subversiv-rec, Branch main |
| xndl.de und xndl.de/press/ | xndl.de |
| subversiv-rec.offbeaters.de (Umleitung, jede alte Seite einzeln) | subversiv-rec-alt |
| offbeaters.de, offbeaters.com (Umleitung auf subvrsv.de) | offbeaters.de, offbeaters.com |

Bei IONOS leiten außerdem um: xndl.offbeaters.com auf xndl.de, subversiv-rec.offbeaters.com und subversiv-records.offbeaters.com auf das Archiv, stoich.offbeaters.com auf das STOICH-Profil.

## Quellen
Alles Bearbeitbare liegt in **subversiv-rec, Branch `source`**: Texte und Bilder (`src/`), Bauskripte (`tools/`), Instagram-Bestand (`ig/`), Dachseite (`root/`), Reels (`tools/reel/`, dort MASTER.md und README.md).
- Arbeitsordner heißt in den Skripten `/home/claude/sv`: Branch `source` dorthin kopieren. Dazu die Schritte „Arbeitsordner anlegen“ aus `.github/workflows/instagram.yml` übernehmen (Audio, Assets, Schriften aus main).
- Archiv bauen: `python3 tools/emit.py s`, am Ende muss „broken 0“ stehen. Veröffentlichen: `bash push.sh "Text"`.
- `push.sh` bricht ab, wenn ein anderer Chat inzwischen etwas veröffentlicht hat. Dann zuerst den Stand vom Branch `source` holen und `.stand` auf dessen Commit setzen.
- xndl.de: `tools/xndl.py`. Alte Adressen: `tools/alt.py`. offbeaters: `tools/offb.py`.
- Nie löschen: CNAME-Dateien und die google...html der Dachseite.

## Läuft von allein
- GitHub „Instagram abends“: holt täglich neue Posts und baut die Seite.
- GitHub „Backup woechentlich“ und ein Google-Skript „SUBVRSV Backup“: wöchentliches Backup nach Drive, GREIF inklusive (GREIF nur lesen, nie ändern).

## Feste Regeln
- **Mails dürfen nie ausfallen.** Bei IONOS nie MX, SPF, DKIM, DMARC oder autodiscover anfassen. Vor und nach DNS-Arbeiten vergleichen (`tools/mailcheck.sh`).
- Look: Schwarz, #c01616, Knochenweiß, Anton und Cousine, „wall of text“, dreckig, aber fein. Kein grelles Rot. Bilder nicht beschneiden.
- Nur Archiv, nichts verkaufen. Keine Live-Remixe, nichts von Fremden, kein Facebook, kein Nike-Logo.
- Schreibweise SUBVRSV*RTS. Produzent bei STOICH, RUSHYA, GUNPORN; Head of bei SUBVERSIV*REC., SUBVRSV*RTS, GREIF. Die gehörnte Figur heißt Goat.
- Seiten und Reels auf Englisch. Fertige Dateien immer auch in Drive (SUBVRSV, Unterordner Video, Presskit, Releases).
- Reels: ein Stil für alle (MASTER.md), viele echte Aufnahmen, wenig Artworks, keine doppelten Szenen zwischen den Videos.

## Fertige Reels (Dezember 2026)
STOICH New Tracks, Relaunch Reel REAL PEOPLE, OTM Reel (Originalton), OTM Reel 2 Live (dunkel, Live-Aufnahmen). Vorschauen in Drive, Ordner Video. Volle Qualität: aus dem ursprünglichen Chat.

## Profile (Stand 24.12.2026, abends)
- Erledigt: YouTube, Bandcamp XNDL, Spotify XNDL (Bio, Links, neues Profilbild), Instagram XNDL (Profilbild), Bandcamp STOICH und Spotify STOICH (Bio), Discogs XNDL, STOICH und Label (Links).
- Discogs: neu angelegt sind XNDL „Schönheit“ (39531554) und STOICH „Bibbity“ (39531569). Von „Not On Label“ auf subversiv*rec umgezogen: UAR, Rejection Of Pleasure (Instrumentals I), Stoich (Instrumentals #1*) mit SV|047/2022, Stoich (Official Live Bootleg) mit SV|046/2022. Weitere Singles will Thomas dort nicht anlegen. UAR Extended Edition ist auf Subvert erschienen.
- Offen: SoundCloud-Hauptprofil „xndl“ (angemeldet war nur „xndl-75“). Discogs-Porträt XNDL zeigt noch das Nike-Logo, Austausch braucht CC0-Freigabe durch Thomas. Instagram stoich_project, subversivrec, subversiv_arts: Links nur in der Handy-App änderbar.
- Jamendo XNDL: Bio (en, de), Bild und Webseite am 24.12. gespeichert, Facebook entfernt; öffentlich noch die alte Fassung. Zu klären: gehört das dort eingetragene Twitter-Konto „xndl“ ihm?
- Hyperfollow XNDL (DistroKid, Anmeldung nötig): Facebook raus, alte Adressen durch subvrsv.de/subversiv-rec/, .../arts/, .../artist/xndl/ und .../artist/stoich/ ersetzen.
- xndl.de verlinkt alles von Hyperfollow außer Facebook, Spotify geht aufs Künstlerprofil.
- YouTube: tote Links www.xndl.subvrsv.de („logical consequence“) und www.stoich.subvrsv.de („breadcrumbs to empathy“) in den Videotexten.
- Katalognummern: letzte vergebene ist SV|050|2024. UAR, Instrumentals I, Schönheit und Bibbity haben keine; Thomas entscheidet, ob ab 051 weitergezählt wird.
- Texte: Drive, Presskit, „Pressetexte“.

## Rohmaterial der Reels
- Clips: „Offbeaters Reel-Werkstatt.zip“. Fertige Tonmischungen (WAV) und Tonquellen: „Offbeaters Ton.zip“. Es gibt in diesem Chat keine besseren Originale; ungeschnittene Live-Videos liegen in Drive, Ordner „OTM live“, der Rest bei Thomas.

## Offen
1. HTTPS für offbeaters.de und offbeaters.com: GitHub stellt das Zertifikat aus, danach in den Pages-Einstellungen beider Projekte „Enforce HTTPS“ einschalten.
2. Der frühere Partner soll subversiv-rec.de per 301 auf https://subvrsv.de/subversiv-rec/ leiten.
3. STOICH Best-of, ca. 3 Minuten: braucht Originalvideos, WAVs, Lieblingstracks.
4. SUBVRSV*RTS-Artworks, die offline sollen. Danach Seiten für Reels neu filmen.
5. Ende Januar 2027 in die Google Search Console schauen.
6. Optional: Videos O.T.M. (e_3iv9bEQBo) und DJ BLOODFIRE & XNDL (qkgi7oVH-lA) auf die Seite nehmen.

## Stand 24.12.2026 abends (alter Chat)
- Neue News „A tribute to conFUSION“ (`news/a-tribute-to-confusion/`), Text und Flyerliste in `tools/render.py` (P[90003], CFLY), Video in `ig/video/confusion-tribute.mp4` (720er Webfassung).
- Video „OTM conFUSION Long Version“ (2:20, Ton komplett live von conFUSION-Partys, alle Raps MC Marvelous). Vorschau liegt in Drive unter Video.
- Gründer der Reihe: O.T.M. (Smoke, Why?, XNDL) mit der befreundeten Drum-and-Bass-Crew NME Click aus Ulm (Splendid, Bootlek, Grim Reaper, MC Marvelous).
- Flyer vom 14.09.2001 (Living) absichtlich nicht im Video und nicht in der News.
- conFUSION fand nicht in Zürich statt. Zürich (Sihl City 2003) war nur O.T.M., im Video steht es als eigenes Kapitel. Weitere Sihl-Aufnahmen dienen dort auch als neutrales Bewegtbild ohne conFUSION-Datum (mit XNDL so abgesprochen).
- Geplant ist ein eigenes Video zu SUBVERSION: der noch härtere Nachfolger von conFUSION, initiiert von XNDL zusammen mit Loki und Karl Kartner (Breakcore, Raggacore, Darkside Drum and Bass). Aufnahmen liegen auf Mixcloud, dafür wird die Originaldatei von XNDL gebraucht. Subversion-Material (Trailer Vol. 2, Fotos cocane-subversion-20060909) ist dafür reserviert.
- **Vor jedem neuen Video zuerst `tools/reel/HOMMAGE.md` lesen.** Dort steht das abgestimmte Rezept (Ablauf, Bild, Schrift, Ton, Skripte).
