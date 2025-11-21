# Bechdel Test & Film Review Language  
## Gender Representation in Film Criticism

### Forschungsüberblick
Dieses Projekt untersucht, ob sich sprachliche Muster in professionellen Filmkritiken systematisch nach **Bechdel-Test-Status** unterscheiden. Der Bechdel-Test (1985) prüft Filme anhand drei einfacher Kriterien:

1. Mindestens zwei benannte weibliche Charaktere  
2. Diese führen ein Gespräch miteinander  
3. Das Gespräch dreht sich nicht um einen Mann  

Obwohl der Test keine Aussagen über filmische Qualität oder komplexe feministische Darstellung trifft, bietet er einen klaren Indikator für strukturelle Sichtbarkeitsprobleme weiblicher Figuren in Medien.

---

### Datenbasis

| Kategorie | Beschreibung |
|----------|--------------|
| **Format** | Film-Metadaten (Titel, Jahr, Genre, Bechdel-Status) + Review-Texte (Rotten Tomatoes Critics Consensus) |
| **Quellen** | Bechdel Test Database → Filmauswahl<br>Rotten Tomatoes → Kritiken |
| **Zeitraum** | 2010–2023 |
| **Umfang** | 40 Filme: 20 **Pass** / 20 **Fail** |
| **Datenhaltung** | Strukturierte Google Sheets-Tabellen |

**Aufbereitungsbedarf:**
- Konsolidierung der Metadaten  
- LLM-gestützte thematische Kategorisierung der Review-Texte  
- Quantitative und qualitative Auswertung

---

### Projektkontext

| Forschungsfeld | Relevanz |
|---|---|
| Digital Humanities | Computergestützte Textanalyse eröffnet neue Perspektiven auf kulturelle Inhalte |
| Feminist Film Studies | Untersuchung von Gender-Bias in Medienkritik |
| Natural Language Processing | Automatisierte Analyse von Framing-Strategien |

Das Projekt knüpft an Forschung zu **Media Framing, Stereotypisierung und Gendered Value Attribution** an. Moderne LLMs ermöglichen die **Skalierung solcher Analysen**, erfordern jedoch kritische Reflexion, da sie bestehende sprachliche Bias reproduzieren können.

---

### Forschungsfrage

> **Unterscheidet sich die sprachliche Rahmung von Filmen in professionellen Reviews je nach Bechdel-Test-Status?**

**Hypothese:**  
- **Bechdel-Pass-Reviews** legen stärker den Fokus auf Charakterentwicklung, Schauspiel und narrative Tiefe  
- **Bechdel-Fail-Reviews** betonen häufiger Action, visuelle Effekte und technische Aspekte  

Die Annahmen orientieren sich an Studien zur **Genderkodierung in Bewertungssprache**.

---

### Geplanter Analyseansatz

**Datenvorbereitung**
- Konsolidierung aller Filmdaten in Google Sheets  
  → Spalten: *Titel | Jahr | Status | Genre | Review-Text*

**LLM-gestützte Codierung**
- Kategorisierung nach:
  - Fokus: *Charakter*, *Handlung*, *Action/Visuals*, *Romantik*  
  - Tonalität: *positiv / negativ*  
  - Darstellung von Geschlechterrollen

**Textanalytische Verfahren**
- Keyword- und Topic-Analysen  
- Sentiment- und Framing-Analysen  
- Vergleich Bechdel-Pass vs. Bechdel-Fail

---

### Limitationen

| Risiko | Kommentar |
|---|---|
| **Kleines Sample (n=40)** | Eingeschränkte Generalisierbarkeit |
| **Platform Bias** | Rotten Tomatoes repräsentiert primär anglophone Mainstream-Kritik |
| **LLM Bias** | Sprachmodelle können historische Diskriminierungsstrukturen reproduzieren |
| **Bechdel-Test-Normativität** | Misst nur ein Minimalmaß weiblicher Präsenz, nicht Qualität feministischer Darstellung |

Diese Einschränkungen werden transparent diskutiert und in der Methodik reflektiert.

---

### Zwischenfazit
Die computergestützte Analyse macht historische **Gender-Bias** in professioneller Filmkritik sichtbar und eröffnet Perspektiven für **skalierbare, reproduzierbare Studien** zur feministischen Medienforschung. Sie zeigt, dass schon minimale strukturelle Kriterien wie der Bechdel-Test wertvolle Hinweise auf tiefere sprachliche Muster liefern können.

---

**Zitiervorschlag (APA):**  

Dobesberger, J. (2025, November). *Gender Representation in Film Criticism.* [https://dhcraft.org/excellence/blog/System1-42/](https://dhcraft.org/excellence/blog/System1-42/)

---

*Autorin: [Julia Dobesberger]*  
*Stand: November 2025*
