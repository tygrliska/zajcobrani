# Vývoj (historie V1–V12, starší části už neplatí)

Karetní hra o tom, kdo se schová, uskočí a zasadí tvrdé pohledy. Deck-building pro 2–5 hráčů, hratelná v prohlížeči proti počítačovým zajícům.

- **Hra:** otevři `public/index.html` (samostatný soubor, žádný server ani build není potřeba).
- **Simulátor:** `sim/` – Python (bez závislostí), slouží k ladění složení balíčku.

## Doporučený balíček (32 karet)

4 PRAVÁ, 4 LEVÁ, 4 DOMŮ, 8 STROM, 8 ČUMÍ, 3 ŤAPŤAP, 1 ZÁDA. Bonus: druhé ZÁDA (33 karet).
Hra trvá kolem 15 kol při 2–5 hráčích. Základní sada (31 karet) trvá 44–48 kol.

Výhoda začínajícího hráče (výhra bez úpravy → když začínající dostane jen 4 karty; férově):

| Hráčů | bez úpravy | 4 karty | férově |
|---|---|---|---|
| 2 | 56 % | 39 % | 50 % |
| 3 | 43 % | 33 % | 33 % |
| 4 | 29 % | 22 % | 25 % |
| 5 | 23 % | 18 % | 20 % |

## Výklad pravidel, podle kterého hra i simulátor běží

- **PRAVÁ / LEVÁ:** dál hraje hráč po pravé / levé ruce toho, kdo kartu zahrál.
- **DOMŮ:** vyloží se před hráče (chrání před ČUMÍ, ZÁDA, STROM). Na začátku jeho dalšího tahu ji odhodí a dobere.
- **STROM:** další hráč vynechá tah, ledaže zahraje další STROM.
- **ČUMÍ:** soused (další nebo předchozí) přijde o 1 MAX a odhodí zvolenou kartu, nedobírá. Lze zahrát víc najednou, ale vždy na téhož hráče. ŤAPŤAP zablokuje jedno ČUMÍ.
- **ZÁDA:** karta naslepo od libovolného hráče, jemu MAX −1, tobě +1. ŤAPŤAP nepomůže. Druhý hráč si nic nedobírá. V balíčku jen jednou (s bonusem dvakrát).
- Hráč s MAX 0 vypadává, vyhrává poslední ve hře.

## Nasazení na Cloudflare (Workers statické soubory)

```
npx wrangler login
npx wrangler deploy
```

Výsledek: `https://zajcobrani.<tvůj-subdomén>.workers.dev`. Konfigurace je ve `wrangler.jsonc`, nasazuje se jen složka `public/`.

## Úpravy

Zdroj hry je `src/src.html` + kresby `src/img/`. Po úpravě:

```
python3 src/build.py
```

Simulace: `python3 sim/analyze.py` (základní sada), `sim/sweep2.py` (hledání složení), `sim/firstp.py` (výhoda začínajícího).
Simulátor používá pro hráče jednoduchou strategii (`SmartAI` v `sim/zajco.py`), takže čísla jsou orientační.

