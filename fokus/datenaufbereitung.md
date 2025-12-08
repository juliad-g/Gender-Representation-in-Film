# Datenaufbereitung

**Stand:** Dezember 2025  
**Autorin:** Julia Dobesberger

---

## Herausforderungen und Lösungsansätze

Wie werden 40 Filme mit Kritiken systematisch erfasst und für die LLM-Analyse vorbereitet?

---

## Ausgangslage

Die Grundlage dieses Projekts bilden sorgfältig ausgewählte Filme aus dem Zeitraum 2010–2025. Die Auswahl erfolgt balanciert: Je circa 20 Filme, die den Bechdel-Test bestehen (Pass) und circa 20 Filme, die ihn nicht bestehen (Fail).

### Benötigte Daten pro Film

- **Titel und Erscheinungsjahr** – Eindeutige Identifikation
- **Bechdel-Test-Status** – Pass oder Fail
- **Genre-Klassifikation** – Action, Drama, Science-Fiction, Comedy etc.
- **User-Kommentare** – Nutzerkommentare von Bechdel Test Database
- **Zählung der User-Kommentare** - Wichtig!

Die Herausforderung besteht darin, diese Daten systematisch zu erheben, zu strukturieren und für die spätere LLM-Analyse vorzubereiten.

**Quelle:**
- Bechdel Test Database. (n.d.). https://bechdeltest.com

---

## Herausforderung 1: Filmauswahl

**Problem:** Die Bechdel Test Database enthält tausende Filme. Nach welchen Kriterien erfolgt die Auswahl von den Filmen?

### Lösungsansatz: Systematisches Auswahlverfahren

Um Vergleichbarkeit und wissenschaftliche Validität zu gewährleisten, wurden folgende Kriterien entwickelt:

#### Auswahlkriterien

1. **Zeitliche Eingrenzung: 2010–2025**
   - Fokus auf aktuelle Diskurskultur
   - Vermeidung historischer Verzerrungen

2. **Balancierung nach Genre**
   - Pro Kategorie (Pass/Fail) gleichmäßige Verteilung
   - Genres: Action, Drama, Science-Fiction, Comedy
   - Beispiel: Je 5 Action-Filme in Pass und Fail

3. **Popularität: Mindestens 5 User-Kommentare auf Bechdel Test Database**
   - Stellt ausreichende Textbasis für Analyse sicher
   - Fokus auf diskutierte Filme innerhalb der Community

**Quelle:** Auswahlverfahren orientiert sich an: Grimmer, J., & Stewart, B. M. (2013). Text as Data: The Promise and Pitfalls of Automatic Content Analysis Methods for Political Texts. *Political Analysis, 21*(3), 267-297. https://doi.org/10.1093/pan/mps028

### Beispiel: Zwei ausgewählte Filme

#### PASS: Thunderbolts* (2025)
[Thunderbolts*](/films/pass/thunderbolts.html)

- **Genre:** Action, Superhero
- **User-Kommentare:** 15+ auf Bechdel Test Database
- **Bechdel-Status:** Eindeutig Pass
- **Begründung:** Yelena Belova und Ava Starr haben mehrere Szenen über ihre Mission

#### FAIL: Captain America: Brave New World (2025)
[Captain America](/films/fail/brave.html)

- **Genre:** Action, Superhero
- **User-Kommentare:** 20+ auf Bechdel Test Database
- **Bechdel-Status:** Eindeutig Fail
- **Begründung:** Keine weiblichen Charaktere haben ein Gespräch miteinander

---

## Herausforderung 2: Datenextraktion

**Problem:** Bechdel Test Database bietet keine API für automatisierte Kommentar-Extraktion.

### Lösungsansatz: Python Web Scraper (BeautifulSoup)

Da keine offizielle API verfügbar ist, wurde ein Web Scraper entwickelt, der User-Kommentare systematisch extrahiert:

| Schritt | Tool/Methode | Output |
|---------|--------------|--------|
| **1. Filmsuche** | Bechdel Test Database durchsuchen | Liste potentieller Kandidaten (100+ Filme) |
| **2. URL-Sammlung** | Manuelle Erfassung der Film-IDs | Liste von URLs für Scraper |
| **3. Web Scraping** | Python-Script (`bechdel_scraper.py`) | Extraktion aller Kommentare pro Film |
| **4. Sentiment-Analyse** | TextBlob Integration | Polarity, Subjectivity, Word Count |
| **5. Datenkonsolidierung** | CSV-Export → Google Sheets | Strukturierte Tabelle mit allen Kommentaren |

**Quelle:** 
- Web Scraping mit BeautifulSoup: Mitchell, R. (2018). *Web Scraping with Python: Collecting More Data from the Modern Web* (2nd ed.). O'Reilly Media.
- Sentiment-Analyse: Loria, S. (2018). *TextBlob Documentation*. https://textblob.readthedocs.io/

### Beispiel-Workflow: Thunderbolts* (2025)

1. **Suche in Bechdel Database:** Film gefunden mit Status "Pass"
2. **URL identifizieren:** `https://bechdeltest.com/view/FILM_ID`
3. **Scraper ausführen:** `python bechdel_scraper.py https://bechdeltest.com/view/FILM_ID` [Python Script](/bechdel/bechdel_scraper.py)
4. **Daten extrahieren:**
   - 15 User-Kommentare erfasst
   - Sentiment-Analyse automatisch durchgeführt
   - CSV-Export generiert
5. **Metadaten ergänzen:**
   - Titel: Thunderbolts*
   - Jahr: 2025
   - Genre: Action, Superhero
   - Status: Pass

---

## Google Sheets als Datenbasis

