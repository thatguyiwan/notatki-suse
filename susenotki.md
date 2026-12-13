----- 1. SYSTEM PLIKÓW--------

## Wprowadzenie

- Pliki w linuksie są case sensitive czyli plik a PLIK to dwa różne pliki.
- Max 255 znaków, dozwolone są Ą Ę Ó Ś etc.
- Rozszerzenia nie mają specjalnego znaczenia.
- Standard hierarchii systemu plików w linuksie i innych systemach unix to FHS.
- Jego początkiem jest katalog główny root `/`.

1.1 Ważne katalogi w Linuksie:

### `/bin/`

- Pliki niezbędne do użycia systemu, takie jak powłoka bash, ważne polecenia, wiekszość poleceń związanych z konfiguracją.
- Np. `/bin/bash`, `/bin/cat`

### `/sbin/`

- Pliki wykonywalne przeznaczone tylko dla admina (roota).

### `/lib/`

- Pliki współdzielone wymagane przez programy z `/bin/` oraz `/sbin/`, moduły jądra nie wkompilowane w niego są w `/lib/modules`.

### `/etc/`

- Pliki konfiguracyjne systemu, prawie wszytskie pliki są to zwykłe pliki ASCII, można je edytować normalnymi edytorami tekstu typu nano czy vi.
- Zwykły użytkownik może wyświetlać pliki z tego katalogu ale nie je edytować. `/etc/` nie przechowuje plików wykonywalnych.

### `/dev/`

- Definicje urządzeń, komponenty komputera reprezentowane jako pliki.
- Są dwa rodzaje takich plików.
  - Pliki znakowe czyli dla drukarek, mysz itd.
  - Pliki blokowe czyli dyski, napędy cd lub czy RAM.

### `/usr/`

- "Unix Specific Resources" zawiera szereg podkatalogów z programami aplikacji, plikami graficznych interfejsów, lokalnie instalowanymi programami oraz współdzielone katalogi z dokukmentacją.

### `/tmp/`

- Pliki tymczasowe niezbędne dla niektórych programów.

### `/var/`

- Katalog zmiennych, zawiera podkatalogi składujące dynamiczne pliki np bufory dzienniki itd

### `/home/`

- Zawiera podkatalogi będące katalogami domowymi użytkowników, posiada pliki personalne użytkownika oraz pliki konfiguracyjne do środowiska użytkownika np:
  - `.profile` prywatne skrypty logowania dla użytkownika
  - `.bashrc` pliki konfiguracyjne powłoki bash
  - `.bash_history` lista poleceń wykonywanych wcześniej w powłoce bash

### `/root/`

- Katalog domowy admina systemu, nie jest ulokowany w `/home/`
