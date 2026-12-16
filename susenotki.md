# 1. SYSTEM PLIKÓW

## Wprowadzenie

Pliki w linuksie są case sensitive czyli plik a PLIK to dwa różne pliki.

Max 255 znaków, dozwolone są Ą Ę Ó Ś etc.

Rozszerzenia nie mają specjalnego znaczenia.

linuks sprawdza jakim plikiem jest plik bazując na zawartości, nie rozszerzeniu pliku.

Standard hierarchii systemu plików w linuksie i innych systemach unix to FHS. Jego początkiem jest katalog główny root `/`.

## 1.1 Ważne katalogi w Linuksie

### `/bin/`

pliki niezbędne do użycia systemu, takie jak powłoka bash, ważne polecenia, wiekszość poleceń związanych z konfiguracją. Np. `/bin/bash`, `/bin/cat`

### `/sbin/`

pliki wykonywalne przeznaczone tylko dla admina (roota).

### `/lib/`

pliki współdzielone wymagane przez programy z `/bin/` oraz `/sbin/`, moduły jądra nie wkompilowane w niego są w `/lib/modules`.

### `/etc/`

pliki konfiguracyjne systemu, prawie wszytskie pliki są to zwykłe pliki ASCII, można je edytować normalnymi edytorami tekstu typu nano czy vi. Zwykły użytkownik może wyświetlać pliki z tego katalogu ale nie je edytować. `/etc/` nie przechowuje plików wykonywalnych.

### `/dev/`

definicje urządzeń, komponenty komputera reprezentowane jako pliki. Są dwa rodzaje takich plików.

- Pliki znakowe czyli dla drukarek, mysz itd.
- Pliki blokowe czyli dyski, napędy cd lub czy RAM.

### `/usr/`

"Unix Specific Resources" zawiera szereg podkatalogów z programami aplikacji, plikami graficznych interfejsów, lokalnie instalowanymi programami oraz współdzielone katalogi z dokukmentacją.

### `/tmp/`

pliki tymczasowe niezbędne dla niektórych programów.

### `/var/`

katalog zmiennych, zawiera podkatalogi składujące dynamiczne pliki np bufory dzienniki itd

### `/home/`

zawiera podkatalogi będące katalogami domowymi użytkowników, posiada pliki personalne użytkownika oraz pliki konfiguracyjne do środowiska użytkownika np:

- `.profile` prywatne skrypty logowania dla użytkownika
- `.bashrc` pliki konfiguracyjne powłoki bash
- `.bash_history` lista poleceń wykonywanych wcześniej w powłoce bash

### `/root/`

Katalog domowy admina systemu, nie jest ulokowany w `/home/`

### `/srv/`

pliki związane z usługami na serwerze, zawiera podkatalogi dla różnych usług sieciowych

### `/boot/`

pliki niezbędne do uruchomienia sytemu ora podtsawowe jądro sytemu bez plików zawiera informacje związane z master boot record

### `/proc/`

katalog plików procesów przechowuje informacj eo nich i związane z sytemem nie zawiera rzeczywistych plików, nie zajmuje miejsca na dysku twardym.

## 1.2 Adresowanie względne i bezwględne w linuksie

- bezwględne zaczynająca się w katalogu `/`, pokazujemy polożenie obiektu niezależnie od umiejscowienia w systemie plików
- zaczynamy od swojego położenia w systemie plików i podajemy jak z tego miejsca trafić do docelowego obiektu

Przykładowo: Znajdujemy się w `/home/iwan/` a chcemy dostać się do `/home/iwan/notki/susenotki.txt`

ścieżka bezwzględna: cd `/home/iwan/notki/` ścieżka względna: cd notki/

## 1.3 Typy plików w linuksie

### Normalne

np. teksts, programy, obrazki itd,nie ma podziału na nazwę pliku i typ pliku

### Katalogi

Katalogi zawierają dwa wpisy za pomocą których uzyskiwany jest hierarchiczny system plików.