Die finale Datenstruktur wird in Google Sheets verwaltet. Diese Wahl bietet mehrere Vorteile gegenüber lokalen Dateien oder Datenbanken.

### Datenstruktur

| Spalte | Datentyp | Beispiel |
|--------|----------|----------|
| `Film_ID` | Integer | 001 |
| `Titel` | String | Thunderbolts* |
| `Jahr` | Integer | 2025 |
| `Bechdel_Status` | Binary (Pass/Fail) | Pass |
| `Genre` | String | Action, Superhero |
| `User_Comment` | Text (long) | This movie finally shows women talking about... |
| `Comment_Author` | String | user123 |
| `Comment_Date` | Date | 2025-11-15 |
| `Sentiment_Polarity` | Float (-1 to 1) | 0.65 |
| `Sentiment_Subjectivity` | Float (0 to 1) | 0.72 |
| `Word_Count` | Integer | 45 |

### Vorteile dieser Struktur

**Kollaborativ:** Mehrere Personen können gleichzeitig Daten bearbeiten und ergänzen  
**Versioniert:** Automatische Änderungshistorie durch Google  
**Exportierbar:** Als CSV für LLM-Processing oder weitere Analysen  
**Filterbar:** Einfache Segmentierung nach Pass/Fail, Genre, Jahr  
**Automatisiert erweiterbar:** Scraper kann neue Filme ohne manuellen Aufwand hinzufügen

**Zusätzliche Möglichkeit:** Google Sheets kann über die API mit der Website verbunden werden, um dynamische Visualisierungen zu ermöglichen. Dies ist für spätere Projektphasen geplant.

**Quellen:** 
- Google Sheets API. (n.d.). https://developers.google.com/sheets/api
- Mitchell, R. (2018). *Web Scraping with Python*. O'Reilly Media.

---

## Nächste Schritte

Nach Abschluss der Datenaufbereitung folgt die eigentliche Analyse:

1. **Export als CSV:** Tabelle aus Google Sheets exportieren für LLM-Batch-Processing
2. **Prompt Engineering:** Entwicklung und Testing von Kategorisierungsprompts
3. **Test-Run:** LLM-Analyse an 5 Beispielfilmen durchführen und Ergebnisse validieren
4. **Iteration:** Prompt-Optimierung basierend auf ersten Ergebnissen
5. **Full Run:** Analyse aller 40 Filme mit finalisierten Prompts

**Quelle:** White, J., et al. (2023). A Prompt Pattern Catalog to Enhance Prompt Engineering with ChatGPT. *arXiv preprint*. https://arxiv.org/abs/2302.11382

---

## Kritische Reflexion

Der Web Scraper bietet sowohl Vorteile als auch Herausforderungen:

### Vorteile der Automatisierung

**Skalierbarkeit:** Script kann auf beliebig viele Filme angewendet werden  
**Reproduzierbarkeit:** Identische Extraktion bei mehrfachen Durchläufen  
**Zeiteffizienz:** Automatische Sentiment-Analyse integriert

### Kontextverständnis
Durch systematische Scraper-Entwicklung entsteht tieferes Verständnis für Datenstruktur und HTML-Parsing.

### Transparenz
Extraktionslogik ist im Code dokumentiert und nachvollziehbar – wichtig für wissenschaftliche Validität.

**Quelle:** Krippendorff, K. (2018). *Content Analysis: An Introduction to Its Methodology* (4th ed.). SAGE Publications. https://doi.org/10.4135/9781071878781

### Ethische und rechtliche Überlegungen

**Web Scraping von Bechdel Test Database:**
- Website ist öffentlich zugänglich
- Kommentare sind von Nutzern öffentlich geteilt
- Verwendung für wissenschaftliche Forschung
- Keine kommerziellen Zwecke
- Rate-Limiting implementiert, um Server nicht zu überlasten

**Dennoch zu beachten:**
- Robots.txt prüfen
- Terms of Service respektieren
- Datenschutz der User (Anonymisierung erwägen)

**Quelle:** Mitchell, R. (2018). *Web Scraping with Python: Collecting More Data from the Modern Web* (2nd ed.). O'Reilly Media.

---

## Literaturverzeichnis

Bechdel Test Database. (n.d.). https://bechdeltest.com

Google Sheets API. (n.d.). https://developers.google.com/sheets/api

Grimmer, J., & Stewart, B. M. (2013). Text as Data: The Promise and Pitfalls of Automatic Content Analysis Methods for Political Texts. *Political Analysis, 21*(3), 267-297. https://doi.org/10.1093/pan/mps028

Krippendorff, K. (2018). *Content Analysis: An Introduction to Its Methodology* (4th ed.). SAGE Publications. https://doi.org/10.4135/9781071878781

Loria, S. (2018). *TextBlob Documentation*. https://textblob.readthedocs.io/

McEnery, T., & Hardie, A. (2011). *Corpus Linguistics: Method, Theory and Practice*. Cambridge University Press. https://doi.org/10.1017/CBO9780511981395

Mitchell, R. (2018). *Web Scraping with Python: Collecting More Data from the Modern Web* (2nd ed.). O'Reilly Media.

White, J., et al. (2023). A Prompt Pattern Catalog to Enhance Prompt Engineering with ChatGPT. *arXiv preprint*. https://arxiv.org/abs/2302.11382

---

**Zitiervorschlag (APA):**  
Dobesberger, J. (2025, Dezember). *Datenaufbereitung – Gender Representation in Film Criticism.* https://github.com/juliad-g/Gender-Representation-in-Film.git

*Autorin: Julia Dobesberger*  
*Stand: Dezember 2025*