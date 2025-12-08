# 🎬 BECHDEL SCRAPER - Finale Anleitung

## 📁 Deine Ordnerstruktur

```
Gender-Representation-in-Film/
└── bechdel/
    ├── Anleitung.md                           ← Diese Datei
    ├── bechdel_comments_analysis.csv          ← Output (wird erstellt)
    ├── bechdel_comments_analysis_summary.txt  ← Output (wird erstellt)
    │
    ├── bechdel_data/                          ← HTML-Dateien hier!
    │   ├── 2022_1.html                        ← ✓ hast du
    │   ├── 2022_2.html                        ← noch laden
    │   ├── 2023.html                          ← noch laden
    │   ├── 2024.html                          ← noch laden
    │   └── extract_movie_ids.py               ← veraltet, brauchst du nicht
    │
    ├── extract_movie_urls.py                  ← SCRIPT 1 (NEU!)
    ├── scrape_from_urls.py                    ← SCRIPT 2 (NEU!)
    └── film_urls.txt                          ← Wird erstellt
```

---

## 🚀 2-SCHRITT PROZESS

### SCHRITT 1: Film-URLs extrahieren

```bash
cd /Users/julia.berger/Desktop/Ki/Gender-Representation-in-Film/bechdel
python extract_movie_urls.py
```

**Was passiert:**
- ✓ Liest ALLE HTML-Dateien aus `bechdel_data/`
- ✓ Extrahiert Film-URLs (z.B. `https://bechdeltest.com/view/11491/`)
- ✓ Speichert in `film_urls.txt`

**Output:**
```
📄 2022_1.html... ✓ 200 Filme
📄 2023.html... ✓ 189 Filme
📄 2024.html... ✓ 201 Filme

✓ Gesamt: 590 einzigartige Filme
💾 URLs gespeichert in: film_urls.txt
```

---

### SCHRITT 2: Alle Filme scrapen

```bash
python scrape_from_urls.py
```

**Was passiert:**
- ✓ Liest `film_urls.txt`
- ✓ Besucht jeden Film (mit Retry bei Timeouts!)
- ✓ Sammelt alle Kommentare
- ✓ Bereinigt Usernames ("Johnsaid:" → "John")
- ✓ Macht Sentiment-Analyse
- ✓ Speichert alles in `bechdel/`

**Output:**
```
[1/590] https://bechdeltest.com/view/11491/... ✓ 3 Kommentare
[2/590] https://bechdeltest.com/view/10195/... ✓ 8 Kommentare
[3/590] https://bechdeltest.com/view/10551/... ✓ 20 Kommentare
...

🎉 FERTIG!
✓ Filme verarbeitet: 590
✓ Kommentare gesammelt: 5843
```

---

## 📄 Generierte Dateien (in bechdel/)

```
bechdel/
├── bechdel_comments_analysis.csv          ← HAUPT-DATEI (alle Daten)
├── comments_2022.csv                      ← Nur 2022
├── comments_2023.csv                      ← Nur 2023
├── comments_2024.csv                      ← Nur 2024
├── user_statistics.csv                    ← User-Häufigkeit
└── bechdel_comments_analysis_summary.txt  ← Zusammenfassung
```

---

## 📊 CSV-Spalten (bechdel_comments_analysis.csv)

| Spalte | Beispiel | Beschreibung |
|--------|----------|--------------|
| movie | "Barbie (2023)" | Filmname |
| movie_id | "9340" | Film-ID |
| movie_year | "2023" | Jahr aus Filmtitel |
| pass_fail | "Pass" | Bechdel-Test Ergebnis |
| index | 1 | Kommentar-Nummer |
| name | "Sarah" | **Bereinigter** Username |
| user_total_comments | 12 | Wie oft User kommentiert |
| date | "2024-03-15" | Kommentar-Datum |
| comment_year | "2024" | Jahr des Kommentars |
| comment_text | "Great movie!" | Kommentar |
| word_count | 2 | Wörter |
| sentiment_polarity | 0.8 | -1 bis +1 |
| sentiment_subjectivity | 0.5 | 0 bis 1 |
| sentiment_category | "Positive" | Positive/Neutral/Negative |

---

## ✅ Username-Bereinigung Beispiele

| Vorher | Nachher |
|--------|---------|
| "Sarahdisagreed with the rating and said:" | "Sarah" |
| "Johnsaid:" | "John" |
| "Kateagreed with the rating and said:" | "Kate" |

---

## ⏱️ Zeitplan

| Schritt | Dauer |
|---------|-------|
| Schritt 1 (URLs extrahieren) | ~5 Sekunden |
| Schritt 2 (Scraping) | 30-60 Minuten |

---

## 🔧 Fehlerbehebung

### "bechdel_data not found"
→ Erstelle den Ordner: `mkdir bechdel_data`

### "Keine HTML-Dateien gefunden"
→ Lade Jahres-Seiten:
  - https://bechdeltest.com/year/2022 → speichern als `2022.html`
  - https://bechdeltest.com/year/2023 → speichern als `2023.html`
  - Lege in `bechdel_data/` Ordner

### "film_urls.txt nicht gefunden"
→ Führe zuerst Schritt 1 aus: `python extract_movie_urls.py`

### "Timeout Error"
→ Normal! Script versucht automatisch nochmal (3x)

### Script ist langsam
→ Normal! Wartet 2 Sekunden zwischen Requests (höflich zum Server)

---

## 📥 VORBEREITUNG - Was du noch tun musst:

1. **Lade fehlende HTML-Dateien:**
   ```
   2022_2.html  ← falls es mehrere Seiten gibt
   2023.html
   2024.html
   2025.html    ← optional
   ```

2. **Speichere in `bechdel_data/`**

3. **Starte Script 1**

4. **Starte Script 2**

5. **Fertig!** 🎉

---

## 💡 Tipps

### Tipp 1: Nicht alle Jahre nötig
Wenn du nur 2022-2024 willst, lade nur diese Jahre!

### Tipp 2: Pause möglich
Drücke `Ctrl+C` zum Abbrechen. Script startet später von vorne.

### Tipp 3: Backup
Kopiere die CSV nach dem Scraping:
```bash
cp bechdel_comments_analysis.csv bechdel_comments_backup.csv
```

### Tipp 4: Bei vielen Timeouts
Warte 10 Minuten und starte nochmal. Die Website ist manchmal langsam.

---

## 🎯 Zusammenfassung

```bash
# 1. Lade HTMLs und lege in bechdel_data/

- https://bechdeltest.com/year/2022
- https://bechdeltest.com/year/2023
- https://bechdeltest.com/year/2024
- https://bechdeltest.com/year/2025

# 2. URLs extrahieren
cd bechdel
python extract_movie_urls.py

# 3. Scrapen (30-60 Min)
python scrape_from_urls.py

# 4. Fertig! Daten in bechdel_comments_analysis.csv
```

**Das war's! Super einfach!** 🚀