- Jeden z wpisów (“.”) odnosi się do bieżącego katalogu.
- Drugi (“..”) wskazuje na wyjście jeden poziom wyżej w hierarchii.

### Pliki urządzeń

każdy komponent jest reprezentowany jako plik urządzenia, reprezentują one łącza pomięfzy elementami sprzętu w jądzrze i aplikacjach, każdy program który chce uzyskać dostęp do sprzętu musi ten dostęp uzyskać przez odppwiedni plik urządzenia.

### Linki - łącza

odniesienia do plików ulokowanych gdzie indziej w systemie plików

### Gniazda

specjalny plik który umożliwia wymianę danych pomiędzy dwoma lokalnymi procesami

### FIFO (first in first out)

określa plik i algorytm wymiany danych między procesami, może wymieniać dane w jednym kierunku.

## 1.4 Zarządanie plikami z linii poleceń

### 1.4.1 Wyświetlanie informacji

Polecenie ls

- "ls": pokazywanie zawartości katalogów
  - "ls -a" wyświetla również ukryte pliki
  - "ls -F" podaje typ pliku po każdej nazwie `/` katalog, * plik wykonywalny, "I"" dla FIO, @ dla łącz
  - "ls -l" długa szczegółowa lista wytszkich plików, pozowlenia rozmiard itd
  - "ls -t" posortowane zgodnie z datą modyfikacji
  - "ls -r" pokazuje podkatalogi
  - "ls -u" sortuje zgodnie z datą dostępu

Polecenie cd

- "cd": przechodzenie między katalogami
  - "cd test" przechodzi do test "cd `/etc` przechodzi do ścieżkia absolutnej `/etc`"
  - "cd" przechodzi do katalogu docelowego
  - "cd.." zmiana o katalog wyżej
  - "cd..`/..`" zmiana o dwa poziomy niżej
  - "cd - " przechodzi do ostatniego podanego katalogu

Polecenie pwd

- "pwd": wyświetla aktualną ścieżkia
  - "pwd -P" wyświetla bez lączy symbolicznych

### 1.4.2 Tworzenie i podgląd plików

Polecenie touch

- "touch": tworzy pliki
  - "touch plik1" tworzy plik o nazwie plik1
  - "touch -a" zmienia czas ostatniego odczytu dokukmentu
  - "touch -m" zmienia czas ostatniej modyfikacji
  - "touch -r plik1" ustawia znacznik czasu pliku zamiast czasu bieżącego
  - "touch -t time" ustawia dowolny czas
- format: [[CC]YY]MMDDhhmm.[ss]
- [[Wiek]Rok] miesiąc dzień godzina minuty [sekundy],
- po dwie cyfry w każdym przypadkju

Polecenie cat

- "cat plik1": wyświetla zawartość plik1
  - "cat > plik1" tworzy plik1, edycję kończy się CTRl+D
  - "cat >> plik1" dopisuje informacje do plik1

Polecenie less

- "less plik1": wyświetla plik1 strona po stronie Skróty klawiszowe podczas przeglądania zawartości pliku:
- spacja Przesuniecie jeden ekran w dół
- b Przesunięcie jeden ekran w górę
- Strzałka w dół Przesuniecie jedną linijkę w dół
- Strzałka w górę Przesuniecie jedną linijkę w górę
- `/wzorzec` Szukanie wybranego wzorca w przód od bieżącej pozycji kursora
- ?wzorzec Szukanie wzorca w tył od bieżącej pozycji kursora
- n Przejście do następnego znalezionego słowa
- N Przejście do poprzedniego znalezionego słowa
- q Wyjście z polecenia

Polecenia head i tail

- "head": pokazuje pierwsze 10 linijek pliku
  - "tail": pokazuje 10 ostatnich linijek pliku "head plik1", "tail plik1" head pokazuje pierwsze 10 linijek plik1 a tail 10 ostatnich
  - "head -n liczba plik1" wyświetla podaną liczbę pierwszych linijek z plik1
  - "tail -n liczba plik1" wyświetla podaną liczbę ostatnich linijek z plik1
  - "tail -f plik1" wyświetla uaktualniany widok ostatnich lininijek pliku, aby je zakończyc CTRL+C

