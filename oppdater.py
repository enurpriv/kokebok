"""Henter oppskriftene ut av Kokeboken (HTML-fila fra Claude) og lagrer dem i oppskrifter.js.

Bruk:  python3 oppdater.py <kokebok.html>

Appen (index.html) har sitt eget utseende, men alt innholdet (kategorier, oppskrifter,
bilder, tips og ønskeliste) hentes fra oppskrifter.js. Når kokeboken endres, kjøres dette
skriptet på nytt, og appen får med seg alt nytt.
"""
import re
import subprocess
import sys
from pathlib import Path

MAPPE = Path(__file__).resolve().parent
UT = MAPPE / "oppskrifter.js"


def hent_data(html: str) -> str:
    start = html.find("const P=")
    slutt = html.find("const e=s=>")
    if start < 0 or slutt < 0 or slutt < start:
        sys.exit("Fant ikke oppskriftsdelen i kokeboken. Har oppsettet endret seg?")
    blokk = html[start:slutt].rstrip()
    m = re.search(r'id="upd">([^<]*)<', html)
    dato = m.group(1).strip() if m else ""
    return (
        "// Laget automatisk fra Kokeboken av oppdater.py. Ikke rediger for hånd.\n"
        "window.KOKEBOK=(()=>{\n"
        + blokk
        + "\nreturn {C,CM,IL,R,TI,T,F,HOME,dato:" + repr(dato).replace("'", '"') + "};\n})();\n"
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
    if gammel == ny:
        tmp.unlink()
        print(f"Ingen endringer ({antall} oppskrifter).")
        return
    tmp.replace(UT)
    print(f"Oppdatert: {antall} oppskrifter.")


if __name__ == "__main__":
    main()
