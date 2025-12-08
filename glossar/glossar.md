# Glossar – Gender Representation in Film Criticism

**Projekt:** Bechdel Test & Film Review Language  
**Stand:** Dezember 2025  
**Autorin:** Julia Dobesberger

---

## A

### Automatisierte Textanalyse
Computergestützte Verfahren zur systematischen Extraktion von Mustern, Themen und semantischen Strukturen aus großen Textkorpora. Ermöglicht skalierbare Analyse von Sprachgebrauch in Filmkritiken.

**Quelle:** Grimmer, J., & Stewart, B. M. (2013). Text as Data: The Promise and Pitfalls of Automatic Content Analysis Methods for Political Texts. *Political Analysis, 21*(3), 267-297. https://doi.org/10.1093/pan/mps028

---

## B

### Bechdel-Test
Methode zur Messung der Repräsentation weiblicher Charaktere in narrativen Medien, entwickelt 1985 von Alison Bechdel. Ein Film besteht den Test, wenn drei Kriterien erfüllt sind:

1. **Mindestens zwei benannte weibliche Charaktere** existieren im Film
2. **Diese Charaktere führen ein Gespräch miteinander** (mindestens ein Dialog)
3. **Das Gespräch dreht sich nicht um einen Mann** (keine männlichen Charaktere als Gesprächsthema)

Der Test misst strukturelle Sichtbarkeit, nicht qualitative Darstellung oder feministische Repräsentation.

**Quelle:** Bechdel, A. (1985). *Dykes to Watch Out For*. Firebrand Books.  
**Wissenschaftliche Diskussion:** Agarwal, A., Zheng, J., Kamath, S., Brudno, S., & Wallach, H. (2015). Key Female Characters in Film Have More to Talk About Besides Men: Automating the Bechdel Test. *Proceedings of NAACL-HLT 2015*, 830-840. https://doi.org/10.3115/v1/N15-1084

### Bechdel-Test-Status: Pass
Ein Film **besteht** den Bechdel-Test (Pass), wenn alle drei Kriterien erfüllt sind. Status wird in diesem Projekt als binäre Variable codiert (Pass = 1).

**Quelle:** Siehe Bechdel-Test.

### Bechdel-Test-Status: Fail
Ein Film **besteht nicht** den Bechdel-Test (Fail), wenn mindestens eines der drei Kriterien nicht erfüllt ist. Status wird als binäre Variable codiert (Fail = 0).

**Quelle:** Siehe Bechdel-Test.

---

## C

### Corpus (Korpus)
Sammlung von Texten, die für linguistische oder computergestützte Analyse systematisch zusammengestellt wurde. In diesem Projekt: User-Kommentare zu 40 Filmen aus der Bechdel Test Database.

**Quelle:** McEnery, T., & Hardie, A. (2011). *Corpus Linguistics: Method, Theory and Practice*. Cambridge University Press. https://doi.org/10.1017/CBO9780511981395

---

## E

### Emotionale Wortliste
Systematisch kategorisierte Wörter, die emotionale Zustände, Bewertungen oder affektive Reaktionen ausdrücken. Für dieses Projekt entwickelte Kategorien:

**Positive Emotion:**
- Freude: *delightful, joyful, uplifting, heartwarming*
- Begeisterung: *thrilling, exciting, compelling, captivating*
- Bewunderung: *masterful, brilliant, stunning, impressive*

**Negative Emotion:**
- Langeweile: *tedious, boring, dull, monotonous*
- Enttäuschung: *disappointing, lackluster, underwhelming*
- Ablehnung: *offensive, problematic, troubling, disturbing*

**Komplexe Emotion:**
- Ambivalenz: *bittersweet, thought-provoking, uncomfortable, challenging*

**Quelle:** Mohammad, S. M., & Turney, P. D. (2013). Crowdsourcing a Word-Emotion Association Lexicon. *Computational Intelligence, 29*(3), 436-465. https://doi.org/10.1111/j.1467-8640.2012.00460.x

---

## F

### Framing
Theoretisches Konzept aus der Kommunikationswissenschaft: Die Art und Weise, wie Information präsentiert wird, beeinflusst deren Interpretation. In Filmkritiken: Betonung bestimmter Aspekte (z.B. Action vs. Charakterentwicklung) rahmt die Bewertung.