### 1.4.3 Paraca z plikami i katalogami

Polecenie mv

- "mv" przenosi pliki
  - "mv nazwapliku miejsce" przenosi podany plik do podanego miejsca
  - "mv *`.txt` `/tmp`" przenosi wszytskie pliki z rozszerzeniem txt do `/tmp`
  - "mv plik1 nowy_plik1" zmienia nazwę plik1 na nowy_plik1
  - "-i" zadaje pytanie przed zmianą nazwy lub przeniesieniem
  - "-u" przenosi tylko gdy w miejscu przeznaczenia dany plik nie istenieje

Polecenie cp

- "cp" kopiuje pliki i katalogi
  - "cp plik miejsce_docelowe" kopiuje dany plik do wybranego miejsca docelowego
  - "-i" aby potwierdzić przed kopiowaniem
  - "-r" kopiuje folder razem z plikami i podfolderami
  - "-a,-archive" działa jak -R ale linki, uprawnienia, właściciele i znaczniki czasu nie ulegają zmianie
  - "-l,-link" łączy pliki zamiast je skopiować
  - "-s" tworzy lącze symboliczne zamiast kopiować
  - "-u" kopiuje tylko jełsi plik żródłowy jest nowszy lub docelowy lub go nie ma aby skopiować tylko zawartość katalogu a nie cały katalog docelowy katalog musi istnieć

Polecenie mkdir

- "mkdir" tworzy katalogi
  - "mkdir nazwa_katalogu" tworzy katalog o podanej nazwie
  - "-p" pozwala tworzyć całą ścieżkę np. "mkdir -p notatki/egzamin"

Polecenie rmdir

- "rmdir" usuwa puste katalogi
  - "rmdir nazwa_katalogu" usuwa podany pusty katalog

Polecenie rm

- "rm" usuwa pliki
  - "rm nazwa_pliku" usuwa podany plik
  - "rm -i nazwa_pliku" pyta przed usunieciem
  - "-r" umożliwia usunięcie całych katalogów z zawartości
  - "-f" nie pyta o potwierdzenie gdy pliki są tylko do odczytu

Autor poleca sudo rm -rf `/`*:3

### 1.4.4 Linki

Polecenie ln

- "ln" tworzy odnośniki do plików

# 2. PRACA Z POWŁOKĄ

## 2.1 Podstawy powłok

Powłoka jest to program pośredniczący między jądrem systemu a użytkownikiem

Przykładowe powłoki:

- bin/sh - jest to przodek wszystkich innych powłok systemów UNIX-owych, ale brakuje jej wielu przydatnych możliwości
- `/bin/bash` - domyślna powłoka systemów linuxowych
- `/bin/csh` - składnia i konstrukcje używane w tej powłoce są bardzo podobne do znanych z języka C
- `/bin/tcsh` - Jest to bardziej rozbudowana wersja powłoki C Shell
- `/bin/ksh` - Jest to jedna z najpopularniejszych powłok UNIX-owych, ale nie jest ona zwykle używana w systemach linuxowych

Przydatne polecenia:

- "echo $SHELL" pokazuje nazwę powłoki której się używa
- "su" przelogowyuje na root
- "su użytkownik" przelogowuje na wybranego użytkownika, wychodzi się "exit"

Rodzaje powłok

- Login shell: powłoka która pozwala logować się do systemu
- No-login shell
- interactive shell (wejście wyjście przypisane do terminala)
- Non-interactive shell (skrypty)

Pliki uruchomieniowe

Plik `.bash_profile`

- zawsze czytany po wczytaniu `/etc/profile` gdy logujemy się w trybie tekstowym
- własną kofigurację powinno umieszczać się w `.bashrc` w katalogu domowym a w `.bash_profile` odwołanie do niego wtedy gdy odczytywany jest `.bash_profile` to zostaje odczytany `.bashrc`

