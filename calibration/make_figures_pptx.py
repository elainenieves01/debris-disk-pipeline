"""Collect the 1000TP Lorentzian figures into one labelled PowerPoint.

Usage: python make_figures_pptx.py TEMPLATE.pptx [OUT.pptx]

TEMPLATE supplies the theme and slide layouts (its own slides are not copied, and
it is not modified). Every figure slide gets a title, a one-line description, a tag
naming the cut applied to the data, and a figure number. Tall panel grids are cut
into two halves (column headings repeated) so the panels are large enough to read.
"""
import io
import posixpath
import re
import sys
import zipfile
from pathlib import Path
from xml.sax.saxutils import escape

import numpy as np
from PIL import Image

HERE = Path(__file__).resolve().parent
EMU = 914400
Image.MAX_IMAGE_PIXELS = None

# ---------------------------------------------------------------- slide list
CUTS = {  # key: (tag text, fill colour)
    "raw": ("RAW: no cut", "404040"),
    "ray": ("RAYLEIGH CUT", "1F5FAD"),
    "disk": ("DISK CUT 85-130 AU", "B4500F"),
    "cmp": ("RAW vs CUTS", "5B3C88"),
    "setup": ("SETUP", "2E6B4F"),
    "gp": ("GIANT PLANET", "2E6B4F"),
    "stir": ("STIRRING ANALYSIS", "2E6B4F"),
}
CUT_NAME = {"raw": "raw", "ray": "Rayleigh cut", "disk": "disk cut"}
# cut key -> file tag of curve-based figures (untagged files carry the Rayleigh cut)
CURVE = {"raw": "_raw", "ray": "", "disk": "_disk"}
ROLE = {"": "massive planetesimals", "_TP": "test particles"}
QS = ["2.5", "3.5", "4.2"]

deck = []  # ("section", title, subtitle) or ("fig", title, description, cut, file, split)


def section(title, sub=""):
    deck.append(("section", title, sub))


def fig(title, desc, cut, name, split=False, short=None):
    """short: True = short (100-yr cadence) run included in the curves, False = not included, None = n/a."""
    deck.append(("fig", title, desc, cut, name, split, short))


section("1. Setup", "Where the giant planet starts and where its resonances fall")
fig("Giant planet initial semimajor axis vs mass",
    "The planet starts 5 Hill radii inside the innermost disk body (95.04 AU); same for q = 2.5, 3.5, 4.2.",
    "setup", "giant_planet_a_vs_mass.png")
fig("Resonance locations: 1 Jupiter-mass planet",
    "Exterior mean-motion resonances over the disk, with one q = 2.5 run overlaid at t = 0 and 10 Myr.",
    "setup", "resonances_preview.png")
fig("Resonance locations: 1 Earth-mass planet",
    "Exterior mean-motion resonances over the initial disk (no run overlaid).",
    "setup", "resonances_preview_1Mearth.png")

section("2. RMS eccentricity and inclination vs time",
        "All runs on one axis; late-time power-law fits from 100,000 yr")
for cut in ("raw", "ray", "disk"):
    for role in ("", "_TP"):
        for q, word in (("e", "eccentricity"), ("inc", "inclination")):
            fig(f"RMS {word} vs time: {ROLE[role]}, {CUT_NAME[cut]}",
                f"One curve per run over 20 Myr; blue, orange and green families are q = 2.5, 3.5, 4.2. Fits start at 10^5 yr.",
                cut, f"rms_{q}_lorentzian_overlay_1000TP_20Myr{role}{CURVE[cut]}.png", short=False)

section("3. RMS vs time with the fine early run",
        "Runs saved every 100 yr up to 10,000 yr, joined to the 20 Myr runs (snapshot every 1000 yr) after that")
for cut in ("raw", "ray", "disk"):
    for role in ("", "_TP"):
        for q, word in (("e", "eccentricity"), ("inc", "inclination")):
            fig(f"RMS {q} vs time, fine early run: {ROLE[role]}, {CUT_NAME[cut]}",
                "Up to 10^4 yr from the 100-yr-cadence runs, after that from the 20 Myr runs. Fits start at 10^5 yr.",
                cut, f"rms_{q}_lorentzian_overlay_1000TP_20Myr{role}{CURVE[cut]}_combined.png", short=True)

section("4. RMS e and i by size-distribution slope q",
        "One slide per q, coloured by planet mass; e on the left, inclination on the right")
