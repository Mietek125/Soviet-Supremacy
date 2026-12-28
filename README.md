<p align="center"><img src="SSMod/modbanner.png" alt="Soviet Supremacy"></p>

# Sowiecka Supremacja

**Polski** | [English](README_EN.md)

Modyfikacja do gry **Original War** z nową kampanią rosyjską, nowym uzbrojeniem, budynkami i technologiami oraz rozbudowanym interfejsem. Mod jest po polsku i po angielsku.

> Mod jest w trakcie tworzenia. Balans i część zawartości mogą się jeszcze zmienić.

## Spis treści

- [Instalacja](#instalacja)
- [Kampania](#kampania)
- [Nowe jednostki i uzbrojenie](#nowe-jednostki-i-uzbrojenie)
- [Budynki i technologie](#budynki-i-technologie)
- [Interfejs i dodatki Lua](#interfejs-i-dodatki-lua)
- [Zmiany i ulepszenia](#zmiany-i-ulepszenia)
- [W przygotowaniu](#w-przygotowaniu)
- [Dla twórców misji i modów](#dla-twórców-misji-i-modów)
- [Zgłaszanie błędów](#zgłaszanie-błędów)
- [Autorzy i podziękowania](#autorzy-i-podziękowania)

## Instalacja

Potrzebna jest gra Original War w wersji **3.0.16.373** lub nowszej. Mod nie podmienia plików `.exe`.

1. Pobierz repozytorium (**Code → Download ZIP**) albo sklonuj je. Najnowsza wersja robocza jest na gałęzi [`dev`](https://github.com/Mietek125/Soviet-Supremacy/tree/dev).
2. Skopiuj folder `SSMod` i plik `SSMod.ini` do folderu `Mods` w katalogu gry:

   ```
   Original War/
   └── Mods/
       ├── SSMod.ini
       └── SSMod/
   ```
3. Uruchom grę i wybierz mod **Sowiecka Supremacja**.

## Kampania

Nowa kampania rosyjska opowiada historię Stojana Jakoticza.

| Nr | Misja | Stan |
|---|---|---|
| 1 | Nowy Początek | grywalna |
| 2 | Rewanż | grywalna |
| 3 | Chłopiec na Posyłki | grywalna |
| 4 | Ostatni Bastion | grywalna, w testach |
| 5 | Szept Cienia | w przygotowaniu |

- Misje wybiera się na interaktywnej mapie świata. Widać na niej wyniki, medale i poziom trudności, a jednym przyciskiem można wrócić do klasycznego drzewka.
- W misjach 1–4 jest 25 osiągnięć z własnymi ikonami i ukryte sekrety do znalezienia.
- Kampania ma własne dialogi z głosami, nowe postacie i ekrany wczytywania.

## Nowe jednostki i uzbrojenie

### Pojazdy

| Amerykanie | Arabowie | Rosjanie |
|---|---|---|
| Laser jonowy | Granatnik samobieżny | Działo „Dewastator” |
| Działo salwowe | Ciężkie działo | Miotacz ognia |
| Działo syberytowe | Miotacz ciekłego syberytu | Trał przeciwminowy z własnym podwoziem |
| Artyleria | Bomba biologiczna | Spowalniacz czasu z włączanym polem |
| Rakietnica Calliope | Wyrzutnia min | Radar |
| Wyrzutnia długich rakiet | Dźwig | Duży transportowiec |
| | Ciężki poduszkowiec | Stacja naprawcza |
| | | Superciężkie podwozie gąsienicowe |
| | | Silnik Tesli |

### Ludzie

- **Saper**: nowa klasa z własnym modelem dla każdej nacji i obu płci.
- **Oficer**: nowa klasa z pistoletem o większym zasięgu, lepszym polem widzenia, własnym modelem i mundurem na portrecie.
- **Szejk**: klasa, na którą można się teraz przebrać w grze.

### Miny

Każdy rodzaj ma na mapie znaczek w innym kolorze.

| Mina | Nacja | Działanie | Znaczek |
|---|---|---|---|
| Usypiająca | Amerykanie | usypia ludzi i kierowców w pobliżu, także własnych | niebieski |
| Skażająca | Arabowie | zostawia promieniowanie | zielony |
| Spowalniająca | Rosjanie | spowalnia czas wokół wybuchu | żółty |
| Teleportacyjna | Rosjanie | teleportuje trafione jednostki | turkusowy |

## Budynki i technologie

**Amerykanie**
- rozbudowy fabryki: zaawansowanych technologii i kriogeniczna,
- dobudówka rakietowa Mk. 2 i elektrownia na alaskit Mk. 2,
- laboratorium chemiczne i biologiczne.

**Arabowie**
- rozbudowa fabryki dla poduszkowców,
- zdalna wieżyczka,
- laboratorium chemiczne.

**Rosjanie**
- rozbudowa fabryki dla zaawansowanych technologii,
- placówka górnicza syberytu,
- laboratorium chemiczne,
- **Wieża Tesli**: elektrownia, która gromadzi energię i ładuje nią pojazdy z silnikiem Tesli.

**Nowe badania** to między innymi Automatyka, Wzmocniona konstrukcja nośna, Działa długolufowe, Superciężkie podwozie, Kriogenika, trzy poziomy technologii chemicznych, dwa dodatkowe poziomy komputerów, Detektor min, Optymalizator mocy, Wzmocnione pompy i Obróbka rudy syberytu.

> Najnowsza zawartość jest na razie wyłączona w kampanii i działa tylko poza nią. Dotyczy to Tesli, laboratoriów chemicznych, amerykańskiego laboratorium biologicznego, dobudówki Mk. 2, kriogeniki, superciężkiego podwozia oraz Automatyki, Wzmocnionej konstrukcji nośnej i Dział długolufowych, a więc też sprzętu, który ich wymaga: artylerii, „Dewastatora”, ciężkiego poduszkowca, miotacza ciekłego syberytu i amerykańskich długich rakiet. Do misji wejdzie później, razem z fabułą.

## Interfejs i dodatki Lua

Dodatki oznaczone gwiazdką można włączyć lub wyłączyć w opcjach gry, w zakładce **Dodatki moda**, także w trakcie misji.

**Produkcja i informacje**
- podgląd trwającej produkcji, badań i budowy nad przyciskiem RADIO \*
- procenty na paskach postępu \*
- pasek doświadczenia pod umiejętnościami postaci \*
- zegar misji z poziomem trudności \*
- licznik znalezionych sekretów \*

**Na mapie**
- zasięg składu, magazynu, broni na wieżyczkach i bunkrach oraz wykrywania min \*
- punkt zbiórki dla pojazdów z fabryki
- numery grup 1–9 nad jednostkami
- kolorowe, animowane znaczki min

**Menu i dialogi**
- dwa portrety rozmówców w scenkach \*
- interaktywna mapa kampanii i lista osiągnięć
- nowe okna pytań i ekrany wczytywania
- przycisk „Opcje” w menu pod F10/Esc
- wyszarzanie grup technologii, w których wszystko już zbadano

**Nowe rozkazy**
- luneta snajpera
- karczowanie drzew buldożerem i wypalanie ich miotaczem ognia
- stawianie i detonowanie min oraz całych pól minowych pojazdem
- rozminowanie obszaru 10×10 trałem
- wykrywanie min amerykańskim radarem
- włączanie i wyłączanie pola spowalniacza czasu
- wybór rodzaju pocisku bazookera

**Konsola**
- `muzyka next` lub `music next` pomija bieżący utwór
- `sigma`: sprawdź samemu

## Zmiany i ulepszenia

**Rozgrywka**
- Zaawansowane bronie i podwozia mogą wymagać kilku rozbudów fabryki naraz.
- Poduszkowce mają własną rozbudowę fabryki.
- Inżynierowie mogą pracować w kopalni syberytu i zdobywają za to doświadczenie.
- Promieniowanie z nowych broni rani tylko ludzi na zewnątrz, a postacie na nie reagują.
- Rosyjska wyrzutnia rakiet dalekiego zasięgu może atakować wskazane miejsce na ziemi.

**Grafika i dźwięk**
- osobne pociski rakiet dla każdej nacji, z ogniem wychodzącym z dyszy
- nowe modele broni, budynków, saperów i oficerów
- nowy model amerykańskiego magazynu z etapami budowy i zniszczeniami
- ścieżka dźwiękowa z Sand of Siberia

**Najważniejsze poprawki**
- granatnik samobieżny nie strzela już przez całą mapę
- miny poprawnie spowalniają, teleportują i skażają
- przyciski zmiany klasy pokazują się tylko wtedy, gdy mają sens
- alternatywny interfejs fabryki pokazuje zdjęcia nowych części

Pełna lista jest w [zamkniętych zgłoszeniach](https://github.com/Mietek125/Soviet-Supremacy/issues?q=is%3Aissue+is%3Aclosed).

## W przygotowaniu

- kolejne misje kampanii
- [system zarządzania oficerami](https://github.com/Mietek125/Soviet-Supremacy/issues/5) w drugiej subkampanii
- [zdalne sterowanie wieżyczkami](https://github.com/Mietek125/Soviet-Supremacy/issues/9) dla Arabów
- [rosyjski poduszkowiec](https://github.com/Mietek125/Soviet-Supremacy/issues/15) i [ciężkie podwozie arabskie](https://github.com/Mietek125/Soviet-Supremacy/issues/35)
- [mina zbliżeniowa](https://github.com/Mietek125/Soviet-Supremacy/issues/17) i [klasa Terrorysty](https://github.com/Mietek125/Soviet-Supremacy/issues/10)
- [dalsze prace nad balansem](https://github.com/Mietek125/Soviet-Supremacy/issues/6)

## Dla twórców misji i modów

| Ścieżka | Zawartość |
|---|---|
| `SSMod/lua/` | interfejs i dodatki Lua, wczytywane przez `soviet_init.lua` |
| `SSMod/lua/Instances/weapons.lua` | bronie, pociski i miny w Lua |
| `SSMod/Libraries/Soviet_*.src` | biblioteki SAIL |
| `SSMod/Data/GameInit/` | statystyki broni, pojazdów, budynków i technologii |
| `SSMod/Data/GameInit/tech-knowledge.txt` | co dają poszczególne rozwinięcia technologii |
| `SSMod/Missions/__RU/` | misje kampanii rosyjskiej |
| `SSMod/Texts/` | teksty po polsku (`LangPOL.wri`) i po angielsku (`LangEng.wri`) |
| `SSMod/Tools/` | edytory ekranów wczytywania i odzywek, otwierane w przeglądarce |

Żeby broń i rozkazy moda działały na własnej mapie, włącz w `librarysources.txt` biblioteki `Soviet_GlobalVars`, `Soviet_Functions` i `Soviet_WeaponsLogic`. Silnik Tesli wymaga też `Soviet_TeslaPower`.

## Zgłaszanie błędów

Błędy i pomysły wpisuj w [Issues](https://github.com/Mietek125/Soviet-Supremacy/issues). Podaj misję, poziom trudności i to, co działo się tuż przed błędem. Zrzut ekranu lub zapis gry bardzo pomaga.

## Autorzy i podziękowania

Projekt prowadzi **Daniel „Mietek” R.** Pełna lista twórców, aktorów głosowych i testerów jest w creditsach w grze oraz w pliku [`credits.txt`](SSMod/credits.txt).

Podziękowania dla:
- **Serpenta** i twórców **Sand of Siberia**, z którego pochodzi część funkcji, technologii i muzyki,
- **Stucuka** za wsparcie techniczne,
- **Saliego**, autora moda **Throwback**, za zgodę na użycie modeli 3D,
- **Prażanina**, **Zębatki**, **Rahola**, **Kao**, **Gelwego** i wszystkich, którzy pomagają przy modzie.

Część głosów wygenerowano w ElevenLabs.
