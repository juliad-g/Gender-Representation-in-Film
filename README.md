# Gender Representation in Film Criticism

**Forschungsprojekt:** Bechdel-Test & Filmkritiksprache  
**Autorin:** Julia Dobesberger  
**Institution:** [Universität Graz (KF)]  
**Stand:** November 2025

---

## Projektübersicht

Dieses Projekt untersucht, ob sich sprachliche Muster in User-Kommentaren zu Filmen systematisch nach Bechdel-Test-Status unterscheiden. Die Analyse nutzt computergestützte Textanalyse, Web Scraping und Sentiment-Analyse, um Gender-Bias in Filmdiskussionen sichtbar zu machen.

### Forschungsfrage

> **Unterscheidet sich die sprachliche Rahmung von Filmen in User-Kommentaren je nach Bechdel-Test-Status?**

---

## Was ist der Bechdel-Test?

Der [Bechdel-Test](https://bechdeltest.com) aus dem Jahr 1985 prüft Filme anhand drei Kriterien:

1. **Mindestens zwei benannte weibliche Charaktere** existieren im Film
2. **Diese Charaktere führen ein Gespräch miteinander**
3. **Das Gespräch dreht sich nicht um einen Mann**

**Quelle:** Bechdel, A. (1985). *Dykes to Watch Out For*. Firebrand Books.

---

## Projektstruktur

```
Gender-Representation-in-Film/
├── README.md                    # glossar
├── Glossar.md                   # blog
├── erster-Eintrag.md           # Forschungsüberblick und Hypothesen
├── Datenaufbereitung.md        # bechdel
│
├── scraper/
├── bechdel_scraper.py      # Python
```

---

## Datenbasis

| Kategorie | Beschreibung |
|-----------|--------------|
| **Datenquelle** | Bechdel Test Database (https://bechdeltest.com) |
| **Format** | Film-Metadaten + User-Kommentare |
| **Zeitraum** | 2010–2023 |
| **Umfang** | 40 Filme: 20 Pass / 20 Fail |
| **Extraktion** | Python Web Scraper (BeautifulSoup) |
| **Analyse** | Sentiment-Analyse (TextBlob) + LLM-Kategorisierung |

---

## Methodik

### 1. Datenerhebung

**Filmauswahl:**
- Zeitraum: 2010–2023
- Genre-Diversität: Action, Drama, Science-Fiction, Comedy
- Mindestens 10 User-Kommentare pro Film

**Datenextraktion:**
- Automatisiertes Web Scraping mit `bechdel_scraper.py`
- Erfassung von: Filmtitel, Kommentartext, Autor, Datum
- Integrierte Sentiment-Analyse (Polarity, Subjectivity)

**Siehe:** [Datenaufbereitung.md](Datenaufbereitung.md) für Details

### 2. Analyse

**Quantitative Analyse:**
- Sentiment-Analyse (TextBlob)
- Keyword-Häufigkeiten
- Topic Modeling (geplant)

**Qualitative Analyse:**
- LLM-gestützte thematische Kategorisierung
- Framing-Analyse

**Siehe:** [erster-Eintrag.md](erster-Eintrag.md) für Hypothesen

---

## Installation & Verwendung

### Voraussetzungen

- Python 3.7+
- Git

### Repository klonen

```bash
git clone https://github.com/juliad-g/Gender-Representation-in-Film.git
cd Gender-Representation-in-Film
```

### Scraper installieren

```bash
cd scraper
pip install -r requirements.txt
python -m textblob.download_corpora
```

### Scraper verwenden

```bash
python bechdel_scraper.py https://bechdeltest.com/view/FILM_ID
```

**Siehe:** [scraper/README.md](scraper/README.md) für detaillierte Anleitung

---

## Zentrale Begriffe

Alle Fachbegriffe sind im [Glossar.md](Glossar.md) definiert. Wichtigste Konzepte:

- **Bechdel-Test:** Pass/Fail-Status
- **Sentiment-Analyse:** Polarity & Subjectivity
- **TextBlob:** Verwendetes Sentiment-Modell
- **Keyword-Kategorien:** Gender-Bezüge, filmische Fokus-Bereiche
- **LLM-Interpretation:** Automatisierte thematische Kategorisierung

---

## Hypothesen

**Bechdel-Pass-Kommentare** betonen stärker:
- Charakterentwicklung
- Schauspiel
- Narrative Tiefe
- Emotionale Komplexität

**Bechdel-Fail-Kommentare** betonen häufiger:
- Action und Spektakel
- Visuelle Effekte
- Technische Aspekte
- Pace und Spannung

**Quelle:** Gaucher, D., Friesen, J., & Kay, A. C. (2011). Evidence That Gendered Wording in Job Advertisements Exists and Sustains Gender Inequality. *Journal of Personality and Social Psychology, 101*(1), 109-128. https://doi.org/10.1037/a0022530

---

## Limitationen

| Risiko | Beschreibung |
|--------|--------------|
| **Kleines Sample (n=40)** | Eingeschränkte Generalisierbarkeit der Ergebnisse |
| **Platform Bias** | Bechdel Test Database repräsentiert engagierte Community-Mitglieder |
| **LLM Bias** | Reproduktion historischer Diskriminierungsstrukturen möglich |
| **TextBlob Limitationen** | Kontext-Insensitivität, keine Ironie-Erkennung |
| **User-Kommentar-Qualität** | Variiert stark; nicht professionell redigiert |

**Quelle:** Bender, E. M., et al. (2021). On the Dangers of Stochastic Parrots: Can Language Models Be Too Big? *Proceedings of FAccT 2021*, 610-623. https://doi.org/10.1145/3442188.3445922

---

## Forschungskontext

Dieses Projekt verbindet drei Forschungsfelder:

### Digital Humanities
Computergestützte Textanalyse ermöglicht neue Perspektiven auf kulturelle Inhalte.

**Quelle:** Grimmer, J., & Stewart, B. M. (2013). Text as Data: The Promise and Pitfalls of Automatic Content Analysis Methods for Political Texts. *Political Analysis, 21*(3), 267-297. https://doi.org/10.1093/pan/mps028

### Feminist Film Studies
Untersuchung von Gender-Bias in Medienkritik und -diskussion.

**Quelle:** Lauzen, M. M. (2023). *The Celluloid Ceiling: Behind-the-Scenes Employment of Women on the Top U.S. Films of 2022*. Center for the Study of Women in Television and Film. https://womenintvfilm.sdsu.edu/

### Natural Language Processing
Automatisierte Analyse von Framing-Strategien und sprachlichen Mustern.

**Quelle:** Jurafsky, D., & Martin, J. H. (2023). *Speech and Language Processing* (3rd ed.). https://web.stanford.edu/~jurafsky/slp3/

---

## Status & Roadmap

### ✓ Abgeschlossen

- [x] Konzeption und Forschungsdesign
- [x] Web Scraper entwickelt (`bechdel_scraper.py`)
- [x] Sentiment-Analyse integriert (TextBlob)
- [x] Glossar erstellt
- [x] Methodik dokumentiert

### 🔄 In Arbeit

- [ ] Datenerhebung (40 Filme)
- [ ] LLM-Prompt-Engineering für Kategorisierung
- [ ] Test-Run an 5 Beispielfilmen

### 📋 Geplant

- [ ] Full-Run: Analyse aller 40 Filme
- [ ] Statistische Auswertung
- [ ] Visualisierungen
- [ ] Abschlussbericht

---

## Beiträge & Kontakt

Dieses Projekt ist Teil einer akademischen Forschungsarbeit. Für Fragen, Anmerkungen oder Kooperationsanfragen:

**Autorin:** Julia Dobesberger  
**GitHub:** https://github.com/juliad-g/Gender-Representation-in-Film  
**E-Mail:** [Ihre E-Mail]

---

## Lizenz

Dieses Projekt wird für akademische Forschungszwecke bereitgestellt.

---

## Zitiervorschlag (APA)

Dobesberger, J. (2025). *Gender Representation in Film Criticism: A Computational Analysis of Bechdel Test and User Comments*. GitHub. https://github.com/juliad-g/Gender-Representation-in-Film.git

---

## Literaturverzeichnis

Agarwal, A., Zheng, J., Kamath, S., Brudno, S., & Wallach, H. (2015). Key Female Characters in Film Have More to Talk About Besides Men: Automating the Bechdel Test. *Proceedings of NAACL-HLT 2015*, 830-840. https://doi.org/10.3115/v1/N15-1084

Bechdel, A. (1985). *Dykes to Watch Out For*. Firebrand Books.

Bechdel Test Database. (n.d.). https://bechdeltest.com

Bender, E. M., et al. (2021). On the Dangers of Stochastic Parrots: Can Language Models Be Too Big? *Proceedings of FAccT 2021*, 610-623. https://doi.org/10.1145/3442188.3445922

Gaucher, D., Friesen, J., & Kay, A. C. (2011). Evidence That Gendered Wording in Job Advertisements Exists and Sustains Gender Inequality. *Journal of Personality and Social Psychology, 101*(1), 109-128. https://doi.org/10.1037/a0022530

Grimmer, J., & Stewart, B. M. (2013). Text as Data: The Promise and Pitfalls of Automatic Content Analysis Methods for Political Texts. *Political Analysis, 21*(3), 267-297. https://doi.org/10.1093/pan/mps028

Jurafsky, D., & Martin, J. H. (2023). *Speech and Language Processing* (3rd ed.). https://web.stanford.edu/~jurafsky/slp3/

Lauzen, M. M. (2023). *The Celluloid Ceiling: Behind-the-Scenes Employment of Women on the Top U.S. Films of 2022*. Center for the Study of Women in Television and Film. https://womenintvfilm.sdsu.edu/

---

*Stand: November 2025*