**Quelle:** Entman, R. M. (1993). Framing: Toward Clarification of a Fractured Paradigm. *Journal of Communication, 43*(4), 51-58. https://doi.org/10.1111/j.1460-2466.1993.tb01304.x

---

## G

### Gender Bias in Sprache
Systematische Verzerrungen in der Sprachwahl, die Geschlechterstereotype reproduzieren oder verstärken. Kann in Filmkritiken z.B. durch unterschiedliche Beschreibung männlicher vs. weiblicher Charaktere manifest werden.

**Quelle:** Gaucher, D., Friesen, J., & Kay, A. C. (2011). Evidence That Gendered Wording in Job Advertisements Exists and Sustains Gender Inequality. *Journal of Personality and Social Psychology, 101*(1), 109-128. https://doi.org/10.1037/a0022530

---

## K

### Keyword-Kategorien
Thematisch gruppierte Schlüsselwörter zur systematischen Analyse von Filmkritiken. Entwickelte Kategorien für dieses Projekt:

#### 1. Gender-Bezüge
- **Weiblich explizit:** *woman, women, female, actress, heroine, girl, lady*
- **Männlich explizit:** *man, men, male, actor, hero, guy*
- **Geschlechtsneutral:** *character, protagonist, cast, ensemble, people*

#### 2. Filmische Fokus-Bereiche
- **Charakterentwicklung:** *character development, arc, depth, complexity, motivation, journey*
- **Handlung/Story:** *plot, narrative, story, storyline, script, screenplay*
- **Action/Spektakel:** *action, spectacle, effects, CGI, visual effects, explosions, stunts*
- **Schauspiel:** *performance, acting, portrayal, chemistry, ensemble*
- **Emotion/Thema:** *emotional, moving, heartfelt, powerful, resonant, themes*
- **Technische Aspekte:** *cinematography, direction, editing, sound, music, score*

#### 3. Bewertungsdimension
- **Qualität positiv:** *masterpiece, brilliant, outstanding, excellent, remarkable*
- **Qualität negativ:** *flawed, weak, disappointing, mediocre, lackluster*
- **Originalität:** *original, fresh, innovative, unique, groundbreaking, generic, formulaic*

**Quelle:** Pang, B., & Lee, L. (2008). Opinion Mining and Sentiment Analysis. *Foundations and Trends in Information Retrieval, 2*(1-2), 1-135. https://doi.org/10.1561/1500000011

### Kommentar
Nutzerkommentar aus der Bechdel Test Database, extrahiert vom Python-Script `bechdel_scraper.py`. Kommentare enthalten subjektive Meinungen, Bewertungen und Diskussionen über Filme im Kontext des Bechdel-Tests.

**Quelle:** Bechdel Test Database. (n.d.). https://bechdeltest.com

### Korrelation
Statistisches Maß für den Zusammenhang zwischen zwei Variablen. In diesem Projekt: Untersuchung des Zusammenhangs zwischen Bechdel-Test-Status und sprachlichen Mustern in Kritiken.

**Formel:** Pearson-Korrelationskoeffizient r ∈ [-1, 1]
- r > 0: Positiver Zusammenhang
- r < 0: Negativer Zusammenhang  
- r ≈ 0: Kein linearer Zusammenhang

**Quelle:** Cohen, J. (1988). *Statistical Power Analysis for the Behavioral Sciences* (2nd ed.). Routledge. https://doi.org/10.4324/9780203771587

---

## L

### LLM-Interpretation
Einsatz von Large Language Models (z.B. GPT-4, Claude) zur semantischen Kategorisierung von Texten. In diesem Projekt: Automatisierte thematische Codierung von Filmkritiken nach vordefinierten Kategorien.

**Kritische Reflexion:** LLMs können historische Bias reproduzieren und erfordern sorgfältiges Prompt-Design sowie Validierung.

**Quelle:** Ziems, C., et al. (2024). Can Large Language Models Transform Computational Social Science? *Computational Linguistics, 50*(1), 237-291. https://doi.org/10.1162/coli_a_00502

---

