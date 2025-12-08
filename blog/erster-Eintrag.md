# Bechdel-Test & Filmkritiksprache

**Stand:** Dezember 2025  
**Autorin:** Julia Dobesberger

---

## Forschungsüberblick

Dieses Projekt untersucht, ob sich sprachliche Muster in professionellen Filmkritiken systematisch nach Bechdel-Test-Status unterscheiden. Der [Bechdel-Test](https://bechdeltest.com) aus dem Jahr 1985 prüft Filme anhand drei Kriterien:

1. **Mindestens zwei benannte weibliche Charaktere** existieren im Film
2. **Diese Charaktere führen ein Gespräch miteinander**
3. **Das Gespräch dreht sich nicht um einen Mann**

Der Test misst strukturelle Sichtbarkeit weiblicher Figuren, nicht filmische Qualität oder komplexe feministische Darstellung.

**Quelle:** Bechdel Test Database. (n.d.). https://bechdeltest.com

---

## Beispiele: Pass vs. Fail

### PASS: Thunderbolts* (2025)

**Genre:** Action, Superhero  
**Jahr:** 2025

**Warum Pass?**
- Yelena Belova und Ava Starr sind benannte weibliche Charaktere
- Sie sprechen über ihre Mission und Vergangenheit
- Das Gespräch bezieht sich nicht auf männliche Charaktere

**Quelle:** Bechdel Test Database. (n.d.) (https://bechdeltest.com/view/11689/thunderbolts*/)

---

### FAIL: Captain America: Brave New World (2025)

**Genre:** Action, Superhero  
**Jahr:** 2025

**Warum Fail?**
- Weibliche Charaktere existieren im Film
- Sie führen keine bedeutende Konversation miteinander
- Daher keine Konversation ohne männlichen Bezug möglich

**Quelle:** Bechdel Test Database. (n.d.) (https://bechdeltest.com/view/11610/captain_america:_brave_new_world/)

---

**Wichtig:** Selbst Filme mit weiblichen Hauptrollen können den Test nicht bestehen, wenn sie keine Gespräche miteinander führen. Umgekehrt kann ein Film den Test bestehen und trotzdem problematische Gender-Darstellungen enthalten.

**Quelle:** Agarwal, A., Zheng, J., Kamath, S., Brudno, S., & Wallach, H. (2015). *Key Female Characters in Film Have More to Talk About Besides Men.* Proceedings of NAACL-HLT 2015, 830–840. (https://doi.org/10.3115/v1/N15-1084) • [Lokale PDF](/sources/Agarwal_etal2015.pdf)


---

## Datenbasis

| Kategorie | Beschreibung |
|-----------|--------------|
| **Format** | Film-Metadaten (Titel, Jahr, Genre, Bechdel-Status) + User-Kommentare (Bechdel Test Database) |
| **Quelle** | Bechdel Test Database → Filmauswahl + User-Kommentare |
| **Zeitraum** | 2010–2025 |
| **Umfang** | circa 40 Filme: 20 Pass / 20 Fail |
| **Datenhaltung** | Google Sheets + CSV-Export |
| **Extraktion** | Mit Element Information jedes Jahr speichern als html Datei + für jeden Film die URLS speichern, dann mit Python Web Scraper [Python Scraper von URLS](/bechdel/scrape_from_urls.py)| [Python Scraper von Filmen](/bechdel/scrape_movies.py)|

**Quelle:**
- Bechdel Test Database. (n.d.). https://bechdeltest.com

---

## Projektkontext

Das Projekt verbindet drei Forschungsfelder:

**Digital Humanities:** Computergestützte Textanalyse ermöglicht neue Perspektiven auf kulturelle Inhalte.

**Feminist Film Studies:** Untersuchung von Gender-Bias in Medienkritik.

**Natural Language Processing:** Automatisierte Analyse von Framing-Strategien.

Das Projekt knüpft an Forschung zu Media Framing, Stereotypisierung und Gendered Value Attribution an. Moderne LLMs ermöglichen die Skalierung solcher Analysen, erfordern jedoch kritische Reflexion, da sie bestehende sprachliche Bias reproduzieren können.

---

## Forschungsfrage

**Unterscheidet sich die sprachliche Rahmung von Filmen in User-Kommentaren je nach Bechdel-Test-Status?**

### Hypothese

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

**Quelle:**  Jennifer O’Meara (2016) What “The Bechdel Test” doesn’t tell us: examining
women’s verbal and vocal (dis)empowerment in cinema, Feminist Media Studies, 16:6,
S. 1120–1134,(http://dx.doi.org/10.1080/14680777.2016.1234239) [LINK PDF](/sources/What_The_Bechdel_Test_Doesnt_Tell_Us_Exa.pdf)

- Das ist ein peer-reviewter Fachaufsatz in einer sozialwissenschaftlichen Zeitschrift. Er ist für meine Forschungsfrage besonders wertvoll, weil er genau das Problem thematisiert, dass der Bechdel-Test nichts über die Art und Qualität weiblicher Redeanteile aussagt. Daraus kann über reine „Pass/Fail“-Kategorisierung hinaus auf sprachliche Rahmung/Kommentarinhalte geschaut werden.

---

## Analyseansatz

### 1. Datenvorbereitung

Konsolidierung in Google Sheets mit Struktur:

```
Titel | Jahr | Status | Genre | User_Comments
```

### 2. LLM-gestützte Codierung

Kategorisierung nach:
- **Fokus:** Charakter, Handlung, Action/Visuals, Emotion
- **Tonalität:** Positiv / Negativ
- **Gender-Darstellung:** Explizite Erwähnung von Geschlechterrollen

**Quelle:** White, J., et al. (2023). A Prompt Pattern Catalog to Enhance Prompt Engineering with ChatGPT. *arXiv preprint*. https://arxiv.org/abs/2302.11382 [LINK PDF](/sources/A_Prompt_Pattern.pdf)

### 3. Textanalytische Verfahren

- Keyword-Analyse
- Topic Modeling
- Sentiment-Analyse (TextBlob)
- Framing-Analyse

**Quelle:** Blei, D. M., Ng, A. Y., & Jordan, M. I. (2003). Latent Dirichlet Allocation. *Journal of Machine Learning Research, 3*, 993-1022. http://www.jmlr.org/papers/v3/blei03a.html [LINK PDF](/sources/Latent_Dirichlet_Allocation.pdf)

### 4. Sprach Verarbeitung
- weitere Informationen
- zum suchen

**Quelle** Jurafsky, D., & Martin, J. H. (2023). *Speech and Language Processing* (3rd ed.). https://web.stanford.edu/~jurafsky/slp3/

---

## Limitationen

| Risiko | Konsequenz |
|--------|-----------|
| **Kleines Sample (n=40)** | Eingeschränkte Generalisierbarkeit |
| **Platform Bias** | Bechdel Test Database repräsentiert primär engagierte Community-Mitglieder |
| **LLM Bias** | Reproduktion historischer Diskriminierungsstrukturen möglich |
| **Bechdel-Test-Normativität** | Misst nur Minimalpräsenz, nicht Qualität feministischer Darstellung |
| **User-Kommentar-Qualität** | Variiert stark; nicht professionell redigiert wie Filmkritiken |

**Quelle:** Bender, E. M., et al. (2021). On the Dangers of Stochastic Parrots: Can Language Models Be Too Big? *Proceedings of FAccT 2021*, 610-623. https://doi.org/10.1145/3442188.3445922

---

## Literaturverzeichnis

Agarwal, A., Zheng, J., Kamath, S., Brudno, S., & Wallach, H. (2015). Key Female Characters in Film Have More to Talk About Besides Men: Automating the Bechdel Test. *Proceedings of NAACL-HLT 2015*, 830-840. https://doi.org/10.3115/v1/N15-1084

Bechdel Test Database. (n.d.). https://bechdeltest.com

Bechdel Test Database. (n.d.) (https://bechdeltest.com/view/11689/thunderbolts*/)

Bechdel Test Database. (n.d.) (https://bechdeltest.com/view/11610/captain_america:_brave_new_world/)

Bender, E. M., et al. (2021). On the Dangers of Stochastic Parrots: Can Language Models Be Too Big? *Proceedings of FAccT 2021*, 610-623. https://doi.org/10.1145/3442188.3445922

Blei, D. M., Ng, A. Y., & Jordan, M. I. (2003). Latent Dirichlet Allocation. *Journal of Machine Learning Research, 3*, 993-1022. http://www.jmlr.org/papers/v3/blei03a.html

Jurafsky, D., & Martin, J. H. (2023). *Speech and Language Processing* (3rd ed.). https://web.stanford.edu/~jurafsky/slp3/

White, J., et al. (2023). A Prompt Pattern Catalog to Enhance Prompt Engineering with ChatGPT. *arXiv preprint*. https://arxiv.org/abs/2302.11382

---

**Zitiervorschlag (APA):**  
Dobesberger, J. (2025, Dezember). *Bechdel-Test & Filmkritiksprache.* https://github.com/juliad-g/Gender-Representation-in-Film.git

*Autorin: Julia Dobesberger*  
*Stand: Dezember 2025*