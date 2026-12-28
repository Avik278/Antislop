# antislop

Kartičky pro aplikaci Rok v tečkách: jedna věc na dvě až tři věty místo scrollování.

- `balicky/0001.json`, `0002.json`…: balíčky po deseti kartičkách. Stejné soubory jsou i ve vydání (release) `karticky`, odkud je stahuje aplikace.
- `tituly.txt`: témata všech dosavadních kartiček, aby se žádné neopakovalo.
- `over.py`: kontrola balíčků.

Aplikace si vezme další balíček, až když jí dochází nepřečtené kartičky. GitHub u každého souboru ve vydání počítá stažení, takže soubor s nulou je ještě nespotřebovaný. Týdenní úloha proto doplní jen tolik balíčků, aby jich nespotřebovaných bylo zase deset.

Formát kartičky: `id`, `k` (téma), `t` (nadpis, do 60 znaků), `x` (text, 40 až 320 znaků), `s` (adresa zdroje).