## N

### Natural Language Processing (NLP)
Interdisziplinäres Feld der Computerlinguistik und künstlichen Intelligenz, das sich mit der automatisierten Verarbeitung und Analyse natürlicher Sprache befasst.

**Quelle:** Jurafsky, D., & Martin, J. H. (2023). *Speech and Language Processing* (3rd ed.). https://web.stanford.edu/~jurafsky/slp3/

---

## P

### Polarity (Polarität)
Numerischer Wert, der die emotionale Ausrichtung eines Textes misst. In TextBlob: Wert zwischen -1 (maximal negativ) und +1 (maximal positiv).

**Interpretation:**
- **-1.0 bis -0.1:** Negative Stimmung
- **-0.1 bis +0.1:** Neutrale Stimmung
- **+0.1 bis +1.0:** Positive Stimmung

**Quelle:** Loria, S. (2018). *TextBlob Documentation*. https://textblob.readthedocs.io/

---

## R

### Review (Filmkritik)
Professionelle oder semi-professionelle Bewertung und Analyse eines Films. In diesem Projekt werden **User-Kommentare** aus der Bechdel Test Database analysiert, keine professionellen Reviews.

**Quelle:** Bechdel Test Database. (n.d.). https://bechdeltest.com

---

## S

### Semantische Kategorien
Thematische Gruppierungen von Textinhalten basierend auf Bedeutungsebenen. Für dieses Projekt:

1. **Fokus auf Charaktere:** Beschreibungen von Persönlichkeit, Entwicklung, Motivation
2. **Fokus auf Handlung:** Plot-Strukturen, narrative Wendungen, Storylines
3. **Fokus auf Action/Visuals:** Spektakel, visuelle Effekte, Action-Sequenzen
4. **Fokus auf Emotion/Themen:** Emotionale Tiefe, thematische Komplexität
5. **Technische Bewertung:** Regie, Kamera, Schnitt, Musik

**Quelle:** Angelehnt an: Bordwell, D., & Thompson, K. (2019). *Film Art: An Introduction* (12th ed.). McGraw-Hill Education.

### Sentiment Analysis (Sentimentanalyse)
Computergestützte Methode zur Extraktion subjektiver Information aus Texten. Ziel: Identifikation von Meinungen, Emotionen und Bewertungen.

**Quelle:** Liu, B. (2015). *Sentiment Analysis: Mining Opinions, Sentiments, and Emotions*. Cambridge University Press. https://doi.org/10.1017/CBO9781139084789

### Sentiment-Modell: TextBlob
Python-Bibliothek für NLP-Aufgaben, basierend auf NLTK und Pattern. Verwendet für Sentimentanalyse ein **lexikon-basiertes Modell** mit vortrainierten Polaritäts- und Subjektivitätswerten.

**Technische Details:**
- **Algorithmus:** Pattern Sentiment Lexicon
- **Output:** Polarity (-1 bis +1) und Subjectivity (0 bis 1)
- **Sprache:** Primär Englisch (für deutsche Texte eingeschränkt geeignet)

**Vorteile:** Einfache Implementation, interpretierbare Scores  
**Limitationen:** Kontext-Insensitivität, keine Ironie-Erkennung, begrenzte Genauigkeit

**Quelle:** 
- Loria, S. (2018). *TextBlob: Simplified Text Processing*. https://textblob.readthedocs.io/
- De Smedt, T., & Daelemans, W. (2012). Pattern for Python. *Journal of Machine Learning Research, 13*, 2063-2067. http://www.jmlr.org/papers/v13/desmedt12a.html

### Subjectivity (Subjektivität)
Numerischer Wert in TextBlob, der den Grad an persönlicher Meinung vs. objektiver Aussage misst. Wert zwischen 0 (objektiv) und 1 (subjektiv).

**Interpretation:**
- **0.0 - 0.3:** Objektiv, faktisch
- **0.3 - 0.6:** Moderat subjektiv
- **0.6 - 1.0:** Stark subjektiv, meinungsbasiert

**Quelle:** Siehe Sentiment-Modell: TextBlob.

---

## T

