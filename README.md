# Runes Kokebok

**Adresse:** https://enurpriv.github.io/kokebok/
**Delekopi (for familie og venner):** https://kokebok.enurr.workers.dev
**Versjon:** 1.9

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
- **Merker:** hver oppskrift viser hvor den kommer fra og om den er testet. Nederst står tips, varianter, erfaringer og kilder.
- **Hjelp:** den gule «?» øverst til høyre forklarer alle funksjonene, med versjonsnummer og når oppskriftene sist ble hentet. Fanen «Personvern» sier hva som samles inn.
- **💬 Gi tilbakemelding** nederst i «?»-vinduet: feil, forslag, ros eller annet, med frivillig e-post. Sendes til en egen mottaker og blir en sak i et privat repo.

Favoritter, avkrysninger, ukemeny og handleliste lagres bare på din egen telefon.

## Slik holdes den oppdatert
Innholdet kommer fra Runes Kokebok-dokumentet hos Claude. Annenhver dag kl. 21:40 henter Claude den nyeste versjonen
og kjører `oppdater.py`, som lager `oppskrifter.js` på nytt. Tidspunktet for hentingen legges ut hver gang (så appen viser når kokeboka sist ble sjekket), og er noe nytt eller endret,
kommer det med samtidig, og alle som har appen får det neste gang de åpner den.

## Delekopi på Cloudflare
`.github/workflows/del-cloudflare.yml` lager en ren kopi (bare appens filer, uten README, skript og GitHub-spor)
og laster den opp til https://kokebok.enurr.workers.dev hver gang appen eller oppskriftene endres, og én gang i døgnet.
Trenger hemmelighetene `CLOUDFLARE_API_TOKEN` og `CLOUDFLARE_ACCOUNT_ID` i repoet.

## Versjoner
- **1.8** (2.1.2027): hjelpevinduet er bredere på PC, og fanene går over flere linjer, så alle er synlige på både PC og mobil.
- **1.7** (30.12.2026): merker for opphav (privat, fra kilde, tilpasset, laget med/av AI) og testing, tips gruppert med de viktigste først, varianter, våre erfaringer, opphav og kilder med lenker, lenker mellom oppskrifter, og avsnittet «Hvordan er kokeboka laget?» under «Hvem står bak?».
- **1.3** (27.12.2026): knapp for tilbakemelding, hjelpefane «Personvern», og interne lenker til Claude er tatt ut av `oppskrifter.js`.
- **1.1** (25.12.2026): hjelpefanene og kategoriknappene går over flere linjer på PC, ×-knapp i hjelpen, hentetiden oppdateres ved hver sjekk.
- **1.0** (25.12.2026): versjonsnummer, gul «?»-hjelp med faner og signatur, tidspunkt for siste henting, automatisk delekopi på Cloudflare.

## Filer
| Fil | Hva den er |
| --- | --- |
| `index.html` | Selve appen: utseende, søk, filtre, favoritter og oppskriftsvisning |
| `oppskrifter.js` | Alle oppskriftene, kategoriene, bildene, tipsene og ønskelista (lages automatisk) |
| `img/` | Matbildene fra kokeboka (vises i stedet for tegningen når en oppskrift har bilde) |
| `oppdater.py` | Henter innholdet ut av kokebok-dokumentet og lager `oppskrifter.js` |
| `manifest.json` | Navn, farge og ikon når kokeboka installeres som app |
| `sw.js` | Gjør at appen kan installeres og brukes uten internett |
| `.github/workflows/del-cloudflare.yml` | Laster delekopien opp til Cloudflare av seg selv |
| `icon-192.png`, `icon-512.png` | App-ikonet |

## Status
Versjon 1.9 (2.1.2027): lysegrønn knapp «Flere programmer i Enurs verksted» nederst under «?», synlig på alle faner.

Versjon 1.6 (30.12.2026): ny hjelpefane «Hvem står bak?», med lenke til Enurs verksted.

Versjon 1.5 (30.12.2026): «Hvem har laget dette?» nederst i hjelpefanen «Personvern».

Versjon 1.4 (29.12.2026): 👍 tommel opp ved siden av tilbakemeldingsknappen under «?». Bare programnavnet sendes, og nettleseren husker at den er gitt.

I bruk. Versjon 1.0, desember 2026.

Del av Runes programsamling – se startsiden https://enurpriv.github.io

## Besøkstelling (fra versjon 1.2)
Bare delekopien teller besøk, med Cloudflare Web Analytics (sidevisninger, land og type enhet, ikke hvem).
Jobben `.github/workflows/del-cloudflare.yml` setter inn kodelinjen og et avsnitt under «Personvern» i hjelpen der `index.html` har merkene `telling-hjelp` og `telling-kode`.
Adressen på GitHub teller ingenting. Tom `TELLEKODE` i jobben slår tellingen av.
