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

## Limits

This encrypts the current page; it is not server-side authentication.
Previously published content may remain in Git history, caches and existing copies.
A public repository also exposes previous unencrypted revisions.
Git ignore does not protect files uploaded manually or deployed with a custom workflow:
publish tracked files only and exclude .private from all deployment artifacts.
Visitors with the shared password can save and share the decrypted content.


## RSVP save verification

Deploy the updated Code.gs as a new version of the existing Apps Script web app,
keeping its current /exec URL. The web app must run as the owner and allow
anonymous visitors. Publish the regenerated index.html at the same time.

The RSVP sheet keeps its first 14 columns. Column O (15) stores the submission
ID and column P (16) stores the final saved marker. Reserve these two columns.
The marker is written only after summary and participant writes are flushed.
The read-only doGet status endpoint verifies that marker and the expected number
of participant rows. It returns only status and a random submission ID.

The browser polls this status endpoint every four seconds for up to one minute.
It uses the documented Apps Script ContentService JSONP mechanism so verification
does not depend on iframe messaging or cross-origin fetch access.
A timeout means the result is unknown; check the spreadsheet before resubmitting.

Local mock tests covered successful saves, declined invitations, participant write
failure, receipt write failure, missing participant rows, invalid IDs, and unsafe
callback names. A live browser / Google deployment test is still required.
