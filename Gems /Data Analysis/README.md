# Data Science – Learning Roadmap

Roadmap de învățare care pornește de la fundamentele Python și ajunge la Data Analysis, apoi la Machine Learning și Data Science.

## Cuprins

1. [Ce este Data Science?](#1-ce-este-data-science)
2. [Data Science vs. Data Analysis](#2-data-science-vs-data-analysis)
3. [Learning Roadmap – Python to Data Analysis](#3-learning-roadmap--python-to-data-analysis)
4. [Skills Acquired – Data Analysis](#4-skills-acquired--data-analysis)
5. [Next Step – Machine Learning](#5-next-step--machine-learning)
6. [Recommended Learning Path](#6-recommended-learning-path)
7. [Ciclul unei analize de date](#7-ciclul-unei-analize-de-date)
8. [Final Goal](#8-final-goal)

---

## 1. Ce este Data Science?

Data Science este un domeniu interdisciplinar care utilizează programarea, statistica, matematica și Machine Learning pentru a analiza date, a descoperi tipare și a obține informații utile pentru luarea deciziilor.

Data Science include mai multe ramuri:

* Data Analysis
* Data Visualization
* Statistics & Probability
* Machine Learning (din care face parte și Deep Learning)
* Predictive Modeling

**Domenii apropiate:** *Data Engineering* (construirea și întreținerea pipeline-urilor și a infrastructurii de date) lucrează în strânsă legătură cu Data Science, dar este considerat un domeniu distinct.

---

## 2. Data Science vs. Data Analysis

Data Analysis este o componentă importantă a Data Science. Aceasta se concentrează pe examinarea și interpretarea datelor existente pentru identificarea tendințelor, tiparelor și informațiilor relevante.

**Exemple de activități:**

* Analiza vânzărilor unei companii.
* Identificarea produselor cele mai profitabile.
* Analiza comportamentului clienților.
* Identificarea tendințelor dintr-un set de date.
* Crearea rapoartelor și vizualizărilor.

Data Science merge mai departe și utilizează modele statistice și algoritmi de Machine Learning pentru a face predicții pe baza datelor.

| | Data Analysis | Data Science |
|---|---|---|
| Întrebare tipică | „Ce s-a întâmplat și de ce?" | „Ce se va întâmpla?" |
| Date | Existente, de obicei structurate | Structurate și nestructurate |
| Instrumente | Python, SQL, Excel, BI | Python, ML, statistică avansată |
| Rezultat | Rapoarte, grafice, concluzii | Modele predictive, sisteme automate |

---

## 3. Learning Roadmap – Python to Data Analysis

Ordinea recomandată pentru a ajunge la Data Analysis folosind Python. Pașii 3 și 4 se pot face în paralel.

### Step 0 – Mediul de lucru

Înainte de prima linie de cod, e util să ai uneltele de bază configurate.

**Subiecte:**

* Instalarea Python 3 și a unui editor (VS Code)
* `pip` și medii virtuale (`venv`)
* Jupyter Notebook / JupyterLab
* Git & GitHub (versionarea codului)
* Linia de comandă (comenzi de bază)

**Obiectiv:** Un mediu de lucru funcțional și reproductibil.

### Step 1 – Python Fundamentals

Înainte de analiza datelor, este important să înțelegem bazele limbajului Python.

**Subiecte:**

* Variables & Data Types
* Strings & Numbers
* Lists, Tuples, Sets & Dictionaries
* Conditional Statements (`if`, `else`)
* Loops (`for`, `while`)
* Functions
* List Comprehensions
* Modules & Packages
* File Handling
* Exception Handling

**Obiectiv:** Dobândirea cunoștințelor necesare pentru scrierea și înțelegerea codului Python.

**Mini-proiect:** un program în linia de comandă (de exemplu un catalog de note sau un manager de cheltuieli) care salvează datele într-un fișier.

### Step 2 – NumPy

NumPy este o bibliotecă Python utilizată pentru calcule numerice și manipularea eficientă a array-urilor.

**Subiecte:**

* NumPy Arrays (`ndarray`, `shape`, `dtype`)
* Array Creation
* Array Indexing & Slicing (view vs. copie)
* Array Operations
* Mathematical Functions
* Broadcasting
* Statistical Functions
* Boolean Masking

**Obiectiv:** Înțelegerea operațiilor numerice și manipularea eficientă a datelor.

**Mini-proiect:** analiza notelor unei grupe de studenți (medii, procente de promovare, normalizare) folosind doar NumPy.

### Step 3 – Pandas

Pandas este una dintre cele mai importante biblioteci Python pentru Data Analysis.

**Subiecte:**

* Series & DataFrames
* Reading CSV and Excel Files
* Data Selection & Filtering (`loc`, `iloc`, condiții)
* Data Sorting
* Handling Missing Values
* Removing Duplicates
* Data Cleaning
* GroupBy & Aggregation
* Merging & Joining DataFrames
* Exporting Data

**Obiectiv:** Învățarea manipulării, organizării și curățării seturilor de date.

**Mini-proiect:** curățarea și pregătirea unui set de date real, cu valori lipsă și duplicate (Kaggle sau date publice, de exemplu data.gov.ro).

### Step 3b – SQL Fundamentals (în paralel cu Pandas)

SQL este utilizat pentru extragerea și manipularea datelor din bazele de date relaționale și este cea mai cerută abilitate în joburile de data analyst. Se învață bine alături de Pandas, deoarece conceptele se corespund:

| SQL | Pandas |
|---|---|
| `WHERE` | filtrare booleană / `query()` |
| `ORDER BY` | `sort_values()` |
| `GROUP BY` + funcții de agregare | `groupby().agg()` |
| `JOIN` | `merge()` |

**Subiecte:**

* SELECT & FROM
* WHERE
* ORDER BY
* GROUP BY
* HAVING
* JOIN
* Aggregate Functions
* Subqueries

**Obiectiv:** Dobândirea abilităților necesare pentru lucrul cu date stocate în baze de date.

### Step 4 – Data Visualization & Exploratory Data Analysis (EDA)

Vizualizarea și EDA se învață împreună, deoarece analiza exploratorie se face în mare parte prin grafice.

**Biblioteci:**

* Matplotlib
* Seaborn

**Subiecte – vizualizare:**

* Line Charts
* Bar Charts
* Histograms
* Scatter Plots
* Box Plots
* Heatmaps
* Correlation Matrices

**Subiecte – analiză:**

* Exploratory Data Analysis (EDA)
* Descriptive Statistics (medie, mediană, abatere standard, percentile)
* Data Distribution
* Correlation Analysis (corelație ≠ cauzalitate)
* Identifying Trends & Patterns
* Outlier Detection
* Data Interpretation

**Obiectiv:** Extragerea informațiilor relevante din date și transformarea lor în reprezentări vizuale ușor de interpretat.

### Step 5 – Proiect de Data Analysis și comunicarea rezultatelor

Aici se leagă toate cunoștințele de până acum într-un proiect complet, de la întrebare la concluzii.

**Etape ale proiectului:**

1. Formularea unei întrebări de business sau de cercetare
2. Colectarea și încărcarea datelor (CSV, SQL)
3. Curățare și pregătire (Pandas)
4. EDA și vizualizări
5. Concluzii și recomandări
6. Prezentarea rezultatelor (notebook, raport sau dashboard)

**Subiecte suplimentare:**

* Data Storytelling (cum comunici rezultatele unui public non-tehnic)
* Documentarea proiectului (`README.md`, notebook-uri clare)
* Opțional: instrument BI (Power BI sau Tableau)

**Obiectiv:** Un proiect de portofoliu publicat pe GitHub.

---

## 4. Skills Acquired – Data Analysis

După parcurgerea acestor etape, ar trebui să poți:

* Programa în Python.
* Lucra cu un mediu de dezvoltare, Jupyter și Git.
* Manipula date folosind NumPy și Pandas.
* Importa și exporta fișiere CSV și Excel.
* Curăța și pregăti seturi de date.
* Extrage și combina date folosind SQL.
* Realiza Exploratory Data Analysis (EDA).
* Calcula statistici descriptive.
* Identifica tendințe, corelații și outlieri.
* Crea grafice și vizualizări.
* Interpreta și comunica rezultatele unei analize.

---

## 5. Next Step – Machine Learning

După consolidarea competențelor de Data Analysis, următorul pas către Data Science este Machine Learning. Înainte de el, este nevoie de o bază mai solidă de statistică și matematică.

### Step 6 – Statistics & Probability (inferențială) și Linear Algebra

**Subiecte:**

* Probabilități și distribuții (normală, binomială)
* Teorema lui Bayes
* Intervale de încredere
* Teste de ipoteză (t-test, chi-pătrat, p-value)
* Regresie liniară (aspect statistic)
* Linear Algebra (vectori, matrici, produs matriceal) – fundamente
* Analiză matematică de bază (derivate, gradient)

**Obiectiv:** Înțelegerea fundamentelor matematice pe care se bazează modelele de Machine Learning.

### Step 7 – Machine Learning

**Subiecte de studiat:**

* Scikit-learn
* Supervised Learning: Regression, Classification
* Unsupervised Learning: Clustering
* Model Training & Evaluation (train/test split, cross-validation, metrici)
* Overfitting & Underfitting
* Feature Engineering
* Predictive Modeling

**Obiectiv:** Construirea modelelor care pot identifica tipare și realiza predicții pe baza datelor.

**Mini-proiect:** un model de predicție end-to-end (de exemplu prețul unei locuințe sau clasificarea clienților), evaluat corect.

### Mai departe (opțional)

* Deep Learning (TensorFlow, PyTorch)
* NLP, Computer Vision
* MLOps și Data Engineering

---

## 6. Recommended Learning Path

```
Mediu de lucru (venv, Jupyter, Git)
              |
              v
     Python Fundamentals
              |
              v
            NumPy
              |
              v
   Pandas  <-------->  SQL
        (în paralel)
              |
              v
Data Visualization + EDA + Statistică descriptivă
   (Matplotlib, Seaborn)
              |
              v
 Proiect de Data Analysis + Comunicarea rezultatelor
              |
              v
 Statistică inferențială, Probabilități, Algebră liniară
              |
              v
 Machine Learning (scikit-learn)
              |
              v
       Data Science
```

---

## 7. Ciclul unei analize de date

În practică, analiza de date nu este un drum liniar, ci un ciclu care se repetă:

```
Întrebare → Date → Curățare → Analiză → Vizualizare → Concluzii
    ^                                                      |
    └──────────────── întrebări noi ◄──────────────────────┘
```

---

## 8. Final Goal

Scopul acestui roadmap este construirea unei baze solide de programare și analiză a datelor, pornind de la Python Fundamentals și ajungând la Data Analysis.

După însușirea acestor competențe, următorul obiectiv este aprofundarea statisticii și a Machine Learning pentru a avansa către Data Science.

**Learn Python → Analyze Data → Discover Insights → Build Predictive Models → Data Science**

---

## Resurse recomandate

* Documentația oficială: [Python](https://docs.python.org/3/), [NumPy](https://numpy.org/doc/), [Pandas](https://pandas.pydata.org/docs/), [Matplotlib](https://matplotlib.org/stable/), [scikit-learn](https://scikit-learn.org/stable/)
* Seturi de date: [Kaggle](https://www.kaggle.com/datasets), [data.gov.ro](https://data.gov.ro)
* Practică SQL: SQLBolt, Mode SQL Tutorial
