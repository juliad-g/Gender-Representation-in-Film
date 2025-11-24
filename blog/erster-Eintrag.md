# Bechdel Test & Film Review Language

**Stand:** November 2025  
**Autorin:** Julia Dobesberger

---

## Forschungsüberblick

Dieses Projekt untersucht, ob sich sprachliche Muster in professionellen Filmkritiken systematisch nach Bechdel-Test-Status unterscheiden. Der Bechdel-Test aus dem Jahr 1985 prüft Filme anhand drei einfacher Kriterien:

1. Mindestens zwei benannte weibliche Charaktere
2. Diese führen ein Gespräch miteinander
3. Das Gespräch dreht sich nicht um einen Mann

Obwohl der Test keine Aussagen über filmische Qualität oder komplexe feministische Darstellung trifft, bietet er einen klaren Indikator für strukturelle Sichtbarkeitsprobleme weiblicher Figuren in Medien.

---

## Zwei Beispiele: Pass vs. Fail

Um die Funktionsweise des Bechdel-Tests zu verdeutlichen, hier zwei konkrete Filmbeispiele aus unterschiedlichen Genres:

### PASS: [Thunderbolts* (2025)](../films/pass/thunderbolts.html)

**Genre:** Action, Superhero  
**Jahr:** 2025

**Warum Pass?**
- **Yelena Belova** und **Ava Starr** sind beide benannte weibliche Charaktere
- Sie sprechen miteinander über ihre **Mission und Vergangenheit**
- Das Gespräch dreht sich nicht um männliche Charaktere

---

### FAIL: [Snow White and the Huntsman (2012)](films/fail/snowwhite.html)

**Genre:** Fantasy, Adventure  
**Jahr:** 2012

**Warum Fail?**
- **Snow White** und die **böse Königin Ravenna** haben keine gemeinsame Szene
- Königin Ravenna spricht hauptsächlich über den **Huntsman** (männliche Figur)
- Keine bedeutende Konversation zwischen benannten weiblichen Charakteren ohne männlichen Bezug

---

**Wichtig:** Selbst Filme mit starken weiblichen Hauptrollen können den Bechdel-Test nicht bestehen, wenn ihre Gespräche sich primär um männliche Charaktere drehen. Umgekehrt kann ein Film den Test bestehen und trotzdem problematische Gender-Darstellungen enthalten.

---

## Datenbasis

| Kategorie | Beschreibung |
|-----------|--------------|
| **Format** | Film-Metadaten (Titel, Jahr, Genre, Bechdel-Status) + Review-Texte (Rotten Tomatoes Critics Consensus) |
| **Quellen** | Bechdel Test Database → Filmauswahl<br>Rotten Tomatoes → Kritiken |
| **Zeitraum** | 2010–2023 |
| **Umfang** | 40 Filme: 20 **Pass** / 20 **Fail** |
| **Datenhaltung** | Strukturierte Google Sheets-Tabellen |

---

## Aufbereitungsbedarf

- Konsolidierung der Metadaten
- LLM-gestützte thematische Kategorisierung der Review-Texte
- Quantitative und qualitative Auswertung

---

## Projektkontext

| Forschungsfeld | Relevanz |
|----------------|----------|
| **Digital Humanities** | Computergestützte Textanalyse eröffnet neue Perspektiven auf kulturelle Inhalte |
| **Feminist Film Studies** | Untersuchung von Gender-Bias in Medienkritik |
| **Natural Language Processing** | Automatisierte Analyse von Framing-Strategien |

Das Projekt knüpft an Forschung zu **Media Framing, Stereotypisierung und Gendered Value Attribution** an. Moderne LLMs ermöglichen die Skalierung solcher Analysen, erfordern jedoch kritische Reflexion, da sie bestehende sprachliche Bias reproduzieren können.

---

## Forschungsfrage

> **Unterscheidet sich die sprachliche Rahmung von Filmen in professionellen Reviews je nach Bechdel-Test-Status?**

### Hypothese

**Bechdel-Pass-Reviews** legen stärker den Fokus auf:
- Charakterentwicklung
- Schauspiel
- Narrative Tiefe
- Emotionale Komplexität

**Bechdel-Fail-Reviews** betonen häufiger:
- Action und Spektakel
- Visuelle Effekte
- Technische Aspekte
- Pace und Spannung

Die Annahmen orientieren sich an Studien zur Genderkodierung in Bewertungssprache.

---

## Geplanter Analyseansatz

### Datenvorbereitung

Konsolidierung aller Filmdaten in Google Sheets mit folgender Struktur:

```
Titel | Jahr | Status | Genre | Review-Text
```

### LLM-gestützte Codierung

Kategorisierung der Reviews nach:
- **Fokus:** Charakter, Handlung, Action/Visuals, Romantik
- **Tonalität:** positiv / negativ
- **Gender-Darstellung:** Explizite Erwähnung von Geschlechterrollen

### Textanalytische Verfahren

- Keyword- und Topic-Analysen
- Sentiment- und Framing-Analysen
- Vergleich Bechdel-Pass vs. Bechdel-Fail

---

## Limitationen

| Risiko | Kommentar |
|--------|-----------|
| **Kleines Sample (n=40)** | Eingeschränkte Generalisierbarkeit der Ergebnisse |
| **Platform Bias** | Rotten Tomatoes repräsentiert primär anglophone Mainstream-Kritik |
| **LLM Bias** | Sprachmodelle können historische Diskriminierungsstrukturen reproduzieren |
| **Bechdel-Test-Normativität** | Misst nur ein Minimalmaß weiblicher Präsenz, nicht Qualität feministischer Darstellung |

Diese Einschränkungen werden transparent diskutiert und in der Methodik reflektiert.

---

## Zwischenfazit

Die computergestützte Analyse macht historische Gender-Bias in professioneller Filmkritik sichtbar und eröffnet Perspektiven für skalierbare, reproduzierbare Studien zur feministischen Medienforschung. Sie zeigt, dass schon minimale strukturelle Kriterien wie der Bechdel-Test wertvolle Hinweise auf tiefere sprachliche Muster liefern können.

Die Beispiele von **Thunderbolts*** (Pass) und **Snow White and the Huntsman** (Fail) verdeutlichen, dass der Test unabhängig von Budget, Star-Power oder filmischer Qualität funktioniert. Er erfasst eine grundlegende strukturelle Dimension: Sprechen Frauen im Film miteinander über etwas anderes als Männer?

---

**Zitiervorschlag (APA):**  

Dobesberger, J. (2025, November). *Gender Representation in Film Criticism.* [https://github.com/juliad-g/Gender-Representation-in-Film.git](https://github.com/juliad-g/Gender-Representation-in-Film.git)

*Autorin: Julia Dobesberger*  
*Stand: November 2025*