for cut in ("raw", "ray", "disk"):
    for role in ("", "_TP"):
        for q in QS:
            fig(f"RMS e and inclination, q = {q}: {ROLE[role]}, {CUT_NAME[cut]}",
                "All planet masses at one q. Legend gives slope p fitted from 10^5 yr and from 10^6 yr.",
                cut, f"rms_lorentzian_subsets_1000TP_20Myr{role}{CURVE[cut]}_combined/by_q_{q}.png", short=True)

section("5. Trends with planet mass", "RMS values and power-law slopes against giant-planet mass")
for cut in ("raw", "ray", "disk"):
    fig(f"RMS e and inclination vs planet mass, {CUT_NAME[cut]}",
        "Values at 1, 10 and 20 Myr. Solid: massive planetesimals. Dashed: test particles. Colour: q.",
        cut, f"rms_vs_planet_mass_1000TP{CURVE[cut]}.png")
for cut in ("raw", "ray", "disk"):
    fig(f"Late-time slope vs planet mass, {CUT_NAME[cut]}",
        "Power-law slope p of RMS e (top) and RMS inclination (bottom), fitted from 10^5 yr and 10^6 yr.",
        cut, f"slope_vs_planet_mass_1000TP_20Myr{CURVE[cut]}_combined.png", short=True)

section("6. Broken power-law fits (one knee)", "Raw and disk cut; whole record and t > 100,000 yr")
for start, when in (("", "whole record"), ("_from1e5", "from 10^5 yr")):
    for cut in ("raw", "disk"):
        fig(f"Broken power-law parameters vs planet mass, {when}, {CUT_NAME[cut]}",
            "Slope before the knee, slope after it, and knee time, for RMS e (left) and inclination (right).",
            cut, f"broken_power_law_vs_mass{CURVE[cut]}{start}.png", short=False)
for start, when in (("", "whole record"), ("_from1e5", "from 10^5 yr")):
    for cut in ("raw", "disk"):
        for q, word in (("e", "eccentricity"), ("inc", "inclination")):
            fig(f"Broken power-law fit of RMS {word}, {when}, {CUT_NAME[cut]}",
                "Rows: planet mass. Columns: q. Blue: massive planetesimals; orange: test particles; vertical line: knee.",
                cut, f"broken_power_law_rms_{q}{CURVE[cut]}{start}.png", split=True, short=False)

section("7. Disk scale height", "H/r = RMS inclination (rad) / sqrt(2)")
for cut in ("raw", "ray", "disk"):
    fig(f"Disk scale height H/r vs time, {CUT_NAME[cut]}",
        "Top: massive planetesimals. Bottom: test particles. Columns: q. Final H/r is listed in each panel.",
        cut, f"scale_height_vs_time_1000TP_20Myr{CURVE[cut]}.png", short=False)

section("8. The giant planet itself", "All 21 runs with a planet; two had not reached 20 Myr")
fig("Giant planet orbit vs time: a, e and inclination",
    "Rows: planet mass. The three colours in each panel are the three q runs.",
    "gp", "planet_tracks_ae_1000TP.png", split=True)
fig("Giant planet x-y track",
    "Position at each snapshot; colour is time, open circle is the start, red square is the end.",
    "gp", "planet_tracks_xy_1000TP.png", split=True)

section("9. Orbits at 20 Myr", "Semimajor axis, eccentricity and pericenter of every body")
for cut, tag in (("raw", ""), ("disk", "_disk")):
    for role, who in (("", "planetesimals and test particles"), ("_MP", "massive planetesimals"),
                      ("_TP", "test particles")):
        for zoom, view in (("", "full range"), ("_zoom", "zoom on the disk")):
            fig(f"a vs e at 20 Myr: {who}, {view}, {CUT_NAME[cut]}",
                "Rows: planet mass. Columns: q. Grey: initial positions.",
                cut, f"a_vs_e_20Myr_1000TP{role}{zoom}{tag}.png", split=True)
for cut, tag in (("raw", ""), ("disk", "_disk")):
    fig(f"Pericenter vs semimajor axis at 20 Myr, {CUT_NAME[cut]}",
        "Blue: massive planetesimals. Orange: test particles. Dashed line: planet's semimajor axis.",
        cut, f"pericenter_vs_a_20Myr_1000TP{tag}.png", split=True)

