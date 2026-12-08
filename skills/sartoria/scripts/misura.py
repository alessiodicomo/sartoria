#!/usr/bin/env python3
"""Sartoria · misura: prende le misure di un'interfaccia leggendo il codice (CSS, HTML, JSX/TSX, Vue, Svelte).

Non giudica il gusto: conta. Quante dimensioni di testo, quanti colori, quante spaziature fuori griglia,
quanti focus tolti, quanti !important. I numeri servono alla critica per non andare a sensazione.

Uso:
    python3 misura.py src/                  # scheda in Markdown
    python3 misura.py src/ --json           # dati grezzi
    python3 misura.py src/ --cartamodello   # bozza di DESIGN.md con i valori più usati

Solo libreria standard.
"""
from __future__ import annotations

import argparse
import json
import re
import sys
from collections import Counter
from pathlib import Path

ESTENSIONI = {".css", ".scss", ".html", ".htm", ".jsx", ".tsx", ".vue", ".svelte", ".astro"}
SALTA = {"node_modules", ".next", "dist", "build", ".git", "out", ".svelte-kit", "coverage"}

R_COLORE = re.compile(r"#(?:[0-9a-fA-F]{3,4}){1,2}\b|rgba?\([^)]*\)|hsla?\([^)]*\)|oklch\([^)]*\)")
R_FONT_SIZE = re.compile(r"font-size\s*:\s*([^;}\"']+)")
R_TW_SIZE = re.compile(r"\btext-\[(\d+(?:\.\d+)?(?:px|rem))\]")
R_TW_SCALA = re.compile(r"\btext-(xs|sm|base|lg|xl|[2-9]xl)\b")
R_WEIGHT = re.compile(r"font-weight\s*:\s*(\d{3}|bold|normal)")
R_TW_WEIGHT = re.compile(r"\bfont-(thin|extralight|light|normal|medium|semibold|bold|extrabold|black)\b")
R_FAMIGLIA = re.compile(r"font-family\s*:\s*([^;}]+)")
R_SPAZIO = re.compile(r"(?:margin|padding|gap|row-gap|column-gap)(?:-(?:top|right|bottom|left|inline|block))?\s*:\s*([^;}]+)")
R_TW_ARBITRARIO = re.compile(r"\b(?:m|p|mx|my|mt|mb|ml|mr|px|py|pt|pb|pl|pr|gap|space-[xy]|w|h|top|left|right|bottom)-\[(-?\d+(?:\.\d+)?)px\]")
R_PX = re.compile(r"(-?\d+(?:\.\d+)?)px")
R_RADIUS = re.compile(r"border-radius\s*:\s*([^;}]+)")
R_SHADOW = re.compile(r"box-shadow\s*:\s*([^;}]+)")
R_ZINDEX = re.compile(r"z-index\s*:\s*(-?\d+)")
R_OUTLINE_NONE = re.compile(r"outline\s*:\s*(?:none|0)\b|\boutline-none\b")
R_FOCUS = re.compile(r":focus-visible|focus-visible:|:focus\b|focus:")
R_IMPORTANT = re.compile(r"!important")
R_TRANSITION_ALL = re.compile(r"transition\s*:\s*all\b|\btransition-all\b")
R_REDUCED = re.compile(r"prefers-reduced-motion|motion-safe:|motion-reduce:")
R_GRADIENT_TESTO = re.compile(r"background-clip\s*:\s*text|bg-clip-text")
R_IMG = re.compile(r"<img\b[^>]*>", re.I)
R_EMOJI = re.compile("[\U0001F300-\U0001FAFF☀-➿]")


def file_interfaccia(radice: Path) -> list[Path]:
    if radice.is_file():
        return [radice]
    return [f for f in radice.rglob("*") if f.suffix in ESTENSIONI and not SALTA.intersection(f.parts) and f.is_file()]


def normalizza_colore(c: str) -> str:
    c = re.sub(r"\s+", " ", c.lower()).replace("( ", "(").replace(" )", ")")
    if re.fullmatch(r"#[0-9a-f]{3}", c):
        c = "#" + "".join(x * 2 for x in c[1:])
    return c