Inne pliki:

Plik `.bash_logout`

- Ten plik spełnia rolę przeciwną do pliku `.bash_profile`. Polecenia w nim zawarte są wykonywane gdy wylogowujemy się z konta.

Plik `.bashrc`

- Ten plik jest czytany gdy uruchamiamy terminal w środowisku graficznym. Nie jest wtedy czytany plik `.bash_profile` i dla tego lepiej w `.bashrc` umieścić konfigurację.
- Jest możliwa zmiana domyślnych ustawień systemowych z pliku `/etc/profile` takich jak: znak zachęty, ścieżki poleceń, zmienne środowiskowe. Można też dodać własne aliasy.

Plik `.profile`

- Większość aliasów dobrze jest umieścić w `.bashrc`, ale są aliasy które przydają się w MindnightCommander

Klawisze w powłoce

- góra: poprzednia komenda
- doł: nastepna komenda z historii
- lewo: litera wstecz
- prawo: litear naprzód
- TAB: dokończenie automatycznie nazwy pliku
- CTRL+R: wyszukanie w historii pasującego polecenia

## 2.2 Zmienne i aliasy

Zmienne służą do określania konfiguracji powłoki i są one dostępne dla wszystkich procesów potomnych a Aliasy są to skróty, które przyspieszają naszą pracę z powłoką

### 2.2.1 Przydatne zmienne

Polecenie env wypisuje zmienne

- HISTFILE - określa nazwę pliku historii
- HISTSIZE - rozmiar historii
- EDITOR - domyślny edytor
- PATH - ścieżka przeszukiwania
- PS1 - znak zachety pierwszego poziomu, [patrz: znak zachęty]
- PS2 - znak zachety drugiego poziomu, [patrz: znak zachęty]
- PWD - określa nazwę bieżącego katalogu,
- HOSTNAME - nazwa komputera,
- MAIL - ścieżka gdzie przychodzą dla nas listy

### 2.2.2 Aliasy

"alias nazwa_aliasu="komenda opcje" - tworzy alias dla wybranego polecenia

Przykładowo:

alias fetch="hyfetch"

alias fajnakomenda="sudo rm -rf `/`*"

Uwaga: utworzone z lini poleceń aliasy stają się nieaktualne po wylogowaniu, aby były permanentne należy dopisać je do jednego z plików konfiguracyjnych np. `.bashrc`

"unalias nazwa_aliasu" usuwa dany alias

## 2.3 Symoble wieloznaczne

- "*" zastępuje dowolny znak lub ich ciąg
- ? zastępuje dowolny znak
- [...], które zastępuje dowolny znak występujący pomiędzy nawisami
- [0-9] każdy znak od 0 do 9
- [a-e k-s] znaki z zakresu a-e i k-s

## 2.4 Uruchamianie skryptów i programów

- ".`/skrypt.sh`" uruchamia skyrpt.sh

Uruchamianie programów w tle

- "program &"
- "jobs" programy uruchomione w tle

## 2.5 Strumienie

Każdy program standardowo komunikuje się z trzema strumieniami:

- wejściowym oznaczany numerem 0
- wyjściowym oznaczany numerem 1
- błędów oznaczany numerem 2

Widoczne są jako pliki w `/dev/fd` pod tymi numerami lub jako urządzenia `/dev/stdin`, `/dev/stdout` i `/dev/stderr.`

Przekierowanie wejścia: program < plik

- Program odczyta dane z pliku

Przekierowanie wyjścia: program > plik

- Program utworzy plik i zapisze do niego swoje wyjście, jeśli plik już istnaił to zostaje nadpisany

program >. plik

- to samo co wcześniej ale dopisuje zamiast nadpisywać

program &> plik

- dołącza strumień błędów do wyjścia

## 2.6 Potoki

Jest to sekwencja jednej lub więcej komend rozdzielonych znakiem |