section("10. Where the bodies are at 20 Myr", "Semimajor-axis histograms, face-on and edge-on positions")
for cut, tag in (("raw", ""), ("disk", "_disk")):
    fig(f"Semimajor-axis distribution, runs pooled by planet mass, {CUT_NAME[cut]}",
        "Top: disk region. Bottom: full range. Grey: initial distribution.",
        cut, f"a_histogram_20Myr_1000TP{tag}.png")
    for view, label in (("ring", "disk region"), ("full", "full range")):
        fig(f"Semimajor-axis histogram, each run, {label}, {CUT_NAME[cut]}",
            "Rows: planet mass. Columns: q.",
            cut, f"a_histogram_20Myr_1000TP{tag}_per_run_{view}.png", split=True)
for kind, name, note in (("xy", "Face-on (x-y)", "Positions relative to the star."),
                         ("xz", "Edge-on (x-z)", "Positions relative to the star; z axis is stretched.")):
    for role, who, cut, tag in (("", "planetesimals and test particles", "raw", ""),
                                ("_MP", "massive planetesimals", "raw", ""),
                                ("_TP", "test particles", "raw", ""),
                                ("", "planetesimals and test particles", "disk", "_disk")):
        for view, label in (("ring", "disk region"), ("full", "full range")):
            fig(f"{name}: {who}, {label}, {CUT_NAME[cut]}",
                f"Rows: planet mass. Columns: q. {note}",
                cut, f"{kind}_20Myr_1000TP{tag}_per_run_{view}{role}.png", split=True)

section("11. Bodies lost", "How many bodies leave the simulation or the disk")
fig("Number of bodies remaining in each snapshot",
    "Bodies still in the simulation. An x marks a run that had not reached 20 Myr.",
    "raw", "particle_count_1000TP.png")
fig("Bodies lost from the disk region vs time",
    "Counts bodies scattered outside 85 <= a <= 130 AU or removed from the simulation.",
    "disk", "disk_lost_1000TP.png")
fig("Bodies lost at 20 Myr: raw vs Rayleigh cut vs disk cut",
    "Raw counts bodies removed from the simulation; the other two add the bodies each cut excludes.",
    "cmp", "bodies_lost_raw_rayleigh_disk_20Myr_1000TP.png")
fig("Loss and scattering fractions vs planet mass",
    "At 20 Myr: removed from the simulation, scattered inside 85 AU, scattered beyond 130 AU.",
    "raw", "loss_scatter_fractions_20Myr_1000TP.png")

section("12. Energy conservation", "Integration accuracy: total energy error at every snapshot")
fig("Energy conservation per snapshot, all runs",
    "|(E-E0)/E0| of the whole simulation (all bodies, no cut); jumps coincide with bodies removed. 22 finished runs; error stays below 6e-5.",
    "raw", "energy_conservation_1000TP_20Myr.png")

section("13. Stirring levels", "Stirred / scattered / unstirred bodies at 20 Myr (Costa, Pearce & Krivov 2023 code); all 800 MP + 1000 TP of each run")
fig("Stirring outcome of every run, by initial semimajor axis",
    "Rows PSD2A/B/C, columns no planet to 1 M_Jup; each title gives the run's stirred / scattered / unstirred totals. PSD2C 500 Mearth not finished.",
    "stir", "stirring_panel_all_runs.png")
fig("Stirred and scattered bodies vs planet mass",
    "Totals out of 1800 bodies per run at 20 Myr; scattering peaks at 50-100 Mearth and is highest for PSD2C. PSD2C 500 Mearth not finished.",
    "stir", "stirring_counts_vs_planet_mass_20Myr.png")

section("Appendix A", "RMS curves with fits starting at 1,000,000 yr, with and without the short run")
for cut in ("raw", "ray", "disk"):
    for role in ("", "_TP"):
        for q, word in (("e", "eccentricity"), ("inc", "inclination")):
            fig(f"RMS {word} vs time, fits from 10^6 yr: {ROLE[role]}, {CUT_NAME[cut]}",
                "Same curves as section 2; only the fitting window differs.",
                cut, f"rms_{q}_lorentzian_overlay_1000TP_20Myr{role}{CURVE[cut]}_fit1e6.png", short=False)

