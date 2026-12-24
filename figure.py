"""Draw figure.png from the files in data/.   python figure.py   (needs matplotlib)"""
import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt

from count import interval, load, period, share

PERIODS = ["up to Nov 2022", "Dec 2022 - 2023", "2024", "2025", "2026"]
NAMES = ["up to\nNov 2022", "Dec 2022\n- 2023", "2024", "2025", "2026"]
winget = load("winget")
PANELS = [("Inno Setup scripts on GitHub", "a sample, one per owner", "#257de0", load("inno_github")),
          ("Inno Setup programs in winget", "Microsoft's full list", "#257de0", [r for r in winget if r["kind"] == "inno"]),
          ("WiX installer files on GitHub", "a sample, one per owner", "#257de0", load("wix_github")),
          ("Firefox extensions", "almost the full store, version 4 IDs", "#257de0", [r for r in load("firefox") if r["v4"] == "1"]),
          ("Julia packages", "the full registry", "#257de0", load("julia")),
          ("Control: other installers in winget", "the ID usually comes from a tool", "#8a8f98",
           [r for r in winget if r["kind"] == "other"])]
INK, SOFT = "#1f2328", "#57606a"
plt.rcParams.update({"font.family": ["Segoe UI", "DejaVu Sans"], "font.size": 12.5, "text.color": INK, "axes.labelcolor": INK,
                     "xtick.color": SOFT, "ytick.color": SOFT})
figure, axes = plt.subplots(2, 3, figsize=(16, 9.4), sharey=True)
for ax, (title, note, color, rows) in zip(axes.flat, PANELS):
    for i, name in enumerate(PERIODS):
        k, n, _ = share([r for r in rows if period(r["month"]) == name])
        low, high = interval(k, n)
        ax.bar(i, 100 * k / n, 0.62, color=color, zorder=2)
        ax.plot([i, i], [low, high], color=SOFT, lw=1.2, zorder=3)
        ax.text(i, high + 1, f"{100 * k / n:.1f}%", ha="center", fontweight="bold" if i == 4 else "normal")
        ax.text(i, -8.4, f"{k} of\n{n:,}", ha="center", va="top", fontsize=11, color=SOFT)
    ax.set_xticks(range(5), NAMES, fontsize=11)
    ax.set_ylim(0, 48)
    ax.set_title(title, loc="left", fontsize=14, fontweight="bold", pad=24)
    ax.text(0, 1.03, note, transform=ax.transAxes, fontsize=11.5, color=SOFT)
    ax.grid(axis="y", color="#e6e8eb", zorder=0)
    ax.tick_params(length=0)
    for side in ("top", "right", "left"):
        ax.spines[side].set_visible(False)
for ax in axes[:, 0]:
    ax.set_ylabel("IDs that zigzag")
    ax.set_yticks([0, 10, 20, 30, 40], ["0", "10%", "20%", "30%", "40%"])
figure.suptitle("IDs that should be random and are not", x=0.012, ha="left", fontsize=18, fontweight="bold")
figure.text(0.012, 0.012, "A random ID does this 0.23% of the time. Thin lines: 95% intervals. The date is when the file or the "
            "program first appeared.", fontsize=11, color=SOFT)
figure.subplots_adjust(left=0.052, right=0.995, top=0.87, bottom=0.13, wspace=0.06, hspace=0.62)
figure.savefig("figure.png", dpi=150)
