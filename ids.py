"""Draw ids.png: four IDs written by models and three drawn by Python.   python ids.py   (needs matplotlib)"""
import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch

from zigzag import changes, digits

ROWS = [("Claude Opus 4.8", "8F3A1C2D-4B5E-4A6F-9C7D-1E2F3A4B5C6D"), ("GPT-5.4 nano", "B4D8B7F1-6A9F-4C7C-9B9F-2B1A6B9E3C4D"),
        ("Gemma 4 31B", "A4B2C8D1-7E3F-4C92-B0A5-D6E1F2A3B4C5"), ("Grok 4.7", "7C4E9A21-B6D3-4F18-9E52-A1D80C3F6B47"), None,
        ("Python", "9FDBC396-C57F-4F14-B898-0AFDCCE862E6"), ("Python", "07778303-73BC-4165-8E18-4EAF0AA7DBC3"),
        ("Python", "79A60E77-4B67-4C0F-9044-32E0FFAB55C1")]
INK, SOFT = "#1f2328", "#57606a"
plt.rcParams.update({"font.family": ["Segoe UI", "DejaVu Sans"], "text.color": INK})
figure, ax = plt.subplots(figsize=(11, 4.9))
y = 0
for row in ROWS:
    if row is None:
        y -= 0.75
        ax.text(0, y + 0.62, "Drawn at random by the computer", fontsize=13, fontweight="bold")
        continue
    name, uuid = row
    ax.text(-0.35, y, name, ha="right", va="center", fontsize=12.5)
    for i, c in enumerate(digits(uuid)):
        letter = c in "ABCDEF"
        ax.add_patch(FancyBboxPatch((i + 0.06, y - 0.38), 0.88, 0.76, boxstyle="round,pad=0,rounding_size=0.1", lw=0,
                                    facecolor="#f47230" if letter else "#dbe8fb"))
        ax.text(i + 0.5, y - 0.02, c, ha="center", va="center", fontsize=12, fontweight="bold", family="DejaVu Sans Mono",
                color="#2b1004" if letter else "#174a94")
    ax.text(32.4, y, f"{changes(uuid)} changes", va="center", fontsize=12.5)
    y -= 1
ax.text(0, 0.62, "Written by a model that was asked for a unique ID", fontsize=13, fontweight="bold")
ax.set_xlim(-5.6, 36.2)
ax.set_ylim(y + 0.45, 1.15)
ax.axis("off")
figure.subplots_adjust(left=0.005, right=0.995, top=0.99, bottom=0.08)
figure.text(0.138, 0.025, "Letters in orange, digits in blue. A random ID changes about 14 times.", fontsize=11.5, color=SOFT)
figure.savefig("ids.png", dpi=150)