for cut in ("raw", "ray", "disk"):
    for role in ("", "_TP"):
        for q, word in (("e", "eccentricity"), ("inc", "inclination")):
            fig(f"RMS {q}, fine early run, fits from 10^6 yr: {ROLE[role]}, {CUT_NAME[cut]}",
                "Same curves as section 3; only the fitting window differs.",
                cut, f"rms_{q}_lorentzian_overlay_1000TP_20Myr{role}{CURVE[cut]}_combined_fit1e6.png", short=True)

section("Appendix B", "The earlier figures without the short run: per-q RMS plots and slope vs planet mass")
for cut in ("raw", "ray", "disk"):
    for role in ("", "_TP"):
        for q in QS:
            fig(f"RMS e and inclination, q = {q}: {ROLE[role]}, {CUT_NAME[cut]}",
                "Same as section 4 but without the short run: curves start at 1000 yr.",
                cut, f"rms_lorentzian_subsets_1000TP_20Myr{role}{CURVE[cut]}/by_q_{q}.png", short=False)
for cut in ("raw", "ray", "disk"):
    fig(f"Late-time slope vs planet mass, {CUT_NAME[cut]}",
        "Same as section 5 but from the curves without the short run.",
        cut, f"slope_vs_planet_mass_1000TP_20Myr{CURVE[cut]}.png", short=False)