program_1 | program_2 | program_3

Powłoka wykonuje polecenia od lewej do prawej, wyjście programu 1 podpinane jest do wejścia programu 2 i tak dalej...

Przykłady:

- Polecenie1 | polecenie2 wyjście z 1 polecenia jest wejściem do 2
- Polecenie1 && polecenie2 polecenie 2 wykonywane jest tylko gdy polecenie 1 wykonane jest bez błędów
- Polecenie1 || polecenie 2 polecenie 2 wykonywane jest tylko gdy polecenie 1 zakończy się niepowodzeniem

## 2.7 Listy

Lista to sekwencja jednego lub więcej potoków lub programów rozdzielonych; & && lub || opcjonalnie zakończonymi znakami; & lub < nowa linia newline >

- & oznacza wykonanie w tle wybranego programu z listy i powrót z kodem 0 gdy program uda się uruchomić oraz wykonanie następnego programu program_1 & program_2 & program_3 &
- ; powoduje sekwencyjne wykonywanie komend z oczekiwaniem na wynik każdego programu; program_1; program_2; program_3
- && (AND) powoduje wyonanie drugiego programu pod warunkiem że pierwszy zwrócił 0 program_1 && program_2
- || (OR) natychmiast wykonuje program 2 tylko jeśli program 1 zakończy się błędem program_1 || program_2

Należy zaznaczyć że ewaluacja listy || zatrzymuje się przy pierwszym trafieniu. Wykonanie listy: program_1 || program_2 || program_3 || program_4 spowoduje wykonanie co najwyżej jednego programu – pierwszego, który się uda wykonać bezbłędnie.

Natomiast wykonanie: program_1 && program_2 && program_3 && program_4 da efekt odwrotny i wykonają się wszystkie programy do napotkania błędu.

## 2.8 Polecenia złożone

- psj -j pokauzje indentyfikatory grup procesów

### 2.8.1 Grupowanie procesów

Wykonujemy je za pomocą {} np. { program_1; program_2; program_3; }

Aby z takiej grupy stworzyć zadanie działające w tle dodajemy na końcu znak &

Aby zadania były wykonywane współbieżnie mozna wykonać { program_1 & program_2 & program_3 & } &

Współbieżność można osiągnąć pomiędzy listami, grupując je w osobne zadania:

-  { program_1; program_2; } & { program_3; program_4; } &

W stosunku do zadań można też używać && i || z poprzedniego podtematu

### 2.8.2 Rozwinięcie poleceń

Zamiast powtarzać polecenia różniące się małym fragmentem można wykonać rozwinięcię

Przykładowo;

Chcąc utworzyć cztery katalogi a, b,c i d można użyćpolecenia mkdir a; mkdir b; mkdir c; mkdir d Zauważmy że fragment tej listy powtarza się, możemy zastosować mkdir {a,b,c,d}

# 3. Wyszukiwanie plików

## 3.1 Polecenie find

"find ścieżka kryterium akcja"

- ścieżka definiuje część systemu plików do przszukania, jeśli nic nie jest podane bieżący katalog i jego podkatalogi są przyjmowane
- kryterium definiuje cechy które mają mieć wyszukiwane plików
- akcja określa przeznaczenie polecenia, np -print,albo -exec który wywołuje inne polecenia

Opcje polecenia find:

- -ctime [+`/-`]dni szuka plików, których modyfikacja nastąpiła nie później (nie wcześniej) niż podaną liczbę dni temu.
- -gid numer wyszukiwane są pliki, których właścicielem jest grupa o podanym identyfikatorze GID (Group ID).
- -group nazwa wyszukiwane są pliki, których właścicielem jest grupa o podanej nazwie.
- -name wzorzec wyszukiwane są pliki, których nazwa jest zgodna z podanym w poleceniu wzorcem. Jeżeli wzorzec zawiera znaki globalne (*,? ) - musi być zawarty w cudzysłowie. Jeżeli nie będzie w cudzysłowie – zostanie przekazany do interpretacji powłoce, a nie w ramach polecenia find.
- -size[+`/-`] rozmiar wyszukuje pliki większe lub mniejsze od podanej argumentem rozmiar wielkości. Argumentem jest liczba będąca wielokrotnością bloku 512 bajtów. Przyrostek „c” pozwala na podawanie ilości bajtów (np. -size -260c → pliki mniejsze od 260 bajtów), a przyrostek „k” - kilobajtów (przykład -size +600k → pliki większe od 600 kilobajtów).
- -type typ_pliku wyszukuje pliki o podanym typie.Możliwe wartości argumentu typ_pliku, to: d → katalog; f → plik; l → dowiązanie symboliczne
- -uid nume rPolecenie which wyszukuje pliki należące do użytkownika o identyfikatorze UID.
- -user nazwa wyszukuje pliki należące do określonego użytkownika.

Przykład find: find -name „naz*” -type f -print

## 3.2 Polecenie locate

Odpowiada poleceniu find -name

Locate nie jest defaultowo zainstalowane, trzeba zainstalować pakiet findutils-locate

## 3.3 Polecenie whereis

Polecenie whereis służy do szukania plików programów poleceń w systemie plików. whereis zwraca pliki binarne przy użyciu -b, strony podręcznika przy -m, lub pliki z kodem źródłowym szukanego polecenia gdy użyje sie -s.

Składnia: whereis opcja polecenie

Przykład: "whereis -b cat" zwraca "cat: `/usr/bin/cat`"

## 3.4 Polecenie which

Przeszukuje wszytskie ścieżki podane w zmiennej PATH dla danego polecenia i jako wynik zwraca pełną ścieżkę do pierwszego wystąpienia szukanego pliku

Składnia: which opcje program

Można szukać kilku komend naraz a opcja -a wyświetla wszytskie pasujące plikia nie tylko pierwszy pasujący

## 3.4 Polecenie type

Określa rodzaj wywołanego polecenia:

-wbudowane polecenie powłoki (w kodzie źródłowym powłoki),

- polecenie zewnętrzne (wywołane przez powłokę),
- alias innego polecenia,
- funkcja

Opcja -a wyświetla wszystkie instancje polecenia w systemie plików

# 4. Przeszukiwanie zawartości plików

## 4.1 Wyrażenia regularnye

Ich celem jest stworzenie wzorców podawanych jako argumenty poleceń

Podstastawowe znaki specjalne:

- ". (kropka)" dopasowuje pojedynczy znak (działa analogicznie jak znak "?")
- "$" - dopasowuje poprzedzający operator łańcuch do końca wiersza; w ogólności ów łańcuch może być wyrażeniem regularnym
- "^" - dopasowuje poprzedzający operator łańcuch do początku wiersza
- "*" - dopasowuje zero lub więcej wystąpień poprzedzającego operatora pojedynczego znaku.
- ""\"" - backslash maskuje znak specjalny. Użycie ""\"" bezpośrednio po znaku specjalnym powoduje, że ten znak specjalny, reprezentuje tylko siebie i nie będzie interpretowany w sposób szczególny. Odwrotny ukośnik użyty po zwykłym znaku reprezentuje sam siebie i nic w tym przypadku nie maskuje.
- "[ ]" - dopasowuje dowolny pojedynczy znak z zestawu między nawiasami. W nawiasach możemy podać zakres znaków (np. [1-9] bądź listę [aStw123])
- "[^ ]" - dopasowuje dowolny znak spośród tych, które nie znajdują się w nawiasach

## 4.2 Polecenia grep oraz grep

Składnia: grep szukany_wzorzec nazwa_pliku

Polecenie to przeszukuje wskazany plik szukając tekstu pasującego do wzorca i wyświetla wierze zawierające ten wzorzec

Można podawać wiele plików do przeszukania, jest kilka opcji kontrolowania wyjścia i formatu polecenia

