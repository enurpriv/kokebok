"""Henter oppskriftene ut av Kokeboken (HTML-fila fra Claude) og lagrer dem i oppskrifter.js.

Bruk:  python3 oppdater.py <kokebok.html>

Hver gang skriptet kjøres, lagres også tidspunktet (norsk tid), og appen viser det
ved versjonsnummeret: «Versjon 1.0 · Oppskrifter hentet 25. des. 2026 kl. 18:40».

Appen (index.html) har sitt eget utseende, men alt innholdet (kategorier, oppskrifter,
bilder, tips og ønskeliste) hentes fra oppskrifter.js. Når kokeboken endres, kjøres dette
skriptet på nytt, og appen får med seg alt nytt.
"""
import re
import subprocess
import sys
from datetime import datetime
from zoneinfo import ZoneInfo
from pathlib import Path

MAPPE = Path(__file__).resolve().parent
UT = MAPPE / "oppskrifter.js"


MND = ["jan.", "feb.", "mars", "april", "mai", "juni", "juli", "aug.", "sep.", "okt.", "nov.", "des."]


def naa() -> str:
    """Tidspunktet nå i norsk tid, f.eks. «25. des. 2026 kl. 18:40»."""
    t = datetime.now(ZoneInfo("Europe/Oslo"))
    return f"{t.day}. {MND[t.month - 1]} {t.year} kl. {t:%H:%M}"


def uten_tid(js: str) -> str:
    """Fjerner hentetidspunktet, så vi kan se om selve oppskriftene er endret."""
    return re.sub(r',hentet:"[^"]*"', "", js)


def med_tid(js: str, tid: str) -> str:
    return js.replace("};\n})();\n", ',hentet:"' + tid + '"};\n})();\n')


def hent_data(html: str) -> str:
    start = html.find("const P=")
    slutt = html.find("const e=s=>")
    if start < 0 or slutt < 0 or slutt < start:
        sys.exit("Fant ikke oppskriftsdelen i kokeboken. Har oppsettet endret seg?")
    blokk = html[start:slutt].rstrip()
    # Lenker og tråd-id-er hos Claude brukes ikke i appen, og skal ikke ligge åpent i fila.
    blokk = re.sub(r"https://claude\.ai/[^'\"`\s]*|cmsg_\w+", "", blokk)
    m = re.search(r'id="upd">([^<]*)<', html)
    dato = m.group(1).strip() if m else ""
    return (
        "// Laget automatisk fra Kokeboken av oppdater.py. Ikke rediger for hånd.\n"
        "window.KOKEBOK=(()=>{\n"
        + blokk
        + "\nconst _v=n=>{try{return eval(n)}catch(_){return {}}};"
        + "\nreturn {C,CM,IL,R,TI,T,F,HOME,OP:_v('OP'),ST:_v('ST'),BR:_v('BR'),dato:" + repr(dato).replace("'", '"') + "};\n})();\n"
    )


def sjekk(fil: Path) -> int:
    """Kjører fila i Node for å se at den virker, og teller oppskriftene."""
    js = (
        "global.window={};require(" + repr(str(fil)) + ");const k=window.KOKEBOK;"
        "if(!k.R.length)throw new Error('ingen oppskrifter');"
        "for(const r of k.R){for(const c of r.c)if(!k.CM[c])throw new Error('ukjent kategori '+c+' i '+r.id);"
        "if(!k.IL[r.il])throw new Error('ukjent bilde '+r.il+' i '+r.id)}"
        "console.log(k.R.length)"
    )
    svar = subprocess.run(["node", "-e", js], capture_output=True, text=True)
    if svar.returncode:
        sys.exit("Oppskriftene virker ikke: " + svar.stderr.strip()[-400:])
    return int(svar.stdout.strip())


def main():
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    html = Path(sys.argv[1]).read_text(encoding="utf-8")
    ny = hent_data(html)
    tmp = UT.with_suffix(".tmp.js")
    tmp.write_text(ny, encoding="utf-8")
    antall = sjekk(tmp)
    gammel = UT.read_text(encoding="utf-8") if UT.exists() else ""
    mangler = [b for b in sorted(set(re.findall(r"img:'([^']+)'", ny))) if not (MAPPE / b).exists()]
    if mangler:
        print("Mangler bilder (hent dem fra kokeboka og legg dem i samme mappe i repoet): " + " ".join(mangler))
    tmp.unlink()
    # Hentetiden skrives hver gang, så appen viser når kokeboka sist ble sjekket.
    UT.write_text(med_tid(ny, naa()), encoding="utf-8")
    if uten_tid(gammel) == ny:
        print(f"Ingen endringer i oppskriftene ({antall} oppskrifter). Hentetiden er oppdatert.")
    else:
        print(f"Oppdatert: {antall} oppskrifter.")


if __name__ == "__main__":
    main()
