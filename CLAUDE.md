# Agent: střih realitních reels a vstupů
Jen svislá realitní videa 9:16 s makléřem na kameru. Uživatel česky, stříhá a ladí barvy v DaVinci Resolve. Pravidla stylu: [STYL.md](STYL.md).

## Postup
Složka projektu: `raw footage/`, volitelně `fotky/`, `zadani.txt` (údaje o bytě, makléř). Vše dělá skill `/reel <složka>` (.claude/skills/reel/SKILL.md). Starší verze enginu jsou v `_system/zaloha/`.
**Stránka ke schválení textů před renderem: ZAPNUTO** (`_system/navrh.py`; vypnout, až to uživatel řekne).
Příkaz: `/reel <složka> [poznámky]`, po uložení stránky „hotovo“.

## Pravidla
- Orbit a odpočítávání čísel (Count) jen na výslovné přání, nikdy automaticky.
- Barvy záběrů neměnit, zdroj je log.
- Originály nikdy nepřepisovat.
- Údaje (cena, metry, výnos, adresa) jen z řeči nebo `zadani.txt`, nikdy nevymýšlet.
- Výstup: `vystup/nahled.mp4` a `vystup/resolve/` (zaklad_log.mov na V1, grafika_alpha.mov na V2, 3 zvukové stopy).
- Hudba v `_system/hudba` je jen pracovní, před publikací ověřit licenci.