Można podawać wzorce do wyszukania w formie wyrażeń regularnych ale aby szukać w oparciu o bardziej złożóne wzorce należy użyć egrep lub grep -E

Opcje grep:

- "-i" ignoruje wielkość liter
- "-l" wyświetla tylko nazwy plików zawierających dane wyrażenie bez wypisywania tego wyrażenia
- "-r" przeszukuje całe drzewa katalogów
- "-v" pokazuje wszytskie wierze plików bez poszukiwanego ciągu znaków
- "-n" pokazuje numery wierszy w wejście

Przykłady:

- <code>grep 'error' app.log</code> — wiersze zawierające "error"
- <code>grep '^ERROR' app.log</code> — wiersze zaczynające się od "ERROR"
- <code>grep ';$' kod.c</code> — wiersze kończące się średnikiem
- <code>grep '\.log$' lista.txt</code> — dosłowne "`.log`" na końcu wiersza
- <code>grep 'a[0-9]b' dane.txt</code> — "a", jedna cyfra 0-9 i "b"
- <code>grep '[^0-9]' dane.txt</code> — wiersze zawierające znak inny niż cyfra
- <code>grep -E 'ERROR|WARN|FATAL' app.log</code> — pasuje którekolwiek z trzech słów
- <code>egrep 'ERROR|WARN|FATAL' app.log</code> — to samo co grep -E (historyczny alias)
- <code>grep -E 'colou?r' slowa.txt</code> — "color" albo "colour" (? dotyczy "u")
- <code>grep -E 'error+' app.log</code> — "error", "errorr", "errorrr"...
- <code>grep -E '(GET|POST) /api/' access.log</code> — grupuje metody GET/POST przed " `/api/`"
- <code>grep -E '[0-9]{4}-[0-9]{2}-[0-9]{2}' daty.txt</code> — data w formacie RRRR-MM-DD

# 5. Zarządanie użytkownikami i grupami

## 5.1 UID i GID

Są to numeryczne identyfikatory dla użytkownikówi grup w linuksie

UID w linuksie:

- 0: root
- 1-99: system
- 100-499: konta systemowe
- ">= 1000: konta normalne"

GID w linuksie:

- 0: root
- 1-99: system
- 100-499: konta systemowe
- ">= 1000: konta normalne"

## 5.2 Wyświetlanie informacji o użytkowniku

Polecenia:

- whoami - wyświetla jak nazywa się twój użytkownik
- id nazwa_uzytkownika - podaje UID użytkownika, GID grupy w której jest oraz do jakich grup należy i ich GID
- groups nazwa_uzytkownika - wyświetla do jakich grup należy użytkownik
- finger nazwa_uzytkownika - wyświetla informacje o użytkowniku takie jak nazwa loginu, katalog domowy, powłoka, czas logowania, email

## 5.3 Pliki bas danych użytkowników  i grup

Użytkownicy i hasła

- `/etc/passwd`
- `/etc/shadow` Grupy
- `/etc/group`

### 5.3.1 /etc/passwd

geeko:x:1000:100:Geeko Chameleon:`/home/geeko`:`/bin/bash`

- login: geeko
- password: x
- UID: 1000
- GID głównej grupy: 100
- komentarz: Geeko Chameleon
- katalog domowy: `/home/geeko`
- powłoka: `/bin/bash`

### 5.3.2 /etc/shadow

geeko:$2$05$QJMXzcv0m.`.Bsg21RLtPGpU1Ba`:13181:0:99999:7:-1::

- login: geeko
- zahaszowane hasło: $2$05$QJMXzcv0m.`.Bsg21RLtPGpU1Ba`
- Ostatnia zmiana: 13181
- Następnamożliwa zmiana: 0
- Trzeba zmienić: 99999
- Ostrzeżenie: 7
- Grace limit: -1
- Czas wygaśniecia, blokada:

### 5.3.3 /etc/group

video:x;33:geeko,tux

- nazwa grupy: video
- hasło grupy: x
- id grupy: 33
- lista użytkowników: geeko, tux

5.
