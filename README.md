# Mapa kontaktów białka - Protein Contact Map

**Bioinformatyka strukturalna – Laboratorium 3, zadanie 1**

## 1. Cel zadania

Celem zadania jest wyznaczenie i wizualizacja mapy kontaktów struktury przestrzennej białka o identyfikatorze PDB **4YWO**, z wykorzystaniem języka Python oraz bibliotek Biopython, NumPy i Matplotlib.

Mapa kontaktów stanowi dwuwymiarową, binarną reprezentację przestrzennego sąsiedztwa reszt aminokwasowych. Reprezentantem każdej reszty jest atom węgla alfa (Cα).

## 2. Metoda i działanie programu

1. Wczytanie pliku `4YWO.pdb` za pomocą klasy `PDBParser`.
2. Pobranie atomów Cα reszt aminokwasowych pierwszego modelu struktury.
3. Utworzenie macierzy odległości o wymiarach n x n, gdzie n oznacza liczbę wybranych reszt.
4. Obliczenie odległości euklidesowych pomiędzy wszystkimi parami atomów Cα za pomocą przeciążonego operatora odejmowania w Bio.PDB.
5. Przekształcenie macierzy odległości w macierz binarną przy zastosowaniu progu 8 Å:
   - 1 - odległość nie przekracza 8 Å,
   - 0 - odległość przekracza 8 Å.
6. Wizualizacja macierzy kontaktów za pomocą biblioteki Matplotlib i zapis wykresu w formacie PNG.



## 3. Wymagania i instalacja

Wymagany jest Python oraz biblioteki:

- Biopython - odczyt i przetwarzanie struktur PDB,
- NumPy - reprezentacja macierzy,
- Matplotlib - wizualizacja wyników.

Pobranie repozytorium i instalacja zależności:

```bash
git clone https://github.com/werner2011/Laboratorium3-Zad1.git
cd Laboratorium3-Zad1
python -m pip install -r requirements.txt
python contact_map.py
```

## 4. Uruchomienie programu

W katalogu głównym repozytorium należy wykonać polecenie:

```bash
python contact_map.py
```

Dane wejściowe: `4YWO.pdb`.

Plik wynikowy: `wykresy/contact_map.png`.

Katalog `wykresy` jest tworzony automatycznie, jeżeli nie istnieje. Macierze odległości i kontaktów są przechowywane w pamięci podczas wykonywania programu.

## 5. Wyniki i interpretacja

![Mapa kontaktów białka 4YWO](wykresy/contact_map.png)

*Rys. 1. Mapa kontaktów białka 4YWO wyznaczona na podstawie odległości pomiędzy atomami Cα dla progu 8 Å.*

Czarne punkty oznaczają występowanie kontaktu przestrzennego, natomiast białe – brak kontaktu według przyjętego kryterium. Osie odpowiadają indeksom reszt.


## 6. Struktura projektu

```text
Laboratorium3-Zad1/
├── contact_map.py
├── 4YWO.pdb
├── requirements.txt
├── README.md
├── .gitignore
└── wykresy/
    └── contact_map.png
```

## 7. Źródła

- Instrukcja laboratoryjna: Przetwarzanie struktur 3D cząsteczek biologicznych z wykorzystaniem pakietu Biopython, zadanie 1.
- [RCSB PDB – struktura 4YWO](https://www.rcsb.org/structure/4YWO)
- [Biopython](https://biopython.org/)