def fuori(n: float) -> bool:
    """Fuori griglia: dispari, oppure sopra i 12px e non multiplo di 4 (sotto i 12 i mezzi passi da 2px sono ammessi)."""
    n = abs(n)
    return n > 2 and (n % 2 != 0 or (n > 12 and n % 4 != 0))


def in_px(valore: str) -> float | None:
    v = valore.strip()
    m = re.fullmatch(r"(-?\d+(?:\.\d+)?)(px|rem|em)?", v)
    if not m:
        return None
    n = float(m.group(1))
    return n * 16 if m.group(2) in ("rem", "em") else n


def misura(radice: Path) -> dict:
    colori, dimensioni, pesi, famiglie = Counter(), Counter(), Counter(), Counter()
    spazi, fuori_griglia, raggi, ombre, zindex = Counter(), Counter(), Counter(), Counter(), Counter()
    conta = Counter()
    bassi: list = []
    file = file_interfaccia(radice)
    for f in file:
        testo = f.read_text(encoding="utf-8", errors="replace")
        for c in R_COLORE.findall(testo):
            colori[normalizza_colore(c)] += 1
        for v in R_FONT_SIZE.findall(testo):
            dimensioni[v.strip()] += 1
        for v in R_TW_SIZE.findall(testo):
            dimensioni[v] += 1
        for v in R_TW_SCALA.findall(testo):
            dimensioni[f"text-{v}"] += 1
        for v in R_WEIGHT.findall(testo) + R_TW_WEIGHT.findall(testo):
            pesi[v] += 1
        for v in R_FAMIGLIA.findall(testo):
            prima = v.split(",")[0].strip().strip("'\"")
            if not prima.startswith("var("):
                famiglie[prima] += 1
        for v in R_SPAZIO.findall(testo):
            for n in R_PX.findall(v):
                spazi[float(n)] += 1
                if fuori(float(n)):
                    fuori_griglia[f"{n}px"] += 1
        for n in R_TW_ARBITRARIO.findall(testo):
            spazi[float(n)] += 1
            if fuori(float(n)):
                fuori_griglia[f"[{n}px]"] += 1
        for v in R_RADIUS.findall(testo):
            raggi[v.strip()] += 1
        for v in R_SHADOW.findall(testo):
            ombre[v.strip()] += 1
        for v in R_ZINDEX.findall(testo):
            zindex[int(v)] += 1
        if f.suffix in (".css", ".scss", ".html", ".htm", ".vue", ".svelte", ".astro"):
            bassi += contrasti_bassi(testo)
        conta["outline_tolto"] += len(R_OUTLINE_NONE.findall(testo))
        conta["focus_definiti"] += len(R_FOCUS.findall(testo))
        conta["important"] += len(R_IMPORTANT.findall(testo))
        conta["transition_all"] += len(R_TRANSITION_ALL.findall(testo))
        conta["reduced_motion"] += len(R_REDUCED.findall(testo))
        conta["testo_a_gradiente"] += len(R_GRADIENT_TESTO.findall(testo))
        conta["emoji"] += len(R_EMOJI.findall(testo))
        imgs = R_IMG.findall(testo)
        conta["img"] += len(imgs)
        conta["img_senza_alt"] += sum(1 for i in imgs if not re.search(r"\balt\s*=", i))
        conta["img_senza_misure"] += sum(1 for i in imgs if not re.search(r"\bwidth\s*=", i))
    return {
        "file": len(file),
        "colori": colori.most_common(),
        "dimensioni_testo": dimensioni.most_common(),
        "pesi": pesi.most_common(),
        "famiglie": famiglie.most_common(),
        "spazi": sorted(spazi.items()),
        "fuori_griglia": fuori_griglia.most_common(),
        "raggi": raggi.most_common(),
        "ombre": ombre.most_common(),
        "zindex": sorted(zindex),
        "contrasti_bassi": bassi,
        **conta,
    }


def volte(n: int) -> str:
    return "1 volta" if n == 1 else f"{n} volte"


def luminanza(hex_: str) -> float:
    h = hex_.lstrip("#")
    def lin(c: float) -> float:
        return c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4
    r, g, b = (lin(int(h[i:i + 2], 16) / 255) for i in (0, 2, 4))
    return 0.2126 * r + 0.7152 * g + 0.0722 * b


