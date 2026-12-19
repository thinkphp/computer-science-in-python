# Introducere în Python 3

*Material de curs pentru studenți*

## Cuprins

1. [Ce este Python?](#1-ce-este-python)
2. [Instalare și mediu de lucru](#2-instalare-și-mediu-de-lucru)
3. [Primul program](#3-primul-program)
4. [Variabile și tipuri de date](#4-variabile-și-tipuri-de-date)
5. [Operatori](#5-operatori)
6. [Șiruri de caractere](#6-șiruri-de-caractere-str)
7. [Citire și afișare](#7-citire-și-afișare)
8. [Instrucțiuni condiționale](#8-instrucțiuni-condiționale)
9. [Bucle](#9-bucle)
10. [Liste](#10-liste)
11. [Tupluri, mulțimi, dicționare](#11-tupluri-mulțimi-dicționare)
12. [Funcții](#12-funcții)
13. [Comprehensions](#13-comprehensions)
14. [Module și pachete](#14-module-și-pachete)
15. [Lucrul cu fișiere](#15-lucrul-cu-fișiere)
16. [Tratarea excepțiilor](#16-tratarea-excepțiilor)
17. [Introducere în OOP](#17-introducere-în-programarea-orientată-pe-obiecte)
18. [Bune practici](#18-bune-practici)
19. [Erori frecvente ale începătorilor](#19-erori-frecvente-ale-începătorilor)
20. [Exerciții propuse](#20-exerciții-propuse)
21. [Plan orientativ de curs](#21-plan-orientativ-de-curs)
22. [Resurse](#22-resurse)

---

## 1. Ce este Python?

**Python** este un limbaj de programare de nivel înalt, interpretat, cu tipare dinamică, creat de Guido van Rossum (prima versiune în 1991). Este unul dintre cele mai populare limbaje din lume.

**De ce Python?**

- sintaxă clară, apropiată de limbajul natural, ușor de citit;
- scrii mai puțin cod decât în Java sau C++;
- bibliotecă standard foarte bogată („batteries included");
- ecosistem enorm: web (Django, FastAPI), date (NumPy, Pandas), AI (scikit-learn, PyTorch), automatizări, scripting;
- comunitate mare și documentație excelentă.

**Cum rulează Python?** Codul sursă (`.py`) este tradus de interpretor în bytecode, care este executat de mașina virtuală Python. Nu există pas separat de compilare, iar codul se poate testa linie cu linie în modul interactiv (REPL).

## 2. Instalare și mediu de lucru

1. Descarcă Python 3 de pe [python.org](https://www.python.org) (bifează *Add Python to PATH* pe Windows).
2. Verifică în terminal:

```bash
python --version      # sau python3 --version
```

3. Alege un editor: **VS Code** (cu extensia Python), PyCharm sau Jupyter Notebook.
4. Creează un mediu virtual pentru fiecare proiect:

```bash
python -m venv venv
source venv/bin/activate        # Linux / macOS
venv\Scripts\activate           # Windows
pip install numpy               # instalare pachete
pip freeze > requirements.txt   # salvare dependențe
```

## 3. Primul program

```python
print('Salut, lume!')
```

Rulare: `python salut.py`. Modul interactiv se pornește cu comanda `python`.

**Comentarii:**

```python
# comentariu pe o linie
'''
șir pe mai multe linii, folosit adesea
ca documentație (docstring)
'''
```

**Indentarea contează!** Python folosește spații (de regulă 4) pentru a delimita blocurile de cod, nu acolade.

## 4. Variabile și tipuri de date

O variabilă este un nume care face referire la o valoare. Nu se declară tipul; el este dedus din valoare.

```python
nume = 'Ana'          # str
varsta = 20           # int
inaltime = 1.68       # float
student = True        # bool
nimic = None          # NoneType

print(type(varsta))   # <class 'int'>
```

| Tip | Exemplu | Observații |
|---|---|---|
| `int` | `42` | precizie nelimitată |
| `float` | `3.14` | atenție la rotunjiri: `0.1 + 0.2 != 0.3` |
| `str` | `'text'` | imuabil |
| `bool` | `True`, `False` | subclasă a lui `int` |
| `NoneType` | `None` | absența unei valori |

**Convenții de nume:** `snake_case` pentru variabile și funcții, `PascalCase` pentru clase, `MAJUSCULE` pentru constante.

**Conversii (casting):**

```python
int('12')       # 12
float('3.5')    # 3.5
str(100)        # '100'
bool(0)         # False (0, '', [], None sunt False; restul sunt True)
```

## 5. Operatori

```python
7 + 2    # 9      adunare
7 - 2    # 5
7 * 2    # 14
7 / 2    # 3.5    împărțire reală (mereu float)
7 // 2   # 3      împărțire întreagă
7 % 2    # 1      restul
7 ** 2   # 49     ridicare la putere

5 == 5   # True   comparații: == != < > <= >=
x = 3
1 < x < 5          # True (comparații înlănțuite)

True and False     # False   logici: and, or, not
'a' in 'abc'       # True    apartenență: in, not in
x is None          # identitate: is, is not

x += 1             # atribuire compusă: += -= *= /= etc.
```

## 6. Șiruri de caractere (`str`)

```python
s = 'Programare Python'

len(s)               # 17
s[0]                 # 'P'
s[-1]                # 'n'
s[0:10]              # 'Programare'
s[::-1]              # șirul inversat

s.upper(); s.lower(); s.title()
s.strip()            # elimină spațiile de la capete
s.split(' ')         # ['Programare', 'Python']
'-'.join(['a', 'b']) # 'a-b'
s.replace('Python', 'Java')
s.find('gram')       # 3 (sau -1 dacă nu există)
s.startswith('Pro')  # True
```

**f-strings** (recomandat pentru formatare):

```python
nume, nota = 'Ana', 9.5
print(f'{nume} a luat nota {nota:.1f}')   # Ana a luat nota 9.5
```

Șirurile sunt **imuabile**: `s[0] = 'p'` produce eroare; se creează un șir nou.

## 7. Citire și afișare

```python
nume = input('Cum te numești? ')      # returnează mereu str
varsta = int(input('Vârsta: '))
print('Salut,', nume, sep=' ', end='!\n')
```

## 8. Instrucțiuni condiționale

```python
nota = 7

if nota >= 9:
    print('Excelent')
elif nota >= 5:
    print('Promovat')
else:
    print('Nepromovat')

status = 'admis' if nota >= 5 else 'respins'    # expresie condițională
```

Python 3.10+ are și `match` / `case` (potrivire de tipare).

## 9. Bucle

```python
for i in range(5):          # 0, 1, 2, 3, 4
    print(i)

for litera in 'abc':
    print(litera)

for idx, val in enumerate(['x', 'y', 'z']):
    print(idx, val)

n = 3
while n > 0:
    print(n)
    n -= 1
```

- `break` iese din buclă, `continue` trece la iterația următoare.
- `else` după buclă se execută dacă bucla nu a fost întreruptă cu `break`.
- `range(start, stop, pas)`: `stop` nu este inclus.

## 10. Liste

O listă este o colecție **ordonată** și **modificabilă**.

```python
note = [10, 8, 9]
note.append(7)           # adaugă la final
note.insert(0, 6)        # inserează pe poziția 0
note.remove(8)           # șterge prima apariție a valorii
ultima = note.pop()      # scoate și returnează ultimul element
note.sort()              # sortare pe loc
sorted(note, reverse=True)   # listă nouă sortată

len(note); sum(note); min(note); max(note)
note[1:3]                # slicing, ca la șiruri
```

**Atenție la referințe:**

```python
a = [1, 2, 3]
b = a            # aceeași listă, două nume
c = a.copy()     # copie independentă
b.append(4)
print(a)         # [1, 2, 3, 4]
```

## 11. Tupluri, mulțimi, dicționare

**Tuplu** (`tuple`): secvență ordonată, **imuabilă**.

```python
punct = (3, 4)
x, y = punct            # despachetare
```

**Mulțime** (`set`): elemente **unice**, fără ordine.

```python
s = {1, 2, 2, 3}        # {1, 2, 3}
s.add(4)
{1, 2, 3} & {2, 3, 4}   # intersecție -> {2, 3}
{1, 2} | {2, 3}         # reuniune    -> {1, 2, 3}
{1, 2, 3} - {2}         # diferență   -> {1, 3}
list(set([1, 1, 2]))    # eliminare duplicate
```

**Dicționar** (`dict`): perechi cheie → valoare.

```python
student = {'nume': 'Ana', 'varsta': 20}
student['an'] = 2                 # adăugare / modificare
student['nume']                   # 'Ana'
student.get('media', 0)           # 0 (nu dă eroare dacă lipsește)
del student['varsta']

for cheie, valoare in student.items():
    print(cheie, valoare)

'nume' in student                 # True
student.keys(); student.values()
```

Cheile trebuie să fie imuabile (`str`, `int`, `tuple`).

| Structură | Ordonată | Modificabilă | Duplicate |
|---|---|---|---|
| `list` | da | da | da |
| `tuple` | da | nu | da |
| `set` | nu | da | nu |
| `dict` | da (după inserare) | da | chei unice |

## 12. Funcții

```python
def aria_cerc(raza, pi=3.14159):
    '''Returnează aria unui cerc.'''
    return pi * raza ** 2

aria_cerc(2)                  # argument poziționar
aria_cerc(raza=2, pi=3.14)    # argumente cu nume
```

**Număr variabil de argumente:**

```python
def suma(*numere):            # numere este un tuplu
    return sum(numere)

def afiseaza(**date):         # date este un dicționar
    for k, v in date.items():
        print(k, v)
```

**Funcții lambda** (anonime, scurte):

```python
patrat = lambda x: x ** 2
sorted(['bb', 'a', 'ccc'], key=lambda s: len(s))
```

**Domeniu de vizibilitate (scope):** variabilele create într-o funcție sunt locale. Evită `global`; preferă parametrii și valorile returnate.

**Capcană clasică:** nu folosi o valoare mutabilă ca valoare implicită (`def f(x, lista=[])`); folosește `None` și creează lista în interior.

## 13. Comprehensions

```python
patrate = [x ** 2 for x in range(6)]               # [0, 1, 4, 9, 16, 25]
pare = [x for x in range(10) if x % 2 == 0]        # [0, 2, 4, 6, 8]
lungimi = {cuv: len(cuv) for cuv in ['ana', 'mere']}   # dict
unice = {x % 3 for x in range(10)}                 # set
```

Sunt mai scurte și, de obicei, mai rapide decât buclele echivalente; nu le folosi când devin greu de citit.

## 14. Module și pachete

```python
import math
from random import randint
import datetime as dt

math.sqrt(16)           # 4.0
randint(1, 6)           # un zar
dt.date.today()
```

Propriul modul: orice fișier `.py` poate fi importat.

```python
# utils.py
def salut(nume):
    return f'Salut, {nume}!'

if __name__ == '__main__':      # rulează doar când fișierul e executat direct
    print(salut('test'))
```

```python
# main.py
from utils import salut
```

Module utile din biblioteca standard: `math`, `random`, `datetime`, `os`, `pathlib`, `json`, `csv`, `collections`, `itertools`, `re`.

Pachete externe se instalează cu `pip install <nume>` (în mediul virtual).

## 15. Lucrul cu fișiere

```python
# scriere
with open('note.txt', 'w', encoding='utf-8') as f:
    f.write('Ana 10\n')
    f.write('Mihai 8\n')

# citire
with open('note.txt', 'r', encoding='utf-8') as f:
    for linie in f:
        nume, nota = linie.split()
        print(nume, int(nota))
```

- Moduri: `'r'` citire, `'w'` scriere (suprascrie), `'a'` adăugare.
- `with` închide automat fișierul, chiar dacă apare o eroare.
- Specifică mereu `encoding='utf-8'` pentru diacritice.

**JSON:**

```python
import json
date = {'nume': 'Ana', 'note': [10, 9]}
with open('date.json', 'w', encoding='utf-8') as f:
    json.dump(date, f, ensure_ascii=False, indent=2)
```

## 16. Tratarea excepțiilor

```python
try:
    n = int(input('Număr: '))
    print(10 / n)
except ValueError:
    print('Nu ai introdus un număr.')
except ZeroDivisionError:
    print('Nu se poate împărți la zero.')
else:
    print('Totul a mers bine.')
finally:
    print('Se execută mereu.')
```

Se poate declanșa o excepție cu `raise ValueError('mesaj')`. Prinde excepții **specifice**, nu un `except:` gol.

Excepții frecvente: `SyntaxError`, `NameError`, `TypeError`, `ValueError`, `IndexError`, `KeyError`, `FileNotFoundError`, `ZeroDivisionError`.

## 17. Introducere în programarea orientată pe obiecte

```python
class Student:
    universitate = 'UPB'                 # atribut de clasă

    def __init__(self, nume, note=None):  # constructor
        self.nume = nume
        self.note = note or []

    def adauga_nota(self, nota):
        self.note.append(nota)

    def media(self):
        return sum(self.note) / len(self.note) if self.note else 0

    def __str__(self):
        return f'{self.nume} (media {self.media():.2f})'


ana = Student('Ana')
ana.adauga_nota(10)
ana.adauga_nota(9)
print(ana)               # Ana (media 9.50)
```

**Moștenire:**

```python
class Masterand(Student):
    def __init__(self, nume, tema):
        super().__init__(nume)
        self.tema = tema
```

Concepte: clasă vs. obiect, atribute, metode, `self`, încapsulare, moștenire, polimorfism.

## 18. Bune practici

- Respectă **PEP 8**: 4 spații, nume descriptive, linii sub ~88 de caractere.
- Scrie funcții scurte, cu un singur scop, și docstring-uri.
- Evită codul duplicat (principiul DRY).
- Folosește medii virtuale și `requirements.txt`.
- Folosește Git pentru versionare.
- Citește mesajele de eroare, de jos în sus: ultima linie spune ce s-a întâmplat.
- Testează în bucăți mici; folosește `print()` sau debuggerul din editor.
- Instrumente utile: `black` (formatare), `ruff` sau `flake8` (verificare), `pytest` (teste).

## 19. Erori frecvente ale începătorilor

1. Indentare inconsistentă (tab-uri amestecate cu spații).
2. `=` în loc de `==` în condiții.
3. Uitarea lui `int()` după `input()` (rezultatul este `str`).
4. Modificarea unei liste în timp ce o parcurgi.
5. Confuzia dintre `append` (un element) și `extend` (mai multe).
6. Denumirea unui fișier ca un modul existent (de exemplu `random.py`).
7. Folosirea valorilor mutabile ca argumente implicite.

## 20. Exerciții propuse

**Nivel 1**

1. Citește două numere și afișează suma, diferența, produsul și câtul.
2. Verifică dacă un număr este par sau impar.
3. Afișează tabla înmulțirii pentru un număr dat.
4. Numără vocalele dintr-un text.

**Nivel 2**

5. Verifică dacă un cuvânt este palindrom.
6. Calculează media notelor dintr-o listă și afișează notele peste medie.
7. Numără frecvența fiecărui cuvânt dintr-un text (folosește un dicționar).
8. Scrie o funcție `este_prim(n)` și afișează numerele prime până la 100.

**Nivel 3**

9. Joc „Ghicește numărul" (`random`, `while`, excepții pentru intrări greșite).
10. Un catalog de studenți cu salvare în fișier JSON (adăugare, căutare, media).
11. Clasa `ContBancar` cu metodele `depune`, `retrage` (cu excepție pentru fonduri insuficiente) și `sold`.
12. Citește un fișier CSV cu module standard (`csv`) și calculează statistici simple.

## 21. Plan orientativ de curs

| Săptămâna | Temă |
|---|---|
| 1 | Introducere, instalare, variabile, tipuri, operatori |
| 2 | Șiruri, input/output, condiții |
| 3 | Bucle, liste |
| 4 | Tupluri, mulțimi, dicționare |
| 5 | Funcții, comprehensions |
| 6 | Module, pachete, fișiere, JSON |
| 7 | Excepții, depanare, bune practici |
| 8 | Programare orientată pe obiecte |
| 9 | Proiect final și recapitulare |

După acest curs, urmează natural **NumPy**, **Pandas** și **Matplotlib** pentru analiza datelor.

## 22. Resurse

- Documentația oficială: [docs.python.org/3](https://docs.python.org/3/) (tutorialul oficial)
- *Automate the Boring Stuff with Python* – Al Sweigart (gratuit online)
- *Python Crash Course* – Eric Matthes
- Exerciții online: Exercism, Codewars, HackerRank, Advent of Code
- PEP 8 – ghidul oficial de stil: [peps.python.org/pep-0008](https://peps.python.org/pep-0008/)
