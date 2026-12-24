# Dym i ogień na budynkach (bez zmian w .exe)

Wzór: `dodaj_do_gry.py` (wpisy) i `podglad_dymu.py` (podgląd). Sprawdzone w kodzie silnika (`draw_building_effect`, `priprav_obrazky_budovy2`). Wygląd wieżyczki zatwierdził Mietek 23.12.2026.

W repo nie ma oryginalnych grafik gry (`wzor/`), których potrzebują `spakuj.py`, `podglad.py` i `podglad_dymu.py`. Wyciąga je `wyciagnij_owp.py`.

## Co gdzie wpisać
- `Data/buildings_anim_cfg.txt` czyta buded, `Data/GameInit/buildings_anim.bin` czyta gra. Muszą mówić to samo. Można zapisać oba z buded albo skryptem: `bin_z_cfg()` liczy rekord bin z bloku cfg (sprawdzone: z bloku bunkra 62 daje rekord identyczny bajt w bajt).
- `bin_z_cfg()` bierze nagłówki faz z rekordu wzorcowego, więc blok cfg musi mieć ten sam układ faz co wzorzec.
- Fazy zwykłego budynku: `TYPE B n m` to etapy budowy, `TYPE M 1 3` gotowy, `M 2 3` uszkodzony (życie 25-50%), `M 3 3` prawie zniszczony (do 25%). Klatki w `b-<ident>_<kierunek>.gmz` idą w tej samej kolejności.

## Linia POINT
`POINT x y z efekt styl tryb ? ? szybkosc przesuniecie przerwa przerwa2 0 0 NO NO` (liczby 1-14 i dwie flagi)
- `x y`: piksele od punktu zaczepienia budynku, y w dół. `z`: głębia jak w `.gmz` (wysokość × 0,5585).
- `efekt`: pozycja w `buildings_efects.txt` liczona od 0 od pierwszej linii `N/P/K`. Ujemny (-1, -2, -3) ze stylem 2 to obrotowa głowica `a-<ident>_<1-3>_<kierunek>` razem z bronią. Silnik nie sprawdza przy tym KIND. Broń jest rysowana dokładnie w punkcie pivot głowicy, bez przesunięcia (+4, +4), które podaje `edytor.md` (sprawdzone w kodzie i na oryginalnym bunkrze).
- Pole 9 (w `100 80` to 80) jest szybkością animacji, a nie progiem życia, jak podaje `buded.md`. Klatka efektu trwa 350/szybkość ticków. Pole 10 to przesunięcie w czasie: różne wartości sprawiają, że dymy nie pulsują równo.
- Flagi: IFO tylko gdy zajęty, IFW tylko gdy pracuje.

## Numery efektów
- Dym: 153 KOUR_medium4 (szeroki), 199 double_(sedej)4 i 200 double_(triple) (wysokie), 144-145 KOUR_sedy.
- Ogień: 131 stredni0 (mały), 136 velky uzky1 (wąski), 138 velky0 (duży), 201 double (podwójny, bardzo jasny).
- Dym z ogniem w jednym: 146, 147, 155, 156 (`_horici`).

## Jak dobierać miejsca
1. Podaj punkt w układzie modelu dla kierunku 0 (promień, kąt, wysokość) i obracaj o -60° na kierunek. Ekran: x, -(y·0,742 + z·0,670).
2. Uszkodzony: 2 dymy. Prawie zniszczony: 3 ognie i 2 dymy, w miejscach, gdzie w modelu brakuje części.
3. `z` dla punktu przed budynkiem musi być większe niż głębia tego, co jest za nim na ekranie, bo inaczej budynek utnie dym. Wieżyczka: 22 z przodu, z tyłu wysokość × 0,5585 + 4 (środek wtedy słusznie zasłania płomień).
4. Zrób podgląd wszystkich 6 kierunków przed zapisem.

Przed zapisem zawsze wczytaj aktualne pliki z dysku i zmień tylko swój budynek. `bincyt()` sprawdza cały plik bin.
