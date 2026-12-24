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

## Profile
- Erledigt: YouTube (Bio, Links), Bandcamp XNDL (Links), Bandcamp STOICH (Bio, Link). Instagram XNDL zeigt schon auf xndl.de.
- Offen, Anmeldung nötig: Discogs (XNDL zeigt noch auf xndl.subvrsv.de, Label prüfen), SoundCloud, Spotify for Artists. Instagram stoich_project, subversivrec, subversiv_arts prüfen (Links dort nur in der Handy-App änderbar).
- Texte: Drive, Presskit, „Pressetexte“.

## Offen
1. HTTPS für offbeaters.de und offbeaters.com: GitHub stellt das Zertifikat aus, danach in den Pages-Einstellungen beider Projekte „Enforce HTTPS“ einschalten.
2. Der frühere Partner soll subversiv-rec.de per 301 auf https://subvrsv.de/subversiv-rec/ leiten.
3. STOICH Best-of, ca. 3 Minuten: braucht Originalvideos, WAVs, Lieblingstracks.
4. SUBVRSV*RTS-Artworks, die offline sollen. Danach Seiten für Reels neu filmen.
5. Ende Januar 2027 in die Google Search Console schauen.
6. Optional: Videos O.T.M. (e_3iv9bEQBo) und DJ BLOODFIRE & XNDL (qkgi7oVH-lA) auf die Seite nehmen.
