# Zajcobraní – analýza pravidel a sady (simulace, 11. 12. 2026)

> Historická analýza z 11. 12. 2026. Některá doporučení pak změnilo hraní: platí pravidla 1.0 (`docs/PRAVIDLA.md`), všichni začínají s 5 kartami a víc ČUMÍ za tah je povoleno.

Simulátor `sim/zajco.py` (chytrá AI = "smart", náhodná = "random"), skripty `sim/night1–5.py`.
Medián kol: kolo = n tahů. Výhoda začínajícího = podíl výher hráče, který začíná (férově 1/n).

## 1. Sada: 31 (dle PDF) vs 32 (doporučená 4/4/4/8/8/3/1)
| | n=2 | n=3 | n=4 | n=5 |
|---|---|---|---|---|
| 31 kol (medián) | 47 | 46 | 44 | 41 |
| 32 kol (medián) | 16 | 15 | 15 | 14 |
| 31 prázdné tahy | 25 % | 23 % | 23 % | 22 % |
| 32 prázdné tahy | 15 % | 12 % | 11 % | 10 % |

Základní sada o 31 kartách (3× ČUMÍ) trvá ~45 kol, doporučená ~15. Druhé ZÁDA hru zkracuje o ~1 kolo
a mírně zvyšuje výhodu začínajícího (+1–2 b.).

## 2. Vyrovnání začínajícího (nové, přepočítáno na 8 000–12 000 her)
| hráčů | bez | začíná se 4 kartami | začínající MAX 4 | férově |
|---|---|---|---|---|
| 2 | 55 % | 38–42 % | **49 %** | 50 % |
| 3 | 43 % | **33 %** | 15 % | 33 % |
| 4 | **28,5 %** | 22 % | 5 % | 25 % |
| 5 | **22,4 %** | 17,6 % | 3 % | 20 % |

Doporučení (zapracováno v aplikaci): 2 hráči = začínající MAX 4; 3 hráči = začínající jen 4 karty;
4–5 hráčů = bez vyrovnání. Předchozí pravidlo "4 karty pro 3–5 hráčů" přehánělo pro 4 a 5 hráčů.

## 3. Varianty pravidel (n=3, sada 32)
| varianta | kola | chytrý vs 2 náhodní |
|---|---|---|
| standard | 15 | 49 % |
| DOMU = hned dobrat | 14 | 51 % |
| **jen 1 ČUMÍ za tah** | 17 | **61 %** |
| MAX 6 | 17 | 50 % |
| MAX 4 | 13 | – |

Řetězení více ČUMÍ v jednom tahu je z velké části kostka: chytrý hráč má proti náhodným jen 49 % (férově 33 %).
Omezení na 1 ČUMÍ za tah zvedne dovednostní výhodu o ~12 b. a hra je o ~2 kola delší. V laboratoři je přepínač
"Zkouška pravidla: jen 1 ČUMÍ za tah". Rozhodnutí o změně pravidla je na autorovi.

## 4. Hledání jiné sady (160 náhodných sad, 28–34 karet, n=3)
Žádná sada nebyla robustně lepší než 32karetní doporučená. Nejlepší (54 %) využívaly asymetrii PRAVÁ/LEVÁ, které
umí jen heuristika AI, a při výběru maxima z 160 sad je to i statistický šum. Doporučená sada je blízko optima.

## 5. Neověřeno
- Jak se hra cítí u lidí (zábava, tempo). Simulace jsou jen počítač proti počítači.
- ZÁDA: simulace i aplikace berou kartu naslepo. Pravidlo v PDF to explicitně neříká.
- MKARTY z bonusových balíčků nejsou modelované.