## 3D scéna
Hra používá [three.js](https://threejs.org/) r150 (MIT), uloženo lokálně v `public/vendor/three.min.js`. Bez WebGL se automaticky použije 2D varianta.

## Dvě verze
- `index.html` – hra (3D, bez nápověd na kartách, ruční lízání, hotseat 1–5 lidí).
- `lab.html` – laboratoř (2D): pravidla, úpravy balíčku, nastavení a „Simulovat“ (počítač proti počítači, medián kol, výhoda začínajícího).

## PLNÁ TLAPKA (standard od 23. 12. 2026) a variace PLNÉ BĚHY
MAX KARET 5 = PLNÁ TLAPKA. Všichni včetně začínajícího mají 5 karet, začíná se doprava. Variace PLNÉ BĚHY (3+ hráči): začínající má 4 karty a zvolí směr. Začínající s 5 kartami vyhrává v simulaci 56 / 43 / 28 / 23 % (2–5 hráčů); složením 32 karet to srovnat nejde (193 sestav), nejblíž je víc ŤAPŤAP za cenu delší hry. Kdo si po tahu nedobral, smí dobrat, dokud si další hráč nedobere za svůj tah (v aplikaci se dobírá ručně).

## V7 – Noc u ohně
Hra se kreslí v nízkém rozlišení (cca 230 řádků) s posterizací a rastrem, jediným zdrojem světla je oheň. MAX KARET ukazuje tlapka (prst = 1). Vyřazenému zajíci zůstanou ve tmě jen oči. Zvuky se generují v prohlížeči. Bez WebGL nebo bez three.js běží plochá 2D verze.

## V8 – Jedna noc
Sólo režim: tři ohně (Čumil: ČUMÍ bere 2, Lišák: krade kartu při DOMŮ, Král: 8 prstů a otáčí směr), prsty se přenášejí, po každé výhře +1 prst (nejvýš na 5) a výběr 1 ze 3 odměn. Oheň vyhraješ, když padne hlavní soupeř. Karty CIVÍ (−2) a MRKEV (+1) existují jen v noci. Nastavení síly: `NC` a `GEAR` v `src/src.html`, test síly `__zajc.sim(3000)` v konzoli.
Povahy zajíců (`PERS`) platí jen ve hře, ne v laboratoři. Klepnutí na scénu přeskočí jednu pauzu, tlačítko Přeskočit všechno do dalšího rozhodnutí hráče.

Vyřazení: MAX 0, nebo když ČUMÍ/ZÁDA vezme poslední kartu z ruky (funkce `lastCard`).

## V9 – Vnitroblok
Scéna je dvůr mezi paneláky s pár jehličnany, ohněm a popelnicí. Každá z 32 karet má vlastní otisk líce i rubu z tiskové verze (`src/img/lice.webp`, `ruby.webp`, atlasy 8×4, skript `sim/atlas_otisku.py`). Pravidla počítají jen s druhem karty, vzhled drží `ids()`.
Ovládání: vybrat kartu a ukázat na zajíce (klepnutím nebo tažením), ostatní karty klepnutím na odhoz nebo znovu na kartu. MAX KARET soupeřů ukazují karty před nimi, čárkované místo = karta, která chybí do MAX.

## V10 – Pohyb karet
Bez pařezu a ohně, dvůr svítí jedna lampa. Karta se vysune z ruky (`hold`) a obloukem se položí na odhoz (`release`), líznutá se posune z balíčku před hráče (`pull`). Tlapky se nekreslí.
Klidné první kolo (výchozí zapnuto, `pc`): dokud každý nebyl jednou na tahu, nehraje se ČUMÍ ani ZÁDA. Simulace 4 hráčů: bez pravidla má po prvním kole někdo MAX 2 a méně v 52 % her, s pravidlem v 0,1 %. Volitelně nejvýš 2 ČUMÍ za tah (`c2`).

## V11 – Pohyb karet ve scéně
Karty létají přímo ve 3D (`S3.move`, `S3.pose`): otočení z rubu na líc, stín na zemi, dopad přesně tam, kde karta zůstane. Tři styly (`MV`: a položit, b ukázat a položit, c plesknout), volba v menu „Vybrat pohyb karet“, ukládá se do `zajc-mv`. Účinek karty nastane až po dopadu.

## V12 – Moje karty ve scéně
Scéna sahá až dolů. Moje karty kreslí 3D scéna (`handMv`) podle neviditelných tlačítek v `#hand`, takže výběr, tažení i klávesnice fungují dál. Pod nimi je jméno „Ty (Tvůj tah)“ a jediný řádek textu (`stat`, `#prompt`). Popisky nahoře zmizely, deník se otevírá tlačítkem.
