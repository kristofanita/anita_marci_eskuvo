# anita_marci_eskuvo

Esküvői meghívó weboldal jelszóvédelemmel és többnyelvű felülettel
(magyar, angol, bolgár, holland, olasz, német, svéd, francia, román).

## Fájlok

- `index.html` – a publikált oldal: jelszavas belépőoldal, amely titkosítva tartalmazza az esküvői oldalt.
- `eskuvoi_oldal.html` – a belső (esküvői) oldal titkosítatlan forrása. **Ebből készül az index.html titkosított tartalma.**
- `titkosit.py` – az `eskuvoi_oldal.html`-t titkosítja és beágyazza az `index.html`-be.
- `Code.gs` – a Google Apps Script backend az RSVP űrlaphoz.
- `pics/flags/` – a nyelvválasztó zászlóikonjai (forrás: flagcdn.com, 32×24 px).

## Szerkesztés menete

1. Szerkeszd az `eskuvoi_oldal.html` fájlt.
2. Futtasd: `python3 titkosit.py` (bekéri a belépési jelszót; szükséges a `cryptography` Python-csomag).
3. Töltsd fel a frissült `index.html`-t.

A fordítások az `eskuvoi_oldal.html` scriptjében lévő `I18N` objektumban,
a belépőoldal fordításai az `index.html` scriptjében lévő `LOGIN_I18N` objektumban vannak.
A választott nyelvet a böngésző megjegyzi (localStorage, `wedding_lang` kulcs).

**Figyelem:** az `eskuvoi_oldal.html` jelszó nélkül olvashatóan tartalmazza az oldal tartalmát,
ezért a `.gitignore` kizárja a repóból – **csak helyben létezik, készíts róla biztonsági másolatot!**
(Ha elveszne, a `titkosit.py`-hoz hasonló módon, a jelszóval visszafejthető az `index.html`-ből.)