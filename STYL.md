# Styl (podle inspirace @_k.elsie)
## Kompozice (platí vždy)
- **Postava je vodorovně ve středu obrazu a text přesně nad ní nebo na ní.** Žádné texty do strany. Kamera hlavu sleduje sama a přiblíží jen tolik, kolik je na vystředění potřeba (zdroj 4K).
- **Tracking**: každý text i orbit visí na hlavě, hýbe se s ní a roste, když jde makléř blíž. Text, který se nevejde, se zmenší, nikdy neuhne.
- **Regular text má jediné místo: na hrudi těsně pod bradou** (`Y` v plan.py). Nikdy nahoru nad hlavu, oči nesmí skákat.
- **Sestava jako v referenci** (`spolu()`): malý řádek je zastrčený vlevo nahoře do velkého slova a překrývají se. Žluté slovo leží přes něj, u skla je malý navrchu. Malý začíná uprostřed, velké ho při příletu odsune. Sestava jako celek je vždy na střed.
- **Hook stojí už na prvním snímku** (`od=-1`), na vyslovené slovo přes něj přejede lesk (`lesk`) a přijde zvuk.
- Velké slovo samotné na hrudi (`hrud()`) nebo za hlavou (`nad()`, jen žlutý hook a hlavní číslo, řeč přitom běží na hrudi). Nikdy přes obličej.
- **Karty s ikonou** (`karta()`) u lokality a dispozice: za rameny, souměrně vlevo a vpravo od hlavy.
## Text
- **Poppins**: Bold na klíčová slova, Regular na řeč a úvody (76-92 px). Skutečný kerning, vystředění podle kresby písmen.
- Dvě barvy na video: **zlatožlutá** na fakta a pointy, **tyrkysové sklo** na důležitá slova. Sklo musí být opravdu průhledné, proto patří před postavu (přes oblek a ruce), ne na holou zeď. Růžová a `sklo_teple` jen na přání.
- **Nesmí to být moc vyleštěné.** Plochá výplň, vodorovný přechod s jedním horkým místem, písmena natěsno (-7 %) a u žluté každé vrhá stín na předchozí. Po příletu přes velké slovo jednou přejede lesk. Žádné fazety ani obrysy.
- Regular text je kurzívou (`KURZIVA` v plan.py) a má za sebou lehký měkký stín.
- Běžná řeč: jedno až dvě slova na hrudi. Text začíná na vyslovené slovo.
## Pohyb
- Velká slova přiletí z boku (0,42 s, dráha 950 px, hrubé rozmazání) a odletí stejně. Strany střídat. Číslo zoomem. Titulky krátký posun. Nabíhání po písmenech (`znaky`) nepoužívat.
- **Blikání** po celých snímcích: `ven: blik` = 2× zhasne a zmizí, `blikne: čas` = 3× zhasne a zůstane. Nejvýš jednou na větu.
- **Orbit**: 6-8 fotek kolem pasu, 2,5-3,5 s. **Jen když si o něj uživatel řekne.**
- `kamera` jsou násobky základního přiblížení: hook 1,1 → 1, důležité slovo 1,1-1,45. Mezi záběry švih.
## Luxe Title Pack (VBF, koupený, převedený do enginu)
- `dovnitr/ven: tracking` = písmena se sjedou z rozestupu a zaostří, při odchodu se stáhnou (velká slova). `luxe` = vyjede 76 px zdola s rozmazáním (malé řádky, titulky). `flicker` = náhodně problikne po snímcích, zní samo.
- `follower` = písmena naskočí v náhodném pořadí (výčty jako lokalita, dispozice). `psani` = Luxe Write, text se vypíše zleva po znacích (adresa, ulice, nejlépe se serifem).
- Všechny texty mají stín z balíčku: tmavý měkký závoj kolem písma bez posunu.
- `pismo='serif'` = DM Serif Text (kurzíva pro hook). `zare=1` = jemná záře v barvě textu. Lesk je úzký šikmý pruh pod úhlem -34°.
- `pocitat=[od, do]`, `sablona='{} věci'`, `delka` = číslo doběhne. **Jen když si o to uživatel u konkrétního čísla řekne.**
- Časy jsou kratší než v Resolve (0,55 s příchod, 0,32 s odchod), krátká slova by se jinak nestihla usadit.
## Zvuk (stavba podle reference, `_system/zvuk.py`)
- Každý recept skládá víc vrstev a pokaždé zní trochu jinak: `slovo` klik titulku, `vzduch` malý řádek, `nastup` skleněné slovo, `duraz` žluté slovo (svist, sub, úder, zvonivý tón), `dopad` hlavní číslo nebo nový záběr, `svih`, `riser` (čas = konec), `zare`, `foto`. Blikání zní samo.
- Hudba hraje s obrazem (`hudba.prubeh`: čas, dB, otevření 0-1): začíná tlumeně, před pointou vypadne, s dopadem naskočí. `hudba.od` volit tak, aby nástup skladby padl na střih. Basy ladí do G, u jiné skladby změnit `G` v `zvuk.py`.
- Celek -14 LUFS, řeč musí být vždy srozumitelná.
## Prvky plánu
`od/do` s ve výsledném videu; `y` px od temene (vzadu) nebo od brady (vpředu); `vel` px na obrazovce; `vrstva` vzadu/vpredu; `barva` bila/zluta/sklo/ruzova/sklo_teple; `vaha` bold/regular; `kurziva`; `dovnitr` znaky/zleva/zprava/zdola/shora/zoom/prolnuti/strih; `ven` prolnuti/zprava/zleva/strih/blik; `blikne`; `skupina` drží texty pohromadě; `zvuk`, `zvuk_db`, `pan`; `typ: karta` s `ikona` spendlik/pudorys/graf nebo `obrazek`; `typ: orbit` s `fotky`, `vel`, `pomer`, `polomer`, `otacky`.
`svihy: [čas]` v plánu = švih uvnitř záběru, schová rozmazané nebo trhnuté místo, text přitom stojí.
Kontrola trackingu: `reel.py plan.json --kontrola`.
