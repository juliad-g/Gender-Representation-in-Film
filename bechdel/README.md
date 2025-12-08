# Bechdel Test Kommentar-Scraper & Sentiment-Analyse

**Script:** `bechdel_scraper.py`  
**Zweck:** Extraktion von Nutzerkommentaren aus der Bechdel Test Database mit automatisierter Sentiment-Analyse  
**Version:** 1.0  
**Stand:** Dezember 2025

---
## How to für Newbies
- in Terminal in den korrekten Ordner wechseln und eingeben (am besten kopieren): python bechdel/bechdel_scraper.py https://bechdeltest.com/view/1234
## Funktionen

✓ **Web Scraping:** Extraktion aller Kommentare aus `<div class="element-information">`-Elementen  
✓ **Datenextraktion:** Erfassung von Name, Datum und Kommentartext  
✓ **Sentiment-Analyse:**
  - Sentiment-Polarität (-1 bis +1: negativ bis positiv)
  - Sentiment-Subjektivität (0 bis 1: objektiv bis subjektiv)
  - Sentiment-Kategorie (Positive/Neutral/Negative)
  - Wortanzahl  
✓ **CSV-Export:** Speicherung aller Daten in strukturierter CSV-Datei  
✓ **Summary-Report:** Generierung statistischer Zusammenfassungen

---

## Installation

### Voraussetzungen
- Python 3.7+

### Pakete installieren

```bash
pip install -r requirements.txt
```

**requirements.txt:**
```
requests>=2.31.0
beautifulsoup4>=4.12.0
textblob>=0.17.1
pandas>=2.0.0
lxml>=4.9.0
```

### TextBlob (Einmaliges Setup)

```bash
python -m textblob.download_corpora
```

**Quelle:** Loria, S. (2018). *TextBlob: Simplified Text Processing*. https://textblob.readthedocs.io/

---

## Verwendung

### Grundlegende Verwendung

Script ausführen:

```bash
python bechdel_scraper.py <movie_page_url>
```

**Beispiel:**

```bash
python bechdel_scraper.py https://bechdeltest.com/view/1234
```

### Ablauf

1. Verbindung zu angegebener URL herstellen
2. Alle `<div class="element-information">`-Elemente finden
3. Name, Datum und Kommentartext extrahieren
4. Sentiment-Analyse für jeden Kommentar durchführen
5. Ergebnisse in `bechdel_comments_analysis.csv` speichern
6. Summary-Report in `bechdel_comments_analysis_summary.txt` generieren

### Batch-Processing

Für mehrere Filme:

```bash
#!/bin/bash
# batch_scrape.sh

FILM_IDS=("1234" "5678" "9012" "3456")

for id in "${FILM_IDS[@]}"
do
    echo "Processing film ID: $id"
    python bechdel_scraper.py "https://bechdeltest.com/view/$id"
    sleep 2  # Rate limiting
done
```

---

## Output-Dateien

### bechdel_comments_analysis.csv

Enthält folgende Spalten:

| Spalte | Datentyp | Beschreibung |
|--------|----------|--------------|
| `movie` | String | Filmtitel |
| `index` | Integer | Laufende Nummer |
| `name` | String | Name des Kommentators |
| `date` | String/Date | Datum/Zeitstempel |
| `comment_text` | Text | Vollständiger Kommentartext |
| `word_count` | Integer | Anzahl der Wörter |
| `sentiment_polarity` | Float | Sentiment-Score (-1 bis +1) |
| `sentiment_subjectivity` | Float | Subjektivitäts-Score (0 bis 1) |
| `sentiment_category` | String | Positive/Neutral/Negative |

### bechdel_comments_analysis_summary.txt

Enthält:
- Gesamtanzahl der Kommentare
- Sentiment-Verteilung (Anzahl und Prozent)
- Durchschnittswerte (Polarität, Subjektivität, Wortanzahl)

**Beispiel-Output:**

