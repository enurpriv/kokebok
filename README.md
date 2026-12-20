# Runes Kokebok

**Adresse:** https://enurpriv.github.io/kokebok/

## Hva programmet gjør
Runes Kokebok som app på telefonen. Alle oppskriftene fra kokeboka, med:

- **Kategorier og søk:** velg én eller flere kategorier (for eksempel «Kylling» + «Kalorifattig»), eller søk etter rett eller ingrediens.
- **Oppskrift i fullskjerm:** ingredienser og fremgangsmåte i hver sin fane på mobilen. Trykk på en ingrediens eller et steg for å krysse det av mens du lager mat.
- **Hold skjermen på:** skjermen slukker ikke mens du lager mat.
- **Favoritter:** trykk på stjernen for å samle favorittene dine.
- **Last ned PDF:** lager en ren side med bare den oppskriften, som du lagrer som PDF eller skriver ut.
- **Kopier oppskrift** og **Del:** sender hele oppskriften som tekst (SMS, e-post, Messenger), med lenke til appen.
- **Ukemeny:** planlegg middag for i dag og de neste 11 dagene (med ukenummer). Velg oppskrift eller skriv fritt, bytt dager, merk som spist eller hoppet over, og lagre uker som maler.
- **Handleliste:** skriv inn varer eller hent ingredienser fra en oppskrift eller hele ukemenyen, kryss av i butikken og del lista.
- Under **Mer**: hverdagsmat-tips og ønskeliste med retter som står for tur.
- Kan legges på Hjem-skjermen som en app, og virker uten nett.

Favoritter, avkrysninger, ukemeny og handleliste lagres bare på din egen telefon.

## Slik holdes den oppdatert
Innholdet kommer fra Runes Kokebok-dokumentet hos Claude. En gang i uka henter Claude den nyeste versjonen
og kjører `oppdater.py`, som lager `oppskrifter.js` på nytt. Er noe nytt eller endret, legges det ut her,
og alle som har appen får det neste gang de åpner den.

## Filer
| Fil | Hva den er |
| --- | --- |
| `index.html` | Selve appen: utseende, søk, filtre, favoritter og oppskriftsvisning |
| `oppskrifter.js` | Alle oppskriftene, kategoriene, bildene, tipsene og ønskelista (lages automatisk) |
| `img/` | Matbildene fra kokeboka (vises i stedet for tegningen når en oppskrift har bilde) |
| `oppdater.py` | Henter innholdet ut av kokebok-dokumentet og lager `oppskrifter.js` |
| `manifest.json` | Navn, farge og ikon når kokeboka installeres som app |
| `sw.js` | Gjør at appen kan installeres og brukes uten internett |
| `icon-192.png`, `icon-512.png` | App-ikonet |

## Status
Første versjon, desember 2026.

Del av Runes programsamling – se startsiden https://enurpriv.github.io
