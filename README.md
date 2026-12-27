# Zajcobraní 1.2.1

Karetní hra o tom, kdo se schová, uskočí a zasadí tvrdé pohledy. Autor: Tygr Liška. Pro 2 a více hráčů, sada 32 karet.
Repo obsahuje webovou hru, pravidla, karty k tisku a simulátor.

## Co je ve verzi 1.2.1
| Část | Kde |
|---|---|
| Hra (3D, 2–5 hráčů, hotseat, režim Jedna noc) | `public/index.html` |
| Laboratoř (2D, úpravy balíčku, simulace) | `public/lab.html` |
| Hra v jednom souboru pro vlastní web | `release/zajcobrani-hra.html` |
| Pravidla CZ a EN: A5, A6, 2× A5 na A4 | `release/Zajcobrani_*.pdf` |
| Karty k tisku, 2 oboustranné listy A4 | `release/Zajcobrani_karty_tisk.pdf` |
| Text stránky pro tygrliska.com | `release/zajcobrani-web.txt` |

## Sada
4 PRAVÁ, 4 LEVÁ, 4 DOMŮ, 8 STROM, 8 ČUMÍ, 3 ŤAPŤAP, 1 ZÁDA. Simulovaná hra trvá kolem 15 kol.
Úplná pravidla: [docs/PRAVIDLA.md](docs/PRAVIDLA.md).

## Rozhodnutí
- PLNÁ TLAPKA: všichni mají 5 karet. První hráč má výhodu (v simulaci vyhrává 56 / 43 / 28 / 23 % při 2–5 hráčích).
- Variace PLNÉ BĚHY (3+ hráči): začínající má 4 karty a zvolí směr.
- Variace KLIDNÉ PRVNÍ KOLO: dokud každý nebyl na tahu, ČUMÍ a ZÁDA nic neudělají. V simulaci 4 hráčů klesne podíl her, kde má někdo po prvním kole MAX 2 a méně, z 52 % na 0,1 %. V aplikaci je vypnutá, dá se zapnout v „Nová hra“.
- Variace OTEVŘENÉ KARTY (nejlépe od 3 hráčů, vypnutá): co ČUMÍ pošle do odhozu, se otočí a zůstane lícem nahoru. V simulaci 3000 her (bez využití informace hráči) je na konci otevřených 34–52 % karet v rukách u 3–5 hráčů, ve dvou 17 %. Zatím jen ve hře, ne v tištěných pravidlech.
- Víc ČUMÍ za tah je povoleno, všechny na téhož hráče. ZÁDA je jen jedna.
- Kdo přijde o poslední kartu kvůli ČUMÍ nebo ZÁDA, je vyřazen.
- Směr se určuje pravou a levou rukou hráče čelem do kruhu, ne hodinovými ručičkami.
- Odloženo: dungeon crawler, ČUMÍ jen po směru hry, druhé ZÁDA.

## Sestavení
```
python3 src/build.py          # src/src.html -> public/
python3 src/web.py            # release/zajcobrani-hra.html
python3 pravidla/a5.py cs     # také en; a6.py stejně (reportlab, písmo Liberation Mono)
python3 pravidla/duplex.py    # 2x A5 na A4 (pypdf)
cd tisk && python3 karty.py   # karty k tisku (Pillow, reportlab)
```
Nasazení: push do `main`, Cloudflare Worker `zajcobrani` servíruje složku `public/`.

## Jak je hra postavená (`src/src.html`)
- Pravidla počítají s druhem karty (`STROM`), vzhled konkrétní karty drží `ids()` (`STROM3`).
- `S3` = 3D scéna v nízkém rozlišení s rastrem (three.js r150). Bez WebGL běží 2D verze.
- Pohyb karty: `hold` (zahraná: ukáže se a pleskne, `MVD.c`), `release` (odhoz, `MVD.q`), `pull` (lízání). Účinek nastane po dopadu.
- Postavy: kresbu volí smyčka `rb.forEach` v `loop` podle `G.att`, `P.domu`, `P.tree`, `G.dir` a krátkých akcí `anim` (`hop`, `throw`, `look`).
- Šipky: `arrow()` v `S3`; další na řadě z `nxt()`, útok z `G.att` (nastavuje `beam`).
- Moje karty: neviditelná tlačítka v `#hand`, kreslí je `handMv`.
- Režim noc: `NC`, `GEAR`, `night()`, `fight()`. Test síly v konzoli: `__zajc.sim(3000)`.

## Neověřeno
Plynulost a zvuk na skutečných telefonech, zkušební tisk karet a pravidel.

Změny: [CHANGELOG.md](CHANGELOG.md). Starší poznámky: [docs/VYVOJ.md](docs/VYVOJ.md), [docs/ANALYZA.md](docs/ANALYZA.md).
