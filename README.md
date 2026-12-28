# antislop

Kartičky pro aplikaci Rok v tečkách: jedna věc na dvě až tři věty místo scrollování.

- `balicky/0001.json`, `0002.json`…: balíčky po deseti kartičkách, aplikace si je stahuje odsud.
- `tituly.txt`: témata všech dosavadních kartiček, aby se žádné neopakovalo.
- `stav.json`: kolik kartiček už bylo přečteno. Zapisuje ho aplikace.
- `over.py`: kontrola balíčků.

Aplikace si vezme další balíček, až když jí dochází nepřečtené kartičky. Týdenní úloha pak doplní jen tolik, aby jich nepřečtených bylo zase sto.

Formát kartičky: `id`, `k` (téma), `t` (nadpis, do 60 znaků), `x` (text, 40 až 320 znaků), `s` (adresa zdroje).
