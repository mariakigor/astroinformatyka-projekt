# Astroinformatyka - klasyfikacja gwiazd OGLE

Projekt bada klasyfikację obiektów z katalogu OGLE za pomocą krzywych światła. Celem jest porównanie podejścia opartego na krzywej fazowanej i niezfazowanej.


## Odtwarzanie

Uwaga! Wariant II z własnym odtwarzaniem wyników może zająć około 30 minut.

**Wariant I: Wyniki z gotowymi zbiorami danych i modelami:**

1. Zainstaluj Python i Jupyter, a także zależnośći z pliku `compare_only_requirements.txt`.
2. Upewnij się, że w folderze `datasets/` są pliki: `light_curves.pkl` oraz `unphased_light_curves.pkl`, a także w folderze `models/` są pliki: `phased_model.json`, `phased_model_metadata.json`, `unphased_model.json`, `unphased_model_metadata.json`
3. Uruchom plik `comparison.ipynb` z końcowym porównaniem eksperymentu.

**Wariant II: Odtworzenie zbiorów danych, własne ustawienia i modele:**

1. Zainstaluj Python i Jupyter, a także wszystkie zależnośći z pliku `requirements.txt`.
2. Pobierz dane z: https://ftp.astrouw.edu.pl/ogle/ogle4/OCVS/lmc/ecl/ do `data/raw/` tak, aby istniały:
   - `ident.dat`
   - `ecl.dat`
   - `ell.dat`
   - `phot/I/` z plikami `.dat` dla poszczególnych gwiazd
   - opcjonalnie `phot.tar.gz`
3. Opcjonalnie zmodyfikuj i uruchom pliki z folderu `data/`: `data.ipynb`, `data_unphased.ipynb`, by przygotować zbiory danych.
4. Wytrenuj modele (możesz je zmodyfikować) z folderu `train/` uruchamiając pliki `train_phased.ipynb` oraz `train_unphased.ipynb`.
5. Końcowe porównanie uruchom z pliku `comparison.ipynb`

## Zawartość projektu

- `data.ipynb` - przygotowanie danych z krzywej fazowanej, zapisuje dataset `light_curves.pkl`.
- `data_unphased.ipynb` - przygotowanie danych z krzywej niezfazowanej, zapisuje dataset `unphased_light_curves.pkl`.
- `utils.py` - wspólne wczytywanie danych oraz funkcje pomocnicze 
- `train.ipynb` - podział danych, ważenie klas i strojenie modelu XGBoost.
- `train_phased.ipynb` - trening i ocena modelu dla danych fazowanych.
- `train_unphased.ipynb` - trening i ocena modelu dla danych niezfazowanych.
- `light_curves.pkl` - gotowy zbiór danych fazowanych.
- `unphased_light_curves.pkl` - gotowy zbiór danych niefazowanych.
- `data/raw/` - dane źródłowe: `ident.dat`, `ecl.dat`, `ell.dat`, archiwum `phot.tar.gz` i katalog fotometrii `phot/I/`.

Klasy w danych: `C`, `ELL`, `NC`; klasa `CV` występuje w danych surowych, ale jest wykluczana przed treningiem.