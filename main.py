import os

TEXT = """Santal 33-inspired EDP, 100 g at 18% concentrate: creamy sandalwood, dry cedar, green violet-cardamom, smoky leather.
TOP 1.90 g: cardamom oil 0.80, violet leaf absolute 10% in DPG 0.60, pink pepper 0.30, bergamot FCF 0.20.
HEART 4.60 g: Iso E Super 2.20, Hedione 1.10, Virginia cedarwood 0.90, orris butter 10% in DPG 0.40.
BASE 11.50 g: Australian sandalwood 4.15, Javanol 1.20, Ambroxan 1.70, Galaxolide 1.40, Cashmeran 0.90, Atlas cedarwood 0.80, labdanum absolute 0.45, vetiver 0.40, rectified birch tar 10% in DPG 0.50.
Concentrate 18.00 g + perfumer's alcohol 82.00 g.
Weigh to 0.01 g, gloves on. Dissolve Ambroxan in 10 g of the alcohol, then stir in base, heart, top. Rest 48 h, add remaining alcohol, macerate sealed, dark and cool 4-6 weeks, shaking weekly. Chill, filter if cloudy, rest 48 h, bottle.
Patch test first: one spray on inner elbow, wait 24 h; do not wear if redness/itching occurs or on broken skin. Flammable until dry; keep from flame, eyes, children; check IFRA limits.
"""

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(TEXT)