```
============================================================
BECHDEL TEST COMMENTS - SEMANTIC ANALYSIS SUMMARY
============================================================

Total Comments Analyzed: 15
Date of Analysis: 2025-12-03 14:30:45
Source URL: https://bechdeltest.com/view/1234

SENTIMENT DISTRIBUTION:
----------------------------------------
  Positive: 8 (53.3%)
  Neutral: 5 (33.3%)
  Negative: 2 (13.3%)

AVERAGE STATISTICS:
----------------------------------------
  Average Polarity: 0.245
  Average Subjectivity: 0.612
  Average Word Count: 42.3

============================================================
```

---

## Anpassungsmöglichkeiten

### 1. URL ändern

```python
url = "https://bechdeltest.com/view/IHRE_FILM_ID"
```

### 2. Output-Dateiname ändern

```python
scraper.run('ihr_dateiname.csv')
```

### 3. Parsing-Logik anpassen

Methoden modifizieren:
- `_extract_name()` – Name-Extraktion
- `_extract_date()` – Datum-Extraktion
- `_extract_comment_text()` – Text-Extraktion

**Beispiel: Anpassung der Name-Extraktion**

```python
def _extract_name(self, element):
    """Extract commenter name - Custom version"""
    name_elem = element.find('strong', class_='author-name')
    if name_elem:
        return name_elem.get_text(strip=True)
    return "Anonymous"
```

---

## Fehlerbehebung

### Problem: "No comments found to process"

**Ursache:** Website-Struktur könnte anders sein als erwartet.

**Lösung:** 
1. HTML-Struktur manuell überprüfen
2. Parsing-Methoden anpassen
3. Alternative Selektoren testen

```python
# Debug: HTML-Struktur anzeigen
soup = BeautifulSoup(html_content, 'html.parser')
print(soup.prettify())
```

### Problem: Verbindungsfehler

**Ursache:** Netzwerkprobleme oder blockierte Anfrage.

**Lösung:** 
1. Internetverbindung prüfen
2. URL-Korrektheit verifizieren
3. User-Agent anpassen (bereits im Script integriert)

### Problem: TextBlob-Fehler

**Ursache:** Sprachdaten nicht heruntergeladen.

**Lösung:** 

```bash
python -m textblob.download_corpora
```

### Problem: Rate Limiting / 429 Error

**Ursache:** Zu viele Anfragen in kurzer Zeit.

**Lösung:** 
- Pausen zwischen Requests einbauen (siehe Batch-Processing)
- Empfehlung: 2-3 Sekunden zwischen Requests

---

## Sentiment-Scores verstehen

### Polarität (Polarity)

Misst die emotionale Ausrichtung des Textes:

- **-1.0 bis -0.1:** Negative Stimmung
- **-0.1 bis +0.1:** Neutrale Stimmung
- **+0.1 bis +1.0:** Positive Stimmung

**Beispiel:**
- "This movie is terrible" → Polarity: -0.7
- "The film was okay" → Polarity: 0.0
- "Absolutely brilliant!" → Polarity: 0.8

### Subjektivität (Subjectivity)

Misst den Grad an persönlicher Meinung vs. objektiver Aussage:

- **0.0:** Sehr objektiv (faktisch)
- **1.0:** Sehr subjektiv (meinungsbasiert)

**Beispiel:**
- "The movie was released in 2025" → Subjectivity: 0.0
- "I think this is a good film" → Subjectivity: 0.6
- "I absolutely love it!" → Subjectivity: 0.9

**Quelle:** De Smedt, T., & Daelemans, W. (2012). Pattern for Python. *Journal of Machine Learning Research, 13*, 2063-2067. http://www.jmlr.org/papers/v13/desmedt12a.html

---

## Technische Details

### Verwendetes Sentiment-Modell

**TextBlob** verwendet ein lexikon-basiertes Sentiment-Analyse-Modell basierend auf dem Pattern Sentiment Lexicon.

**Algorithmus:** Pattern Sentiment Lexicon  
**Output:** Polarity (-1 bis +1) und Subjectivity (0 bis 1)  
**Sprache:** Primär Englisch

#### Vorteile