# ---------------------------------------------------------------- images
def split_grid(im):
    """Cut a panel grid into two halves at a blank row, repeating the headings."""
    ink = np.asarray(im.convert("L")) < 250
    h, w = ink.shape
    # ignore the right edge, where a colour bar can run the full height
    blank = ~ink[:, :int(0.88 * w)].any(axis=1)
    # first long horizontal line = top edge of the first panel
    top = None
    for y in range(h):
        padded = np.concatenate(([0], ink[y].astype(np.int8), [0]))
        edges = np.flatnonzero(np.diff(padded))
        if edges.size and (edges[1::2] - edges[::2]).max() > 0.12 * w:
            top = y
            break
    head = top - 1
    while head > 0 and not blank[head]:
        head -= 1
    # widest blank band near the middle of the body
    mid = (head + h) // 2
    lo, hi = int(mid - 0.09 * h), int(mid + 0.09 * h)
    best, start = None, None
    for y in range(lo, hi + 1):
        if y < hi and blank[y]:
            start = y if start is None else start
        elif start is not None:
            band = (y - start, -abs((start + y) // 2 - mid), (start + y) // 2)
            best = band if best is None or band > best else best
            start = None
    cut = best[2] if best else mid
    first = im.crop((0, 0, w, cut))
    second = Image.new("RGB", (w, head + h - cut), "white")
    second.paste(im.crop((0, 0, w, head)), (0, 0))
    second.paste(im.crop((0, cut, w, h)), (0, head))
    return [first, second]


def png_bytes(im):
    if max(im.size) > 3200:
        im.thumbnail((3200, 3200), Image.LANCZOS)
    buf = io.BytesIO()
    im.quantize(256, method=Image.MEDIANCUT, dither=Image.NONE).save(buf, "PNG", optimize=True)
    return buf.getvalue()


# ---------------------------------------------------------------- slide XML
NS = ('xmlns:a="http://schemas.openxmlformats.org/drawingml/2006/main" '
      'xmlns:r="http://schemas.openxmlformats.org/officeDocument/2006/relationships" '
      'xmlns:p="http://schemas.openxmlformats.org/presentationml/2006/main"')
RT = "http://schemas.openxmlformats.org/officeDocument/2006/relationships/"


def xfrm(x, y, w, h):
    return f'<a:xfrm><a:off x="{int(x * EMU)}" y="{int(y * EMU)}"/><a:ext cx="{int(w * EMU)}" cy="{int(h * EMU)}"/></a:xfrm>'


def run(text, size=None, color=None, bold=False):
    attrs = 'lang="en-US"' + (f' sz="{int(size * 100)}"' if size else "") + (' b="1"' if bold else "")
    fill = f'<a:solidFill><a:srgbClr val="{color}"/></a:solidFill>' if color else ""
    return f"<a:r><a:rPr {attrs}>{fill}</a:rPr><a:t>{escape(text)}</a:t></a:r>"


def placeholder(i, name, ph, box, text, size, anchor="b"):
    geom = f"<p:spPr>{xfrm(*box)}</p:spPr>" if box else "<p:spPr/>"
    body = f'<a:bodyPr anchor="{anchor}"><a:normAutofit/></a:bodyPr>' if box else "<a:bodyPr/>"
    return (f'<p:sp><p:nvSpPr><p:cNvPr id="{i}" name="{name}"/><p:cNvSpPr><a:spLocks noGrp="1"/></p:cNvSpPr>'
            f"<p:nvPr><p:ph {ph}/></p:nvPr></p:nvSpPr>{geom}<p:txBody>{body}<a:lstStyle/>"
            f"<a:p>{run(text, size)}</a:p></p:txBody></p:sp>")


def textbox(i, name, box, text, size, color, bold=False, align="l", fill=None):
    paint = f'<a:solidFill><a:srgbClr val="{fill}"/></a:solidFill>' if fill else "<a:noFill/>"
    return (f'<p:sp><p:nvSpPr><p:cNvPr id="{i}" name="{name}"/><p:cNvSpPr txBox="1"/><p:nvPr/></p:nvSpPr>'
            f'<p:spPr>{xfrm(*box)}<a:prstGeom prst="rect"><a:avLst/></a:prstGeom>{paint}</p:spPr>'
            f'<p:txBody><a:bodyPr wrap="square" lIns="45720" tIns="0" rIns="45720" bIns="0" anchor="ctr"/><a:lstStyle/>'
            f'<a:p><a:pPr algn="{align}"/>{run(text, size, color, bold)}</a:p></p:txBody></p:sp>')


def picture(i, rid, box, descr):
    return (f'<p:pic><p:nvPicPr><p:cNvPr id="{i}" name="Figure {i}" descr="{escape(descr, {chr(34): "&quot;"})}"/>'
            f'<p:cNvPicPr><a:picLocks noChangeAspect="1"/></p:cNvPicPr><p:nvPr/></p:nvPicPr>'
            f'<p:blipFill><a:blip r:embed="{rid}"/><a:stretch><a:fillRect/></a:stretch></p:blipFill>'
            f'<p:spPr>{xfrm(*box)}<a:prstGeom prst="rect"><a:avLst/></a:prstGeom></p:spPr></p:pic>')


def slide_xml(shapes):
    return (f'<?xml version="1.0" encoding="UTF-8" standalone="yes"?><p:sld {NS}><p:cSld><p:spTree>'
            '<p:nvGrpSpPr><p:cNvPr id="1" name=""/><p:cNvGrpSpPr/><p:nvPr/></p:nvGrpSpPr><p:grpSpPr/>'
            f'{"".join(shapes)}</p:spTree></p:cSld><p:clrMapOvr><a:masterClrMapping/></p:clrMapOvr></p:sld>')


def fit(sizes, area):
    """Place images side by side, as large as possible, centred in area (x, y, w, h)."""
    x, y, w, h = area
    gap = 0.15
    ratios = [a / b for a, b in sizes]
    height = min(h, (w - gap * (len(sizes) - 1)) / sum(ratios))
    left = x + (w - sum(r * height for r in ratios) - gap * (len(sizes) - 1)) / 2
    boxes = []
    for r in ratios:
        boxes.append((left, y + (h - height) / 2, r * height, height))
        left += r * height + gap
    return boxes


# ---------------------------------------------------------------- build
def build(template, out):
    missing = [d[4] for d in deck if d[0] == "fig" and not (HERE / d[4]).exists()]
    if missing:
        raise SystemExit("missing figures:\n  " + "\n  ".join(missing))

    src = zipfile.ZipFile(template)
    names = set(src.namelist())
    drop = re.compile(r"ppt/(slides|notesSlides|media|comments|charts|embeddings|diagrams|ink|tags)/|"
                      r"ppt/(authors|commentAuthors)\.xml|ppt/changesInfos/|ppt/revisionInfo\.xml|docProps/thumbnail")
    keep = {n for n in names if not drop.match(n)}
    # media used by the masters, layouts and theme stays
    for n in list(keep):
        if n.endswith(".rels"):
            base = posixpath.dirname(posixpath.dirname(n))
            for target, mode in re.findall(r'Target="([^"]+)"( TargetMode="External")?', src.read(n).decode()):
                if not mode and "media/" in target:
                    keep.add(posixpath.normpath(posixpath.join(base, target)).lstrip("/"))

    layouts = {}
    for n in names:
        if re.match(r"ppt/slideLayouts/slideLayout\d+\.xml$", n):
            m = re.search(r'<p:cSld name="([^"]+)"', src.read(n).decode())
            layouts[m.group(1)] = posixpath.basename(n)

    slides, media, sections = [], {}, []

    def add(layout, shapes, images=()):
        n = len(slides) + 1
        rels = [f'<Relationship Id="rId1" Type="{RT}slideLayout" Target="../slideLayouts/{layouts[layout]}"/>']
        for rid, name in images:
            rels.append(f'<Relationship Id="{rid}" Type="{RT}image" Target="../media/{name}"/>')
        slides.append((slide_xml(shapes),
                       '<?xml version="1.0" encoding="UTF-8" standalone="yes"?><Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">'
                       + "".join(rels) + "</Relationships>"))
        sections[-1][1].append(255 + n)

    sections.append(("Introduction", []))
    add("Title Slide", [
        placeholder(2, "Title", 'type="ctrTitle"', None, "Debris disk stirring: labelled figures", None),
        placeholder(3, "Subtitle", 'type="subTitle" idx="1"', None,
                    "1000TP Lorentzian PSD2 runs, 800 massive planetesimals + 1000 test particles, 20 Myr", None)])
    guide = [
        ("RAW: no cut", "404040", "Every body still in the simulation."),
        ("RAYLEIGH CUT", "1F5FAD", "Removes bodies with e > 5 sigma, sigma = median(e) / sqrt(2 ln 2), chosen at the last snapshot; "
                                   "only applied if the median e has grown at least 30 times."),
        ("DISK CUT 85-130 AU", "B4500F", "Keeps bodies with 85 <= a <= 130 AU at each snapshot; no Rayleigh cut."),
    ]
    shapes = [placeholder(2, "Title", 'type="title"', (0.6, 0.35, 12.1, 0.8), "How to read the labels", 32)]
    for k, (tag, colour, text) in enumerate(guide):
        y = 1.6 + 1.05 * k
        shapes.append(textbox(3 + 2 * k, f"Tag {k}", (0.7, y + 0.12, 2.5, 0.42), tag, 14, "FFFFFF", True, "ctr", colour))
        shapes.append(textbox(4 + 2 * k, f"Meaning {k}", (3.45, y, 9.2, 0.66), text, 16, "262626"))
    notes = [
        "q = 2.5, 3.5, 4.2 are the size-distribution slopes of runs PSD2A, PSD2B and PSD2C.",
        "Planet masses in order: none, 1, 10, 25, 50, 100 Earth masses, 1 Jupiter mass (318), 500 Earth masses.",
        "22 of 24 runs reach 20 Myr. Missing: q = 2.5 with 25 Earth masses, and q = 4.2 with 500 Earth masses.",
    ]
    for k, text in enumerate(notes):
        shapes.append(textbox(20 + k, f"Note {k}", (0.7, 5.0 + 0.55 * k, 12.0, 0.45), text, 16, "262626"))
    add("Title Only", shapes)

    number = 0
    for item in deck:
        if item[0] == "section":
            sections.append((item[1], []))
            add("Section Header", [
                placeholder(2, "Title", 'type="title"', None, item[1], 44),
                placeholder(3, "Text", 'type="body" idx="1"', None, item[2], None)])
            continue
        _, title, desc, cut, name, split, short = item
        number += 1
        im = Image.open(HERE / name).convert("RGB")
        parts = split_grid(im) if split else [im]
        images, pics = [], []
        for k, (part, box) in enumerate(zip(parts, fit([p.size for p in parts], (0.25, 1.33, 12.83, 5.8)))):
            media_name = f"fig{number:03d}_{k + 1}.png"
            rid = f"rId{k + 2}"
            images.append((rid, media_name))
            media[media_name] = png_bytes(part)
            half = f" (part {k + 1} of {len(parts)})" if len(parts) > 1 else ""
            pics.append(picture(10 + k, rid, box, f"Fig. {number}: {title}{half}. Source file {name}"))
        tag, colour = CUTS[cut]
        add("Title Only", [
            placeholder(2, "Title", 'type="title"', (0.35, 0.12, 10.1, 0.66), title, 24, "ctr"),
            *( [textbox(6, "Short run label", (0.35, 0.86, 3.2, 0.32),
                        "SHORT RUN SIMULATION INCLUDED" if short else "SHORT RUN SIMULATION NOT INCLUDED", 10, "FFFFFF", True, "ctr",
                        "5B3C88" if short else "7F7F7F")] if short is not None else []),
            textbox(3, "Description", (3.7 if short is not None else 0.35, 0.82, 6.75 if short is not None else 10.1, 0.42),
                    desc, 12 if short is not None else 13, "595959"),
            textbox(4, "Cut label", (10.65, 0.24, 2.35, 0.42), tag, 13, "FFFFFF", True, "ctr", colour),
            textbox(5, "Figure number", (10.65, 0.85, 2.35, 0.36), f"Fig. {number}", 13, "595959", True, "r"),
            *pics], images)

    pres = src.read("ppt/presentation.xml").decode()
    pres_rels = src.read("ppt/_rels/presentation.xml.rels").decode()
    types = src.read("[Content_Types].xml").decode()

    pres_rels = re.sub(r"<Relationship [^>]*/>",
                       lambda m: "" if re.search(r'Target="/?(ppt/)?(slides/|authors|commentAuthors|changesInfos|revisionInfo)', m.group(0))
                       else m.group(0), pres_rels)
    pres_rels = pres_rels.replace("</Relationships>", "".join(
        f'<Relationship Id="rId{1000 + n}" Type="{RT}slide" Target="slides/slide{n}.xml"/>'
        for n in range(1, len(slides) + 1)) + "</Relationships>")
    ids = "".join(f'<p:sldId id="{255 + n}" r:id="rId{1000 + n}"/>' for n in range(1, len(slides) + 1))
    pres = re.sub(r"<p:sldIdLst>.*?</p:sldIdLst>", f"<p:sldIdLst>{ids}</p:sldIdLst>", pres, flags=re.S)
    pres = re.sub(r"<p:custShowLst>.*?</p:custShowLst>", "", pres, flags=re.S)
    sec = "".join(
        f'<p14:section name="{escape(name)}" id="{{00000000-0000-0000-0000-{i:012d}}}"><p14:sldIdLst>'
        + "".join(f'<p14:sldId id="{s}"/>' for s in members) + "</p14:sldIdLst></p14:section>"
        for i, (name, members) in enumerate(sections, 1))
    pres = re.sub(r"(<p14:sectionLst[^>]*>).*?(</p14:sectionLst>)", lambda m: m.group(1) + sec + m.group(2), pres, flags=re.S)

    def part_kept(m):
        part = m.group(1).lstrip("/")
        return m.group(0) if part in keep else ""

    types = re.sub(r'<Override PartName="([^"]+)"[^>]*/>', part_kept, types)
    if 'Extension="png"' not in types:
        types = types.replace("<Default ", '<Default Extension="png" ContentType="image/png"/><Default ', 1)
    types = types.replace("</Types>", "".join(
        f'<Override PartName="/ppt/slides/slide{n}.xml" ContentType="application/vnd.openxmlformats-officedocument.presentationml.slide+xml"/>'
        for n in range(1, len(slides) + 1)) + "</Types>")
    app = ('<?xml version="1.0" encoding="UTF-8" standalone="yes"?><Properties xmlns="http://schemas.openxmlformats.org/officeDocument/2006/extended-properties">'
           "<Application>Microsoft Office PowerPoint</Application></Properties>")

    replaced = {"ppt/presentation.xml": pres, "ppt/_rels/presentation.xml.rels": pres_rels,
                "[Content_Types].xml": types, "docProps/app.xml": app}
    with zipfile.ZipFile(out, "w", zipfile.ZIP_DEFLATED) as z:
        for n in sorted(keep):
            if n == "_rels/.rels":
                z.writestr(n, re.sub(r'<Relationship [^>]*thumbnail[^>]*/>', "", src.read(n).decode()))
            elif n in replaced:
                z.writestr(n, replaced[n])
            else:
                z.writestr(n, src.read(n))
        for n, (xml, rels) in enumerate(slides, 1):
            z.writestr(f"ppt/slides/slide{n}.xml", xml)
            z.writestr(f"ppt/slides/_rels/slide{n}.xml.rels", rels)
        for name, data in media.items():
            z.writestr(f"ppt/media/{name}", data)
    print(f"saved {out}: {len(slides)} slides, {number} figures")


if __name__ == "__main__":
    if len(sys.argv) < 2:
        raise SystemExit(__doc__)
    build(sys.argv[1], sys.argv[2] if len(sys.argv) > 2 else HERE / "Lorentzian_1000TP_labelled_figures.pptx")
