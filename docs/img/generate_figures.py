"""Generate README SVG figures. No third-party dependencies."""
from fractions import Fraction
from pathlib import Path

OUT = str(Path(__file__).resolve().parent)

def rho(s):
    return Fraction(9, 20) + Fraction(1, 7 * 2 ** (s - 1)) + Fraction(1, 1120 * 16 ** (s - 1))

FONT = "font-family='-apple-system,BlinkMacSystemFont,Segoe UI,Helvetica,Arial,sans-serif'"

def convergence_svg():
    rows = [(s, rho(s)) for s in range(1, 9)]
    W, H = 760, 400
    ml, mr, mt, mb = 90, 30, 48, 64
    pw, ph = W - ml - mr, H - mt - mb
    ymin, ymax = 0.44, 0.62

    def X(i):
        return ml + pw * (i + 0.5) / len(rows)

    def Y(v):
        return mt + ph * (1 - (float(v) - ymin) / (ymax - ymin))

    parts = [f"<svg xmlns='http://www.w3.org/2000/svg' width='{W}' height='{H}' viewBox='0 0 {W} {H}' {FONT}>"]
    parts.append(f"<rect width='{W}' height='{H}' fill='none'/>")
    parts.append(f"<text x='{W/2}' y='28' text-anchor='middle' font-size='17' font-weight='600' fill='#c9d1d9'>Stationary relaxation acceptance &#961;<sub>s</sub> &#8594; 9/20</text>")
    for frac, lab in [(Fraction(9, 20), "0.45"), (Fraction(1, 2), "0.50"), (Fraction(11, 20), "0.55"), (Fraction(3, 5), "0.60")]:
        y = Y(frac)
        parts.append(f"<line x1='{ml}' y1='{y}' x2='{W-mr}' y2='{y}' stroke='#30363d' stroke-width='1'/>")
        parts.append(f"<text x='{ml-10}' y='{y+4}' text-anchor='end' font-size='12' fill='#8b949e'>{lab}</text>")
    yl = Y(Fraction(9, 20))
    parts.append(f"<line x1='{ml}' y1='{yl}' x2='{W-mr}' y2='{yl}' stroke='#006bff' stroke-width='1.5' stroke-dasharray='7 5'/>")
    parts.append(f"<text x='{ml+8}' y='{yl-8}' text-anchor='start' font-size='12.5' font-weight='600' fill='#006bff'>asymptote 9/20 (relaxation limit, not exact-test asymptotic)</text>")
    pts = " ".join(f"{X(i):.1f},{Y(v):.1f}" for i, (s, v) in enumerate(rows))
    parts.append(f"<polyline points='{pts}' fill='none' stroke='#3fb950' stroke-width='2'/>")
    labels = {1: "19/32", 2: "267/512", 3: "3979/8192", 4: "61323/131072"}
    for i, (s, v) in enumerate(rows):
        y = Y(v)
        parts.append(f"<circle cx='{X(i):.1f}' cy='{y:.1f}' r='4.5' fill='#3fb950'/>")
        tag = labels.get(s, "predicted" if s >= 7 else "")
        if s in labels:
            parts.append(f"<text x='{X(i):.1f}' y='{y-12:.1f}' text-anchor='middle' font-size='11' fill='#8b949e'>{tag}</text>")
        if s == 7:
            parts.append(f"<text x='{X(i):.1f}' y='{y+20:.1f}' text-anchor='middle' font-size='11' fill='#8b949e'>predicted</text>")
        parts.append(f"<text x='{X(i):.1f}' y='{H-mb+22}' text-anchor='middle' font-size='12' fill='#8b949e'>s={s}</text>")
    parts.append(f"<text x='{W/2}' y='{H-12}' text-anchor='middle' font-size='12.5' fill='#8b949e'>relaxation rung s (precisions 2s+1 / 2s+2), exact rational values, no Monte Carlo</text>")
    parts.append("</svg>")
    return "".join(parts)

def posterior_svg():
    rows = [
        ("uniform bits p=1/2", 0.25, "algebraic cap: no reweighting"),
        ("ternary-like p=0.4152", None, ""),
        ("Gaussian parity p=0.2129", 0.6961, "posterior mass on true tail"),
        ("narrow noise p=1/10", 0.9058, "posterior mass on true tail"),
    ]
    rows = [r for r in rows if r[1] is not None]
    W, H = 760, 300
    ml, mr, mt, mb = 210, 95, 48, 40
    pw = W - ml - mr
    bh = 34
    gap = 34
    parts = [f"<svg xmlns='http://www.w3.org/2000/svg' width='{W}' height='{H}' viewBox='0 0 {W} {H}' {FONT}>"]
    parts.append(f"<text x='{W/2}' y='28' text-anchor='middle' font-size='17' font-weight='600' fill='#c9d1d9'>Posterior mass on true tail coset (exact exhaustive Bayes, n=4, m=1)</text>")
    for i, (lab, v, note) in enumerate(rows):
        y = mt + 14 + i * (bh + gap)
        w = pw * v
        color = "#8b949e" if v == 0.25 else "#006bff"
        parts.append(f"<text x='{ml-12}' y='{y+bh/2+5}' text-anchor='end' font-size='13' fill='#c9d1d9'>{lab}</text>")
        parts.append(f"<rect x='{ml}' y='{y}' width='{pw}' height='{bh}' rx='5' fill='#21262d'/>")
        parts.append(f"<rect x='{ml}' y='{y}' width='{w:.1f}' height='{bh}' rx='5' fill='{color}'/>")
        parts.append(f"<text x='{ml+w+10:.1f}' y='{y+bh/2+5}' font-size='13.5' font-weight='600' fill='#c9d1d9'>{v:.4f}</text>")
    y0 = mt + 14
    y1 = mt + 14 + 2 * (bh + gap) + bh
    parts.append(f"<line x1='{ml+pw*0.25}' y1='{y0-6}' x2='{ml+pw*0.25}' y2='{y1+6}' stroke='#c9d1d9' stroke-width='1' stroke-dasharray='4 4' opacity='0.5'/>")
    parts.append(f"<text x='{ml+pw*0.25}' y='{y1+24}' text-anchor='middle' font-size='11.5' fill='#8b949e'>uniform-control floor 0.25</text>")
    parts.append("</svg>")
    return "".join(parts)

with open(f"{OUT}/relaxation_convergence.svg", "w") as f:
    f.write(convergence_svg())
with open(f"{OUT}/posterior_noise.svg", "w") as f:
    f.write(posterior_svg())
print("figures written")