- Einfache Implementation
- Interpretierbare Scores
- Keine Trainingsphase erforderlich
- Schnelle Verarbeitung

#### Limitationen

- **Kontext-Insensitivität:** Versteht keine komplexen Satzkonstruktionen
- **Keine Ironie-Erkennung:** Sarkasmus wird nicht erkannt
- **Begrenzte Genauigkeit:** Bei komplexen oder mehrdeutigen Texten
- **Sprachbeschränkung:** Für deutsche Texte eingeschränkt geeignet

**Quelle:** Loria, S. (2018). *TextBlob Documentation*. https://textblob.readthedocs.io/

### Web Scraping Implementierung

**Bibliotheken:**
- `requests` – HTTP-Anfragen
- `BeautifulSoup` – HTML-Parsing
- `lxml` – XML/HTML-Parser (schneller als html.parser)

**User-Agent:**
```python
headers = {
    'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'
}
```

**Timeout:** 10 Sekunden pro Request

---

## Ethische und rechtliche Überlegungen

### Web Scraping von Bechdel Test Database

**Erlaubte Verwendung:**
- Website ist öffentlich zugänglich
- Kommentare sind von Nutzern öffentlich geteilt
- Verwendung für wissenschaftliche Forschung
- Keine kommerziellen Zwecke

**Zu beachten:**
- ✓ Robots.txt respektieren
- ✓ Terms of Service beachten
- ✓ Rate-Limiting implementieren (Server nicht überlasten)
- ✓ Datenschutz der User (Anonymisierung erwägen)

**Quelle:** Mitchell, R. (2018). *Web Scraping with Python: Collecting More Data from the Modern Web* (2nd ed.). O'Reilly Media.

---

## Integration in Forschungsprojekt

Dieser Scraper ist Teil des Forschungsprojekts "Gender Representation in Film Criticism".

**Workflow:**
1. **Filmauswahl** → Manuelle Identifikation von 40 Filmen
2. **Scraping** → Automatisierte Kommentar-Extraktion
3. **Sentiment-Analyse** → Integriert in Scraper
4. **Datenkonsolidierung** → CSV → Google Sheets
5. **LLM-Analyse** → Thematische Kategorisierung

**Siehe:** [../README.md](../README.md) für Projekt-Übersicht

---

## Lizenz

Dieses Script wird bereitgestellt für Datenanalyse-Zwecke im Rahmen des Forschungsprojekts "Gender Representation in Film Criticism".

---

## Literaturverzeichnis

De Smedt, T., & Daelemans, W. (2012). Pattern for Python. *Journal of Machine Learning Research, 13*, 2063-2067. http://www.jmlr.org/papers/v13/desmedt12a.html

Loria, S. (2018). *TextBlob: Simplified Text Processing*. https://textblob.readthedocs.io/

Mitchell, R. (2018). *Web Scraping with Python: Collecting More Data from the Modern Web* (2nd ed.). O'Reilly Media.

---

## Update
# Bechdel Scraper - Detaillierte Erklärung

## 1. Von welchem Film wird das CSV heruntergeladen?

**Antwort:** Von KEINEM spezifischen Film automatisch!

Der Code benötigt eine **individuelle Film-URL** als Parameter, z.B.:
```bash
python bechdel_scraper.py https://bechdeltest.com/view/9340
```

Die Zahl am Ende (z.B. `9340`) ist die eindeutige Film-ID. Ohne diese URL lädt der Code die Hauptseite herunter, die keine Kommentare enthält.

---

## 2. Kann man den Vorgang für jeden Film durchführen?

**JA!** Aber du musst:
- **Manuell:** Jede Film-URL einzeln eingeben
- **Automatisch:** Ein Skript schreiben, das:
  1. Alle Film-IDs von der Hauptseite sammelt
  2. Jede Film-Seite nacheinander besucht
  3. Die Kommentare für jeden Film speichert

---

## 3. Code-Struktur Erklärung

### Klasse: `BechdelCommentScraper`

#### `__init__(self, url)`
- Initialisiert den Scraper
- Erstellt automatisch den `bechdel/` Ordner
- Speichert die URL des Films

