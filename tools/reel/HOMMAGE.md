# Rezept: Hommage-Video (conFUSION, 25.12.2026)
In vielen Runden mit XNDL so festgelegt. Beim nächsten Video hier anfangen, nicht bei null. Ergänzt MASTER.md.

## Ablauf (spart die meiste Zeit)
1. Fakten zuerst klären: Wer, wann, wo, welches Material gehört wirklich zum Anlass. Fremdes Material klar beschriften oder ohne Datum verwenden.
2. Ton festlegen, bevor geschnitten wird: Reihenfolge, Naht auf die Takteins, Master.
3. Textliste einmal komplett zur Freigabe schicken. Kurz, englisch, natürlich.
4. Bogen mit einem Standbild pro Einstellung schicken und freigeben lassen.
5. Erst dann komplett rendern (rund 10 Minuten plus 4 Minuten Endmontage). Kleine Änderungen nur als Teilstück rendern und einsetzen.

## Bild
- Alles formatfüllend 1080x1920, Fotos und Flyer groß und angeschnitten, langsame Fahrt. Kein Bild auf schwarzem Grund.
- Wichtige Bildstelle je Foto in `FX` setzen, damit Gesichter und Schriftzüge im Bild bleiben.
- Schnitt im Mittel alle 0,85 bis 1,0 Sekunden, auf die Schläge gelegt, im schnellen Teil etwa 0,75. Lange Einstellungen werden durch neue Ausschnitte desselben Bildes unterteilt (`SUB`, `punch`).
- Viel Bewegtbild: Crowd, Pult, Hände, Platten. Standbilder nur, wenn sie stark sind.
- Einstieg: stärkstes Motiv plus Titel ab Bild 0, taugt auch als Vorschaubild.
- Raster, Korn, Kratzer, Schwarz, #c01616, Knochenweiß wie im Master. Eher dunkel.

## Schrift
- Anton, jede Zeile fast über die ganze Breite (`WD`), zwei Zeilen Weiß und Rot, im Wechsel mit gerissenen Labels und leicht gekippten Blöcken.
- Jede Tafel genau einmal: von beiden Seiten hereinknallen, etwa 1,9 Sekunden stehen, hinaus. Nie wiederholen, nie springen.
- Immer unten, Unterkante bei 1630, damit Gesichter frei bleiben und Instagram nichts verdeckt. Nur Namenstafeln und Schlusskarte gehen über das ganze Bild, Bild dahinter abgedunkelt.
- Beide Zeilen kommen gleichzeitig. Schrift wird erst nach den Störeffekten gezeichnet, sonst zerreißt sie.
- Nichts benennen, was man sieht. Keine Besucherzahlen, keine Clubliste. O.T.M. ausschreiben, Mitglieder nennen.

## Ton
- Erst der langsame Teil, dann Drum and Bass, Einsatz auf eine starke Tafel legen.
- Master je Aufnahme getrennt: Tiefen unter 34 Hz weg, um 270 Hz 2,5 bis 3,5 dB absenken, um 3 kHz und ab 8 kHz anheben. Keine Bassanhebung, die macht es matschig. Ziel rund -9,7 LUFS, Spitzen unter 0 dBFS nach AAC prüfen.

## Dateien
`hommage/otm3.py` (Bildliste `L`, Texte `TX`, Namenstafeln), `hommage/audio.py`, `hommage/master.sh`, `hommage/render.sh`. Pfade zeigen auf den Arbeitsordner /home/claude/clip, Quellvideos liegen nicht im Repo.
`python3 otm3.py cuts` zeigt die Schnitte, `python3 otm3.py s 12.5 40` rechnet Standbilder, `render a b datei.mp4` ein Teilstück. Nach Änderungen an `L` otm/match3.json löschen.

## Reserviert für das SUBVERSION-Video
Trailer Subversion Vol. 2 (2006) und Fotos cocane-subversion-20060909. Noch härter: Breakcore, Raggacore, Darkside Drum and Bass. Initiiert von XNDL mit Loki und Karl Kartner. Originalaufnahme von Mixcloud muss XNDL liefern.
