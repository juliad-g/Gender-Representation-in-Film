# Forschungsblog: Gender Representation in Film Criticism

## Projektübersicht

Dieses Projekt untersucht, ob sich sprachliche Muster in professionellen Filmkritiken systematisch nach Bechdel-Test-Status unterscheiden.

**Forschungsfrage:** Fokussieren Reviews von Bechdel-Pass-Filmen stärker auf Charakterentwicklung und Dialoge, während Fail-Film-Reviews eher Action, Explosionen und visuelle Effekte betonen?

## Der Bechdel-Test

Der Bechdel-Test (1985) prüft drei simple Kriterien:
1. Gibt es mindestens zwei benannte weibliche Charaktere?
2. Sprechen sie miteinander?
3. Über etwas anderes als einen Mann?

## Datenbasis

- **Umfang:** 40 Filme (20 Pass / 20 Fail)
- **Zeitraum:** 2010-2023
- **Quellen:** Bechdel Test Database, Rotten Tomatoes
- **Methode:** LLM-gestützte Textanalyse mit Claude (Anthropic)

## Technologie-Stack

- **Frontend:** HTML5, CSS3, Bootstrap 5, JavaScript
- **LLM:** Claude API für Textanalyse
- **Datenhaltung:** Google Sheets
- **Visualisierung:** Chart.js, D3.js
- **Hosting:** GitHub Pages

## Projektstruktur

```
/
├── index.html              # Hauptseite
├── styles.css              # Globale Styles
├── header.html             # Header-Komponente
├── footer.html             # Footer-Komponente
├── proposal.html           # Projektkonzept
├── /blog/                  # Blog-Einträge
│   ├── erster-Eintrag.html
│   ├── erster-Eintrag.md
├── /diary/                 # Prompt Engineering Journal
│   └── diary.html
├── /films/                 # Filmseiten (geplant)
│   ├── /fail/
│   ├──── snowwhite.html
│   ├── /pass/
│   └──── thunderbolts.html
Fokus (geplant)
│   ├── datenaufbereitung.html
│   ├── prompt-engineering.html
│   ├── visualisierung.html
│   └── forschungsrelevanz.html
└── /img/                   # Bilder und Assets
```

## Blog-Einträge

1. **Projektübersicht** - Forschungsfrage, Datenbasis, methodischer Ansatz
2. **Datenaufbereitung** - Herausforderungen bei der Filmauswahl und Review-Extraktion
3. **Prompt Engineering** - LLM-gestützte Kategorisierung von Filmkritiken
4. **Visualisierungskonzept** - Geplante interaktive Diagramme und Charts
5. **Forschungsrelevanz** - Einbettung in Digital Humanities und Feminist Film Studies

## Installation & Lokale Entwicklung

```bash
# Repository klonen
git clone https://github.com/juliad-g/Gender-Representation-in-Film.git

# In Verzeichnis wechseln
cd Gender-Representation-in-Film

# Mit lokaler Entwicklungsserver starten (z.B. Python)
python -m http.server 8000

# Im Browser öffnen
# http://localhost:8000
```

## Deployment auf GitHub Pages

1. Repository auf GitHub pushen
2. In Repository Settings > Pages
3. Source: Deploy from branch
4. Branch: main / root
5. Save

Die Seite ist dann verfügbar unter:
`https://juliad-g.github.io/Gender-Representation-in-Film/`

## Meilensteine

- [x] **Phase 1:** Projektkonzept und Website-Struktur (November 2025)
- [ ] **Phase 2:** Datensammlung und LLM-Analyse (Dezember 2025)
- [ ] **Phase 3:** Visualisierungen implementieren (Januar 2026)
- [ ] **Phase 4:** Finalisierung und Publikation (Januar 2026)

## Limitationen

- **Kleines Sample (n=40):** Eingeschränkte Generalisierbarkeit
- **Platform Bias:** Rotten Tomatoes repräsentiert primär anglophone Mainstream-Kritik
- **LLM Bias:** Sprachmodelle können historische Diskriminierungsstrukturen reproduzieren
- **Bechdel-Test-Normativität:** Misst nur Minimalmaß weiblicher Präsenz, nicht Qualität

Diese Einschränkungen werden in der Methodik transparent diskutiert.

## Zitation

```
Dobesberger, J. (2025). Gender Representation in Film Criticism: 
Bechdel Test & Film Review Language. 
https://github.com/juliad-g/Gender-Representation-in-Film
```

## Lizenz

Dieses Projekt ist für akademische Zwecke frei verfügbar. Bitte zitieren Sie bei Verwendung.

## Kontakt

Julia Dobesberger  
[GitHub](https://github.com/juliad-g)

## Prompt Engineering Journal

Alle verwendeten Prompts und KI-Interaktionen sind dokumentiert in `/diary/diary.html` - transparent nachvollziehbar für Reproduzierbarkeit und kritische Reflexion.

---

*Erstellt im Rahmen des Kurses "Angewandte Generative KI und Prompt Engineering im Forschungsprojektmanagement"*
