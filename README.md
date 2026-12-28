<p align="center"><img src="SSMod/modbanner.png" alt="Soviet Supremacy"></p>

# Sowiecka Supremacja

**Polski** | [English](README_EN.md)

Modyfikacja do gry **Original War** z nową kampanią rosyjską, nowym uzbrojeniem, budynkami i technologiami oraz rozbudowanym interfejsem. Mod jest po polsku i po angielsku.

> Mod jest w trakcie tworzenia. Balans i część zawartości mogą się jeszcze zmienić.

## Spis treści

- [Instalacja](#instalacja)
- [Kampania](#kampania)
- [Klasy postaci](#klasy-postaci)
- [System zarządzania oficerami](#system-zarządzania-oficerami)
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

Nowa kampania rosyjska opowiada historię porucznika Stojana Jakoticza. Trafia on na Syberię sam, bez swojego plutonu, i zaczyna od małego posterunku na północy, który dopiero zbiera rozrzuconych po okolicy żołnierzy.

| Nr | Misja | O czym jest | Stan |
|---|---|---|---|
| 1 | Nowy Początek | Rozpoznanie okolicy, budowa posterunku i obrona przed amerykańskim szturmem | grywalna |
| 2 | Rewanż | Zasadzka na amerykańskie konwoje, a potem atak na ich bazy | grywalna |
| 3 | Chłopiec na Posyłki | Walka o kopalnię alaskitu i obrona bazy przeładunkowej | grywalna |
| 4 | Ostatni Bastion | Obrona wielkiej bazy Lenina przed arabskimi najemnikami i kontratak | grywalna, w testach |
| 5 | Szept Cienia | | w przygotowaniu |

- **Mapa świata.** Misje wybiera się na interaktywnej mapie zamiast w drzewku. Ukończenie misji odblokowuje następną, a kliknięcie ukończonej pokazuje wyniki, medale i poziom trudności. Jednym przyciskiem można wrócić do klasycznego drzewka.
- **Cele dodatkowe i medale.** Cele dodatkowe nie są obowiązkowe, ale wpływają na medale na koniec misji.
- **Postacie przechodzą dalej.** Ludzie, których uratujesz i wyszkolisz, wracają w kolejnych misjach.
- **Sekrety.** W każdej misji coś jest ukryte. Za znaleziony sekret Jakoticz dostaje dodatkowe doświadczenie w wybranej umiejętności.
- **Podpowiedzi.** Na początku kampanii można włączyć dodatkowe podpowiedzi o nowych broniach i zmianach w balansie.
- **Oprawa.** Własne dialogi z głosami, nowe postacie i ekrany wczytywania.

### Osiągnięcia

W misjach 1–4 jest 25 osiągnięć z własnymi ikonami. Kolor tła ikony oznacza trudność: zielony, żółty, czerwony, a różowy to wyzwanie na osobne przejście misji. Niebieskie są sekrety, których opis widać dopiero po zdobyciu. Osiągnięcia zapisują się lokalnie i nie trafiają na Steam.

<details>
<summary>Lista osiągnięć (bez sekretów)</summary>

| Misja | Osiągnięcie | Za co |
|---|---|---|
| 1 | Zwiadowca | Odkryj jaskinię, tygrysy i drogę, zanim dojdziesz do posterunku. |
| 1 | Mały park maszynowy | Zbuduj 5 pojazdów. |
| 1 | Znajdziemy cię | Uratuj Stefana. |
| 1 | Jak dzieci we mgle | Podczas szturmu Amerykanów zabij najpierw ich dowódcę. |
| 2 | Szukajcie, a znajdziecie | Znajdź Tatianę, zanim ona znajdzie ciebie. |
| 2 | Ani kroku w tył | Ukończ misję bez utraty budynku. |
| 2 | Strajk w fabryce | Ukończ misję, nie budując żadnego pojazdu poza komorą transportową. |
| 2 | Straż graniczna | Nie pozwól uciec nikomu z amerykańskich konwojów. |
| 2 | Złomiarz | Rozmontuj w fabryce 5 amerykańskich pojazdów. |
| 3 | Oddawaj kopalnię! | Odbij kopalnię Owsiejenki w ciągu 10 minut od jej utraty. |
| 3 | Ropa jest passé | Ukończ misję, budując pojazdy tylko z silnikiem na syberyt. |
| 3 | Drwal | Wykarczuj buldożerem 50 drzew. |
| 3 | Koniec patrolu | Zniszcz wszystkie patrole Amerykanów, zanim padnie Terminal. |
| 4 | Żelazna kurtyna | Nie pozwól, by posterunek Gajdara upadł przed odwrotem. |
| 4 | Ponad normę | Dostarcz do Lenina dodatkowe surowce. |
| 4 | Wracajcie, skąd przyszliście! | Odzyskaj bazę Zinowjewa przed odwrotem. |
| 4 | Blitzkrieg na blitzkrieg | Przejmij wszystkie 3 bazy w ciągu 15 minut od początku kontrataku. |
| 4 | Cmentarzysko maszyn | Zniszcz 50 pojazdów wroga. |
| 4 | Szkolimy elitę | Ukończ misję bez utraty człowieka. |
| 4 | Małe jest piękne | Ukończ misję, nie budując żadnego ciężkiego działa. |

</details>

## Klasy postaci

### Saper

Nowa klasa dostępna dla wszystkich nacji. Saper to specjalista od min, a nie żołnierz pierwszej linii.

- **Uzbrojenie:** pistolet maszynowy o zasięgu 1–6 heksów. Zadaje mniej obrażeń niż karabin zwykłego żołnierza i ma krótszy zasięg (żołnierz strzela na 1–8 heksów).
- **Ruch i wzrok:** jest trochę wolniejszy od innych, bo dźwiga ciężki plecak, ale widzi nieco dalej niż żołnierz.
- **Miny:** stawia miny specjalne swojej nacji, opisane w sekcji [Miny](#miny). Ma na to osobną kartę rozkazów z plecakiem.
- **Jak go zdobyć:** trzeba zbadać Materiały wybuchowe, a potem przebrać człowieka w koszarach lub zbrojowni.
- **Wygląd:** własny model 3D z dużym plecakiem, osobny dla każdej nacji i obu płci.

### Oficer

Klasa dla wybranych postaci fabularnych, takich jak Jakoticz. Zwykłego żołnierza nie da się na nią przebrać.

- **Uzbrojenie:** pistolet o zasięgu 1–8 heksów, czyli o 2 heksy dalej niż pistolet inżyniera, mechanika i naukowca. Zadaje też większe obrażenia i ma własny dźwięk strzału.
- **Wzrok:** oficer widzi dalej niż zwykli ludzie. Lepszy wzrok ma tylko snajper.
- **Ruch:** jest szybki i umie się czołgać.
- **Dowodzenie:** klasa oficera ma dawać dostęp do radia i [systemu zarządzania oficerami](#system-zarządzania-oficerami).
- **Wygląd:** własne modele oficera i oficerki w płaszczu oraz mundur na portretach, z elementami w kolorze strony.

### Szejk

Arabska klasa, która walczy wręcz mieczem i strzela z pistoletu na 2–9 heksów. W modzie wybrane postacie mogą się na nią przebrać w trakcie gry, tak jak na snajpera czy moździerzystę.

### Bazooker

Ma teraz stały wybór amunicji: zwykła rakieta, przestrzenna (odrzuca cel teleportacją) albo czasowa (spowalnia). Wybór nie kasuje się po strzale. Bazooker może też strzelać we wskazane miejsce na ziemi, a jego pociski wyglądają inaczej u każdej nacji.

## System zarządzania oficerami

> Mechanika i okna są już zrobione i działają na mapie testowej. Do kampanii system wejdzie od 5. misji, w drugiej subkampanii. Liczby i szczegóły mogą się jeszcze zmienić.

Jakoticz dostaje pod komendę trzech oficerów. Kontaktuje się z nimi przez radio: przycisk **RADIO** nad portretem otwiera okno z radiem i raportem o każdym z nich.

| Oficer | Specjalizacja | Jakie posiłki przysyła |
|---|---|---|
| Kapitan Iwan Piotrowicz Bieriezow | ofensywa, technologie komputerowe i uzbrojenie | kolumnę pancerną: ciężkie działa i wyrzutnie rakiet |
| Porucznik Natasza Fiodorowna Stepanowna | logistyka, ochrona obiektów, ewakuacja | konwój z surowcami: skrzynie, ropa i syberyt |
| Porucznik Dimitrij Olegowicz Czarnewicz | obrona, wzmacnianie baz i posterunków | oddział ludzi |

**Zadania od dowództwa.** W trakcie misji dowództwo zleca zadanie, na przykład eskortę rannych. Wybierasz, którego oficera wysłać, i nie możesz już zmienić decyzji. W następnej misji dowiadujesz się, czy wybór był trafny. Dobry wybór daje oficerowi 2 punkty umiejętności, przeciętny 1, a zły żadnego. Jeśli nie wyślesz nikogo, dowództwo nie będzie zadowolone.

**Posiłki.** Z tego samego radia wzywasz wsparcie. Dociera po około 2 minutach. Oficer, który przysłał posiłki, nie może w tej samej misji pojechać na zadanie, a wysłany na zadanie nie przyśle posiłków. Trzeba więc wybrać, do czego kto jest bardziej potrzebny.

**Drzewka umiejętności.** Za punkty rozwijasz oficera. Każdy ma własne drzewko z dwiema gałęziami, a rozwinięcie obu odblokowuje dodatkowe ulepszenia między nimi.

- **Bieriezow:** więcej pojazdów, wymiana wyrzutni na rakiety dalekiego zasięgu i ciężkich dział na „Dewastatory”, silniki na syberyt.
- **Stepanowna:** większe dostawy skrzyń, ropy i syberytu, a jedna ciężarówka może zostać pod twoją komendą.
- **Czarnewicz:** więcej ludzi różnych specjalności, wyższe umiejętności, dźwig i snajperzy ze zdobycznymi karabinami.
- **Wszyscy:** radar w składzie posiłków i możliwość wezwania ich dwa razy w jednej misji.

**Lojalność.** Trafne decyzje ją zwiększają, a złe wybory i każde wezwanie posiłków zmniejszają. Oficera nie da się stracić w zwykłej misji, ale jego lojalność będzie miała znaczenie w dalszej części fabuły.

## Nowe jednostki i uzbrojenie

Zasięgi podane są w heksach, bez ulepszeń.

### Amerykanie

| Broń | Zasięg | Opis | Rozbudowy fabryki |
|---|---|---|---|
| Laser jonowy | 5–12 | Ciągła wiązka, która pali wszystko na swojej drodze | laserowa, zaawansowana |
| Działo salwowe | 6–15 | Seria 3 szybkich strzałów, potem przeładowanie. Najlepsze przeciw pojazdom | komputerowa, zaawansowana, dział |
| Działo syberytowe | 6–15 | Bardzo groźne dla ludzi, zostawia promieniowanie. Wymaga silnika na syberyt | zaawansowana, dział, syberytowa |
| Artyleria | 15–35 | Ogromne obrażenia i duży rozrzut. Nie strzela w ruchu, tylko na ciężkie gąsienice i wieżyczki | dział, zaawansowana |
| Rakietnica Calliope | 8–18 | Salwa 5 rakiet, potem długie przeładowanie. Mocna przeciw piechocie i budynkom | rakietowa |
| Wyrzutnia długich rakiet | 8–23 | Broń oblężnicza o dużym rozrzucie, z modelem wzorowanym na wczesnych wersjach gry | rakietowa Mk. 2 |

### Arabowie

| Broń lub podwozie | Zasięg | Opis | Rozbudowy fabryki |
|---|---|---|---|
| Granatnik samobieżny | 6–14 | Seria 3 pocisków spadających łukiem, także za przeszkody | dział |
| Ciężkie działo | 4–14 | Mocne działo do walki z pojazdami i budynkami | dział |
| Miotacz ciekłego syberytu | 2–9 | Zielony płomień, który pali piechotę i budynki, a na ziemi zostawia promieniowanie | pojemników, syberytowa |
| Bomba biologiczna | – | Samobieżny ładunek jednorazowy. Zostawia skażenie na 10 sekund, a po badaniach biologicznych na 20 | syberytowa |
| Wyrzutnia min | – | Stawia do 10 min, także całe pole naraz, i detonuje je na rozkaz | pojemników, radiowa |
| Dźwig | – | Arabski odpowiednik dźwigu innych nacji | pojemników |
| Ciężki poduszkowiec | – | Podwozie pod większe uzbrojenie, tylko z silnikiem na syberyt | poduszkowców |

### Rosjanie

| Broń lub podwozie | Zasięg | Opis | Rozbudowy fabryki |
|---|---|---|---|
| Działo „Dewastator” | 7–17 | Salwa z 4 luf naraz. Niszczy pojazdy i budynki, ale nie trafi celu tuż obok | dział, zaawansowana |
| Miotacz ognia | 3–11 | Pali piechotę, budynki i drzewa | dział |
| Trał przeciwminowy | – | Bardzo wolny i bardzo wytrzymały. Usuwa miny z obszaru 10×10 heksów i karczuje zarośla | gąsienicowa, cywilna |
| Spowalniacz czasu | – | Pole spowalniające można teraz włączać i wyłączać | syberytowa |
| Radar | – | Ogromne pole widzenia, które ignoruje przeszkody i rośnie z ulepszeniami komputerów | radarowa |
| Duży transportowiec | – | Komora na większy ładunek | cywilna |
| Stacja naprawcza | 1–5 | Dźwig na wieżyczce, który sam naprawia pojazdy i budynki w pobliżu | – |
| Superciężkie podwozie | – | Potężne gąsienice pod najcięższą broń, bez silnika spalinowego | gąsienicowa, zaawansowana |
| Silnik Tesli | – | Napęd elektryczny ładowany przy [Wieży Tesli](#wieża-tesli-i-silnik-tesli) | zaawansowana |

### Miny

Miny specjalne stawia [saper](#saper), każda nacja własne. Każdy rodzaj ma na mapie animowany znaczek w innym kolorze. Widzi go właściciel miny i ten, kto ją wykryje.

| Mina | Nacja | Działanie | Znaczek |
|---|---|---|---|
| Usypiająca | Amerykanie | Chmura gazu usypia ludzi i kierowców w promieniu 4 heksów, także własnych. Czas snu rośnie z badaniami, od 2 do 8 sekund | niebieski |
| Skażająca | Arabowie | Zostawia promieniowanie, które rani ludzi | zielony |
| Spowalniająca | Rosjanie | Spowalnia czas wokół wybuchu. Zasięg i czas trwania rosną z badaniami | żółty |
| Teleportacyjna | Rosjanie | Rozrzuca jednostki w pobliżu na różne strony. Odległość rośnie z badaniami | turkusowy |

Miny arabskiego pojazdu mają znaczek fioletowy, a zwykłe miny czerwony, jak w oryginalnej grze.

## Budynki i technologie

### Nowe budynki

| Nacja | Budynek | Do czego służy |
|---|---|---|
| Amerykanie | Rozbudowa zaawansowanych technologii | dodatek do fabryki potrzebny do najmocniejszych broni i podwozi |
| Amerykanie | Dobudówka rakietowa Mk. 2 | ulepszenie zwykłej dobudówki, potrzebne do długich rakiet i rakiet z syberytem |
| Amerykanie | Elektrownia na alaskit Mk. 2 | drugi poziom elektrowni, daje 20 energii więcej |
| Amerykanie | Rozbudowa kriogeniczna | nowa rozbudowa fabryki, dostępna po zbadaniu Kriogeniki |
| Amerykanie | Laboratorium biologiczne | osobny moduł laboratorium |
| Arabowie | Rozbudowa dla poduszkowców | dodatek do fabryki potrzebny do poduszkowców |
| Arabowie | Zdalna wieżyczka | wieżyczka z własnym modelem i obrotową głowicą |
| Rosjanie | Rozbudowa zaawansowanych technologii | rosyjski odpowiednik amerykańskiej, między innymi dla „Dewastatora” i silnika Tesli |
| Rosjanie | Placówka górnicza syberytu | ulepszona kopalnia, dostępna po Obróbce rudy syberytu |
| Rosjanie | Wieża Tesli | elektrownia ładująca pojazdy |
| Wszyscy | Laboratorium chemiczne | nowa gałąź badań |

### Wieża Tesli i silnik Tesli

- Wieża sama gromadzi energię, od 5 do 20 punktów. Kolejne podstawowe rozwinięcia technologii podnoszą ten limit do 25, 35 i 50 i przyspieszają ładowanie.
- Kilka wież zbiera energię szybciej.
- Pojazd z silnikiem Tesli ładuje się, gdy stoi blisko wieży: 1 punkt energii to 5% baterii. Widać wtedy wiązkę i migoczące światło.
- Wieża zawsze zostawia 5 punktów dla bazy i wtedy przestaje ładować.
- Bateria powoli się rozładowuje, także na postoju. Rozładowany pojazd mechanik może dopchać do wieży.

### Nowe badania

| Badanie | Nacja | Co daje |
|---|---|---|
| Automatyka | Amerykanie, Rosjanie | rozbudowę fabryki dla zaawansowanych technologii |
| Działa długolufowe | Amerykanie, Rosjanie | artylerię albo „Dewastatora” |
| Superciężkie podwozie | Rosjanie | superciężkie podwozie gąsienicowe |
| Wzmocniona konstrukcja nośna | Arabowie | ciężki poduszkowiec |
| Kriogenika | Amerykanie | rozbudowę kriogeniczną fabryki |
| Technologie chemiczne 1–3 | wszyscy | rozwój nowego laboratorium |
| Komputery 4 i 5 | Amerykanie, Rosjanie | lepsze sterowanie komputerowe i większy zasięg rosyjskiego radaru |
| Detektor min | Amerykanie | skanowanie terenu radarem w poszukiwaniu min |
| Planowanie pól minowych | Arabowie | wyrzutnię min |
| Optymalizator mocy | Amerykanie | wydajniejsze elektrownie na ropę i słoneczne |
| Wzmocnione pompy | Arabowie | szybsze wydobycie ropy |
| Obróbka rudy syberytu | Rosjanie | szybsze wydobycie syberytu |
| Energia Tesli i Silnik Tesli | Rosjanie | wieżę Tesli i pojazdy, które się z niej ładują |

> Najnowsza zawartość jest na razie wyłączona w kampanii i działa tylko poza nią. Dotyczy to Tesli, laboratoriów chemicznych, amerykańskiego laboratorium biologicznego, dobudówki Mk. 2, kriogeniki, superciężkiego podwozia oraz Automatyki, Wzmocnionej konstrukcji nośnej i Dział długolufowych, a więc też sprzętu, który ich wymaga: artylerii, „Dewastatora”, ciężkiego poduszkowca, miotacza ciekłego syberytu i amerykańskich długich rakiet. Do misji wejdzie później, razem z fabułą.

## Interfejs i dodatki Lua

Dodatki oznaczone gwiazdką można włączyć lub wyłączyć w opcjach gry, w zakładce **Dodatki moda**. Zmiany działają od razu, także w trakcie misji, i zapisują się dla wszystkich profili.

### Produkcja i informacje

- **Podgląd produkcji** \*: okienka nad przyciskiem RADIO pokazują trwającą produkcję, badania i budowę. Najstarsze zadanie jest na dole, a gdy się skończy, reszta zjeżdża niżej.
- **Procenty na paskach postępu** \*: dokładnie widać, ile budowy, produkcji lub badań jest już gotowe.
- **Pasek doświadczenia** \*: pod każdą umiejętnością postaci widać, ile brakuje do następnego poziomu.
- **Zegar misji** \*: czas gry i poziom trudności na górze ekranu.
- **Licznik sekretów** \*: czerwona gwiazdka obok zegara, która po znalezieniu wszystkich robi się złota.

### Na mapie

- **Zasięgi** \*: skład i magazyn przy stawianiu i po zaznaczeniu, broń wybrana na wieżyczkę lub bunkier oraz wykrywanie min. Uwzględniają zbadane ulepszenia.
- **Punkt zbiórki fabryki**: nowe pojazdy same jadą we wskazane miejsce.
- **Numery grup 1–9** nad jednostkami.
- **Kolorowe znaczki min**, inne dla każdego rodzaju.

### Menu i dialogi

- **Dwa portrety w scenkach** \*: obaj rozmówcy są na dolnym pasie, a tekst między nimi.
- **Nowe okna pytań** w kolorach strony, którą grasz.
- **Mapa kampanii, lista osiągnięć i nowe ekrany wczytywania.**
- **Przycisk „Opcje”** w menu pod F10/Esc, bez wychodzenia z misji.
- **Klasyczne menu** jest w modzie zawsze włączone i nie zmienia ustawień zwykłej gry.
- **Grupy technologii** wyszarzają się, gdy wszystko w nich jest już zbadane.

### Nowe rozkazy

| Kto | Rozkaz |
|---|---|
| Snajper | spojrzenie przez lunetę: przez chwilę widać odległy obszar, większy po rozwinięciu optyki |
| Buldożer | wycięcie drzew na wskazanym obszarze |
| Miotacz ognia | wypalenie drzew na wskazanym obszarze |
| Trał | rozminowanie obszaru 10×10 heksów |
| Wyrzutnia min | postawienie miny, całego pola minowego i zdalna detonacja |
| Radar amerykański | skanowanie okolicy w promieniu 10 heksów w poszukiwaniu min |
| Spowalniacz czasu | włączenie i wyłączenie pola |
| Bazooker | stały wybór amunicji i strzał w ziemię |

### Konsola

- `muzyka next` lub `music next` pomija bieżący utwór
- `sigma`: sprawdź samemu

## Zmiany i ulepszenia

**Rozgrywka**
- Zaawansowane bronie i podwozia mogą wymagać kilku rozbudów fabryki naraz.
- Poduszkowce mają własną rozbudowę fabryki.
- Inżynierowie mogą pracować w kopalni syberytu. Każdy dokłada do składu 1 syberyt co 10 sekund i zdobywa doświadczenie.
- Ludzie siedzący w koszarach i zbrojowni szkolą się w walce.
- Promieniowanie z nowych broni rani tylko ludzi na zewnątrz, a postacie na nie reagują.
- Rosyjska wyrzutnia rakiet dalekiego zasięgu może atakować wskazane miejsce na ziemi.

**Grafika i dźwięk**
- Osobne pociski rakiet dla każdej nacji, z ogniem wychodzącym z dyszy, i własny pocisk amerykańskiej artylerii.
- Nowe modele broni, budynków, saperów i oficerów.
- Zwykły amerykański żołnierz nie nosi już plecaka, dzięki czemu łatwiej odróżnić go od sapera.
- Nowy model amerykańskiego magazynu z etapami budowy i zniszczeniami.
- Zdjęcia nowych części i symbole broni w alternatywnym interfejsie fabryki.
- Ścieżka dźwiękowa z Sand of Siberia.

**Najważniejsze poprawki**
- Granatnik samobieżny nie strzela już przez całą mapę.
- Miny poprawnie spowalniają, teleportują i skażają.
- Dewastator można zamontować na ciężkim podwoziu.
- Ulepszenia nowych broni działają też na wieżyczkach i bunkrach.
- Przyciski zmiany klasy pokazują się tylko wtedy, gdy mają sens.

Pełna lista jest w [zamkniętych zgłoszeniach](https://github.com/Mietek125/Soviet-Supremacy/issues?q=is%3Aissue+is%3Aclosed).

## W przygotowaniu

- kolejne misje kampanii
- wprowadzenie [systemu zarządzania oficerami](https://github.com/Mietek125/Soviet-Supremacy/issues/5) do drugiej subkampanii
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

Biblioteka `Soviet_Interface` daje misjom gotowe elementy fabularne: filmowe napisy z miejscem i godziną, okna dokumentów, dziennik z notatkami i relacjami postaci, wybór drużyny za punkty, garaż z pojazdami do kupienia oraz lampy i poświaty na mapie. Opis funkcji i przykłady są na początku pliku `SSMod/Libraries/Soviet_Interface.src`.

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