### Topic Modeling
Unüberwachtes maschinelles Lernverfahren zur Identifikation latenter Themen in Textsammlungen. Häufig verwendet: Latent Dirichlet Allocation (LDA).

**Quelle:** Blei, D. M., Ng, A. Y., & Jordan, M. I. (2003). Latent Dirichlet Allocation. *Journal of Machine Learning Research, 3*, 993-1022. http://www.jmlr.org/papers/v3/blei03a.html

---

## W

### Word Count (Wortanzahl)
Quantitatives Maß für die Länge eines Textes, berechnet durch Tokenisierung. In diesem Projekt: Anzahl der Wörter in einem Kommentar oder einer Kritik.

**Quelle:** Standardmetrik in Korpuslinguistik, siehe McEnery & Hardie (2011).

---

## Literaturverzeichnis (vollständig)

Agarwal, A., Zheng, J., Kamath, S., Brudno, S., & Wallach, H. (2015). Key Female Characters in Film Have More to Talk About Besides Men: Automating the Bechdel Test. *Proceedings of NAACL-HLT 2015*, 830-840. https://doi.org/10.3115/v1/N15-1084

Bechdel, A. (1985). *Dykes to Watch Out For*. Firebrand Books.

Blei, D. M., Ng, A. Y., & Jordan, M. I. (2003). Latent Dirichlet Allocation. *Journal of Machine Learning Research, 3*, 993-1022. http://www.jmlr.org/papers/v3/blei03a.html

Bordwell, D., & Thompson, K. (2019). *Film Art: An Introduction* (12th ed.). McGraw-Hill Education.

Cohen, J. (1988). *Statistical Power Analysis for the Behavioral Sciences* (2nd ed.). Routledge. https://doi.org/10.4324/9780203771587

De Smedt, T., & Daelemans, W. (2012). Pattern for Python. *Journal of Machine Learning Research, 13*, 2063-2067. http://www.jmlr.org/papers/v13/desmedt12a.html

Entman, R. M. (1993). Framing: Toward Clarification of a Fractured Paradigm. *Journal of Communication, 43*(4), 51-58. https://doi.org/10.1111/j.1460-2466.1993.tb01304.x

Gaucher, D., Friesen, J., & Kay, A. C. (2011). Evidence That Gendered Wording in Job Advertisements Exists and Sustains Gender Inequality. *Journal of Personality and Social Psychology, 101*(1), 109-128. https://doi.org/10.1037/a0022530

Grimmer, J., & Stewart, B. M. (2013). Text as Data: The Promise and Pitfalls of Automatic Content Analysis Methods for Political Texts. *Political Analysis, 21*(3), 267-297. https://doi.org/10.1093/pan/mps028

Jurafsky, D., & Martin, J. H. (2023). *Speech and Language Processing* (3rd ed.). https://web.stanford.edu/~jurafsky/slp3/

Liu, B. (2015). *Sentiment Analysis: Mining Opinions, Sentiments, and Emotions*. Cambridge University Press. https://doi.org/10.1017/CBO9781139084789

Loria, S. (2018). *TextBlob: Simplified Text Processing*. https://textblob.readthedocs.io/

McEnery, T., & Hardie, A. (2011). *Corpus Linguistics: Method, Theory and Practice*. Cambridge University Press. https://doi.org/10.1017/CBO9780511981395

Mohammad, S. M., & Turney, P. D. (2013). Crowdsourcing a Word-Emotion Association Lexicon. *Computational Intelligence, 29*(3), 436-465. https://doi.org/10.1111/j.1467-8640.2012.00460.x

Pang, B., & Lee, L. (2008). Opinion Mining and Sentiment Analysis. *Foundations and Trends in Information Retrieval, 2*(1-2), 1-135. https://doi.org/10.1561/1500000011

Ziems, C., et al. (2024). Can Large Language Models Transform Computational Social Science? *Computational Linguistics, 50*(1), 237-291. https://doi.org/10.1162/coli_a_00502

---

**Zitiervorschlag (APA):**  
Dobesberger, J. (2025, Dezember). *Glossar – Gender Representation in Film Criticism.* https://github.com/juliad-g/Gender-Representation-in-Film.git

*Autorin: Julia Dobesberger*  
*Stand: Dezember 2025*