#### `fetch_page(self, url)`
- Lädt den HTML-Inhalt einer Webseite herunter
- Verwendet einen User-Agent, um wie ein Browser auszusehen
- Gibt den HTML-Text zurück oder `None` bei Fehlern

#### `parse_comments(self, html_content, movie_title)`
- **Hauptfunktion zum Extrahieren der Kommentare**
- Sucht nach HTML-Elementen mit bestimmten Klassen (z.B. `class="comment"`)
- Für jeden gefundenen Kommentar:
  - Extrahiert den Namen
  - Extrahiert das Datum
  - Extrahiert den Kommentartext
  - Führt Sentiment-Analyse durch

#### `_extract_name(self, element)`
- Sucht nach Namen in HTML-Elementen
- Prüft typische Klassennamen wie `author`, `user`, `name`
- Gibt "Anonymous" zurück, wenn kein Name gefunden wird

#### `_extract_date(self, element)`
- Sucht nach Datums-Elementen
- Erkennt verschiedene Datumsformate (2024-01-15, 1/15/2024, etc.)
- Gibt "Date not found" zurück, wenn kein Datum erkannt wird

#### `_extract_comment_text(self, element)`
- Extrahiert den eigentlichen Kommentartext
- Sucht nach `<p>` Tags oder Elementen mit `class="content"`

#### `semantic_analysis(self, text)`
- Analysiert die Stimmung (Sentiment) des Textes
- Verwendet `TextBlob` Library
- Berechnet:
  - **Polarity** (-1 bis +1): Negativ bis Positiv
  - **Subjectivity** (0 bis 1): Objektiv bis Subjektiv
  - **Sentiment Category**: Positive, Neutral, Negative
  - **Word Count**: Anzahl der Wörter

#### `save_to_csv(self, filename)`
- Speichert alle gesammelten Daten in eine CSV-Datei
- Speicherort: `bechdel/` Ordner
- Erstellt auch eine Summary-Datei mit Statistiken

---

## 4. Workflow des Programms

```
1. Starte Programm mit URL
   ↓
2. Lade HTML-Seite herunter
   ↓
3. Extrahiere Film-Titel
   ↓
4. Suche alle Kommentar-Elemente
   ↓
5. Für jeden Kommentar:
   - Extrahiere Name, Datum, Text
   - Führe Sentiment-Analyse durch
   - Speichere in Liste
   ↓
6. Speichere alles in CSV + Summary
```

---

## 5. Was das Programm AKTUELL ausgibt

### CSV-Datei Spalten:
- `movie` - Filmname
- `index` - Kommentar-Nummer
- `name` - Name des Kommentators
- `date` - Datum des Kommentars
- `comment_text` - Der volle Kommentartext
- `word_count` - Anzahl der Wörter
- `sentiment_polarity` - Stimmungswert (-1 bis +1)
- `sentiment_subjectivity` - Subjektivität (0 bis 1)
- `sentiment_category` - Kategorie (Positive/Neutral/Negative)

---

## 6. Probleme mit dem aktuellen Code

1. **Keine Batch-Verarbeitung**: Kann nur einen Film auf einmal verarbeiten
2. **Keine Jahr-Filterung**: Kommentare werden nicht nach Jahren gruppiert
3. **Keine User-Statistik**: Zählt nicht, wie oft jeder User kommentiert hat
4. **Kein Pass/Fail**: Erkennt nicht, ob ein Film den Bechdel-Test bestanden hat
5. **Manueller Prozess**: Man muss jede URL selbst eingeben

---

## Kontakt & Support

**Autorin:** Julia Dobesberger  
**GitHub:** https://github.com/juliad-g/Gender-Representation-in-Film  
**Issues:** https://github.com/juliad-g/Gender-Representation-in-Film/issues

---

**Zitiervorschlag (APA):**  
Dobesberger, J. (2025, Dezember). *Bechdel Test Kommentar-Scraper & Sentiment-Analyse*. https://github.com/juliad-g/Gender-Representation-in-Film.git

*Stand: Dezember 2025*