def contrasto(a: str, b: str) -> float:
    la, lb = sorted((luminanza(a), luminanza(b)), reverse=True)
    return (la + 0.05) / (lb + 0.05)


R_REGOLA = re.compile(r"([^{}]+)\{([^{}]*)\}")
R_TESTO_COL = re.compile(r"(?<![-\w])color\s*:\s*(#[0-9a-fA-F]{3,6})\b")
R_FONDO_COL = re.compile(r"background(?:-color)?\s*:\s*(#[0-9a-fA-F]{3,6})\b")


def contrasti_bassi(testo: str) -> list[tuple[str, str, str, float]]:
    """Regole CSS che dichiarano insieme colore del testo e fondo pieno: controlla il contrasto WCAG."""
    bassi = []
    for selettore, corpo in R_REGOLA.findall(testo):
        t, f = R_TESTO_COL.search(corpo), R_FONDO_COL.search(corpo)
        if t and f:
            a, b = normalizza_colore(t.group(1)), normalizza_colore(f.group(1))
            if len(a) == 7 and len(b) == 7 and (c := contrasto(a, b)) < 4.5:
                bassi.append((selettore.strip()[-40:], a, b, round(c, 2)))
    return bassi


def segnali(m: dict) -> list[tuple[str, str, str]]:
    """(livello, cosa, perché) — livelli: strappo, piega, filo (dal più grave)."""
    s = []
    n_dim = len(m["dimensioni_testo"])
    if n_dim > 10:
        s.append(("piega", f"{n_dim} dimensioni di testo diverse", "una scala ne usa 6-8; il resto è rumore"))
    n_col = len(m["colori"])
    if n_col > 24:
        s.append(("piega", f"{n_col} colori diversi scritti nel codice", "segno di colori decisi pagina per pagina invece che da token"))
    if len(m["famiglie"]) > 3:
        s.append(("piega", f"{len(m['famiglie'])} famiglie di caratteri", "due bastano quasi sempre: " + ", ".join(f for f, _ in m["famiglie"])))
    if len(m["pesi"]) > 4:
        s.append(("filo", f"{len(m['pesi'])} pesi del carattere", "tre o quattro pesi danno gerarchia, di più la confondono"))
    if m["fuori_griglia"]:
        s.append(("piega", f"{sum(n for _, n in m['fuori_griglia'])} spaziature fuori griglia (4px, mezzi passi da 2px fino a 12px)",
                  ", ".join(v for v, _ in m["fuori_griglia"][:8])))
    if m["outline_tolto"] and not m["focus_definiti"]:
        s.append(("strappo", f"focus tolto {volte(m['outline_tolto'])} e mai sostituito", "chi usa la tastiera non vede dove si trova (WCAG 2.4.7)"))
    for sel, a, b, c in m.get("contrasti_bassi", []):
        s.append(("strappo" if c < 3 else "piega", f"contrasto {c}:1 in `{sel}`", f"testo {a} su {b}; il minimo è 4,5:1"))
    if m["img_senza_alt"]:
        s.append(("strappo", f"{m['img_senza_alt']} immagini senza alt", "lettori di schermo e SEO"))
    if m["img_senza_misure"]:
        s.append(("filo", f"{m['img_senza_misure']} immagini senza width/height", "la pagina salta mentre carica (CLS)"))
    if m["transition_all"]:
        s.append(("filo", f"transition: all {volte(m['transition_all'])}", "anima anche proprietà costose; elenca quelle che servono"))
    if m["transition_all"] + m["testo_a_gradiente"] and not m["reduced_motion"]:
        s.append(("filo", "nessuna regola prefers-reduced-motion", "chi soffre di disturbi vestibolari non può spegnere le animazioni"))
    if m["important"] > 5:
        s.append(("filo", f"{m['important']} !important", "la cascata è sfuggita di mano"))
    if len(set(m["zindex"])) > 6:
        s.append(("filo", f"{len(set(m['zindex']))} valori di z-index", "serve una scala dei livelli: " + ", ".join(map(str, sorted(set(m['zindex']))))))
    if len(m["raggi"]) > 5:
        s.append(("filo", f"{len(m['raggi'])} raggi degli angoli diversi", "due o tre raggi bastano"))
    if len(m["ombre"]) > 4:
        s.append(("filo", f"{len(m['ombre'])} ombre diverse", "le ombre sono livelli di altezza: due o tre"))
    if m["testo_a_gradiente"]:
        s.append(("piega", f"testo a gradiente {volte(m['testo_a_gradiente'])}", "uno dei segni più riconoscibili delle interfacce generate"))
    if m["emoji"] > 3:
        s.append(("filo", f"{m['emoji']} emoji nel codice dell'interfaccia", "come icone o decorazione abbassano la credibilità"))
    ordine = {"strappo": 0, "piega": 1, "filo": 2}
    return sorted(s, key=lambda x: ordine[x[0]])


