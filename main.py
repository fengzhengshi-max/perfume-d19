import os

TEXT = """Black Opium-inspired perfume (24 g, for a 30 ml bottle)

Weigh on a 0.01 g scale into a glass beaker:
vanilla absolute 1.0 g; coffee absolute 0.8 g; jasmine absolute 0.6 g; orange blossom absolute 0.5 g; patchouli oil 0.5 g; cedarwood oil 0.5 g; pear accord 10% in alcohol (ethyl 2-methylbutyrate) 0.4 g; pink pepper oil 0.2 g; perfumer's alcohol (190-proof ethanol) 19.5 g.

Steps: 1) Stir patchouli, cedarwood, vanilla and coffee together. 2) Stir in jasmine and orange blossom, then pear and pink pepper. 3) Add alcohol slowly while stirring; funnel into a dark spray bottle, cap tightly.
Macerate 2-4 weeks in a cool dark cupboard, shaking gently daily for week one; coffee and vanilla round out, florals settle. If cloudy, rest 48 hours, then decant or coffee-filter.
Safety: flammable, keep from flames. Patch-test one spray inside the elbow, wait 24 hours; never on broken/irritated skin or near eyes, and stop if it itches or reddens. Dark absolutes may stain pale fabric: spray skin only."""

assert 1 <= len(TEXT) <= 1000, len(TEXT)

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(TEXT)
print(len(TEXT))