def scheda(radice: str, m: dict) -> str:
    out = [f"# Scheda di misura · `{radice}`", f"{m['file']} file letti.", ""]
    sg = segnali(m)
    out.append("## Segnali" if sg else "## Segnali\nNessun segnale: le misure sono in ordine.")
    out += [f"- **{liv}** · {cosa}: {perche}" for liv, cosa, perche in sg]
    out += ["", "## Misure", "| Voce | Quante | Le più usate |", "|---|---|---|"]
    for voce, chiave in (("Dimensioni testo", "dimensioni_testo"), ("Colori", "colori"), ("Pesi", "pesi"),
                         ("Famiglie", "famiglie"), ("Raggi", "raggi"), ("Ombre", "ombre")):
        valori = m[chiave]
        out.append(f"| {voce} | {len(valori)} | " + ", ".join(f"`{v}`×{n}" for v, n in valori[:6]) + " |")
    out.append(f"| Spaziature fuori griglia | {sum(n for _, n in m['fuori_griglia'])} | "
               + ", ".join(f"`{v}`×{n}" for v, n in m["fuori_griglia"][:6]) + " |")
    out += ["", "Livelli: **strappo** si vede o esclude qualcuno, va ricucito subito; **piega** abbassa la qualità percepita; **filo** è un dettaglio da rifinire.",
            "_Le misure dicono dove guardare. Il giudizio si dà guardando la pagina renderizzata._"]
    return "\n".join(out)


def cartamodello(m: dict) -> str:
    """Bozza di DESIGN.md: i valori più usati diventano i candidati token."""
    out = ["# DESIGN.md (bozza da cartamodello)", "",
           "Valori ricavati dal codice per frequenza. Rivedi i nomi, unisci i quasi-uguali, poi rendili token.", ""]
    out += ["## Colori", "| Token proposto | Valore | Usi |", "|---|---|---|"]
    out += [f"| `--colore-{i + 1}` | `{c}` | {n} |" for i, (c, n) in enumerate(m["colori"][:12])]
    out += ["", "## Testo", "| Token proposto | Valore | Usi |", "|---|---|---|"]
    out += [f"| `--testo-{i + 1}` | `{v}` | {n} |" for i, (v, n) in enumerate(m["dimensioni_testo"][:8])]
    out += ["", "## Caratteri"] + [f"- {f} ({n})" for f, n in m["famiglie"][:3]]
    in_griglia = sorted({abs(v) for v, _ in m["spazi"] if v % 4 == 0 and v})
    out += ["", "## Spaziature", "Valori già sulla griglia di 4px: " + ", ".join(f"{int(v)}" for v in in_griglia[:12])]
    out += ["", "## Raggi e ombre"] + [f"- raggio `{r}` ({n})" for r, n in m["raggi"][:3]] + [f"- ombra `{o}` ({n})" for o, n in m["ombre"][:3]]
    return "\n".join(out)


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("radice", help="file o cartella del progetto")
    ap.add_argument("--json", action="store_true")
    ap.add_argument("--cartamodello", action="store_true", help="stampa una bozza di DESIGN.md")
    a = ap.parse_args()
    radice = Path(a.radice)
    if not radice.exists():
        print(f"{a.radice} non esiste", file=sys.stderr)
        return 2
    m = misura(radice)
    if a.json:
        print(json.dumps({**m, "segnali": segnali(m)}, ensure_ascii=False, indent=2, default=str))
    elif a.cartamodello:
        print(cartamodello(m))
    else:
        print(scheda(a.radice, m))
    return 1 if any(liv == "strappo" for liv, *_ in segnali(m)) else 0


if __name__ == "__main__":
    sys.exit(main())
