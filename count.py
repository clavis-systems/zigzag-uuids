"""Every number in the README, counted again from the files in data/.   python count.py"""
import csv
import math
import os
from collections import Counter, defaultdict

from zigzag import THRESHOLD, background

HERE = os.path.dirname(os.path.abspath(__file__))
CHATGPT = "2022-12"  # ChatGPT came out on 30 November 2022: "before" means up to November 2022


def load(name):
    with open(os.path.join(HERE, "data", name + ".csv"), encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


def interval(k, n, z=1.96):
    """95% Wilson interval, in percent."""
    p, d = k / n, 1 + z * z / n
    middle, half = (p + z * z / 2 / n) / d, z * math.sqrt(p * (1 - p) / n + z * z / 4 / n / n) / d
    return 100 * max(0, middle - half), 100 * min(1, middle + half)


def share(rows, threshold=THRESHOLD):
    """Zigzags among the UUIDs that are not placeholders."""
    real = [r for r in rows if r["placeholder"] == "0"]
    k, n = sum(int(r["changes"]) >= threshold for r in real), len(real)
    if not n:
        return 0, 0, "-"
    low, high = interval(k, n)
    return k, n, f"{k:4} of {n:5} = {100 * k / n:5.2f}% ({low:.1f} to {high:.1f}), placeholders {len(rows) - n}"


def period(month):
    if not month:
        return "no date"
    return "up to Nov 2022" if month < CHATGPT else "Dec 2022 - 2023" if month < "2024" else month[:4]


def by_period(rows):
    groups = defaultdict(list)
    for r in rows:
        groups[period(r["month"])].append(r)
        if r["month"] >= "2026":
            groups["2026 Jan-Jun" if r["month"] < "2026-07" else "2026 Jul-Dec"].append(r)
        if "2025" <= r["month"] < "2026":
            groups["2025 Jan-Jun" if r["month"] < "2025-07" else "2025 Jul-Dec"].append(r)
    order = ["up to Nov 2022", "Dec 2022 - 2023", "2024", "2025", "2025 Jan-Jun", "2025 Jul-Dec", "2026", "2026 Jan-Jun",
             "2026 Jul-Dec", "no date"]
    for name in order:
        if groups[name]:
            print(f"  {name:16} {share(groups[name])[2]}")


def fisher(a, n, b, m):
    """One-sided Fisher exact test: chance of a or more out of n if the two groups are the same."""
    k = a + b
    return sum(math.comb(n, i) * math.comb(m, k - i) for i in range(a, min(n, k) + 1)) / math.comb(n + m, k)


def compare(title, first, second):
    (a, n, x), (b, m, y) = share(first), share(second)
    print(f"  {title}\n    yes {x}\n    no  {y}\n    difference {100 * (a / n - b / m):.1f} points, p = {fisher(a, n, b, m):.1e}")


if __name__ == "__main__":
    chance = background()
    print(f"A random version 4 UUID: 23 or more changes {100 * sum(chance[23:]):.4f}%")

    real = [r for r in load("github_issues_v4") if r["placeholder"] == "0"]
    for name, rows in (("up to Nov 2022", [r for r in real if r["month"] < CHATGPT]), ("all", real)):
        n = sum(int(r["n"]) for r in rows)
        k = sum(int(r["n"]) for r in rows if int(r["changes"]) >= THRESHOLD)
        print(f"  measured on UUIDs pasted in GitHub issues, {name}: {k} of {n} = {100 * k / n:.4f}%")

    inno = load("inno_github")
    print("\nInno Setup scripts on GitHub, one per owner:", len(inno))
    by_period(inno)
    same = Counter(r["key"] for r in inno if r["placeholder"] == "1").most_common(1)[0]
    print(f"  the most common placeholder is in {same[1]} scripts")
    zig = Counter(r["key"] for r in inno if r["placeholder"] == "0" and int(r["changes"]) >= THRESHOLD)
    print(f"  zigzags {sum(zig.values())}, different ones {len(zig)}")

    new = [r for r in inno if r["line_signed_by"]]
    print("\nWho signed the commit that wrote the ID line (2026 lines only):", len(new))
    signed, plain = [r for r in new if r["line_signed_by"] != "none"], [r for r in new if r["line_signed_by"] == "none"]
    compare("signed by an AI assistant?", signed, plain)
    once = list({r["key"]: r for r in new if r["ladder"] == "0"}.values())
    compare("the same, each ID once and without ladders", [r for r in once if r["line_signed_by"] != "none"],
            [r for r in once if r["line_signed_by"] == "none"])
    for column in ("line_signed_by", "model_in_signature"):
        for name, _ in Counter(r[column] for r in new if r[column] not in ("", "none")).most_common(4):
            print(f"    {name:12} {share([r for r in new if r[column] == name])[2]}")
    traced = [r for r in inno if r["other_ai_traces"] and r["month"] >= "2026"]
    zz = [r for r in traced if r["placeholder"] == "0"]
    a = [r for r in zz if int(r["changes"]) >= THRESHOLD]
    b = [r for r in zz if int(r["changes"]) < THRESHOLD]
    ka, kb = (sum(r["other_ai_traces"] == "1" for r in g) for g in (a, b))
    print(f"  other AI traces in the project: zigzag {ka} of {len(a)} = {100 * ka / len(a):.1f}%, "
          f"other {kb} of {len(b)} = {100 * kb / len(b):.1f}%, p = {fisher(ka, len(a), kb, len(b)):.1e}")

    wix = load("wix_github")
    print("\nWiX installers on GitHub, one per owner:", len(wix))
    by_period(wix)
    mine = load("minecraft_github")
    print("\nMinecraft Bedrock add-ons on GitHub, one per owner:", len(mine))
    by_period(mine)

    julia = load("julia")
    print("\nJulia packages, the whole registry:", len(julia))
    by_period(julia)
    print(" only the UUIDs in version 4 form")
    by_period([r for r in julia if r["v4"] == "1"])

    firefox = load("firefox")
    print("\nFirefox extensions in the store, the ones whose ID is a UUID:", len(firefox))
    print(" only the UUIDs in version 4 form")
    by_period([r for r in firefox if r["v4"] == "1"])
    print(" the same, one ID per author in each period, chosen at random")
    by_period([r for r in firefox if r["one_per_author"] == "1"])
    print(" the others")
    by_period([r for r in firefox if r["v4"] == "0"])

    winget = load("winget")
    for kind, name in (("inno", "Inno Setup installers"), ("other", "other installers"), ("msi_upgrade", "MSI upgrade codes")):
        rows = [r for r in winget if r["kind"] == kind]
        print(f"\nwinget, {name}, one per program:", len(rows))
        by_period(rows)

    print("\nLooked at after seeing the data: scripts from GitHub with 19 or more changes "
          f"(by chance {100 * sum(chance[19:]):.1f}%)")
    print("  up to Nov 2022", share([r for r in inno if r["month"] < CHATGPT], 19)[2])
    print("  2026          ", share([r for r in inno if r["month"] >= "2026"], 19)[2])

    print("\nModels asked for the installers of 20 invented apps, with a unique AppId")
    models = defaultdict(list)
    for r in load("models"):
        models[r["settings"], r["maker"], r["model"]].append(r)
    for (settings, maker, model), rows in sorted(models.items(), reverse=True):
        got = [r for r in rows if r["uuid"]]
        k, n, _ = share(got)
        times = Counter(r["uuid"] for r in got if r["placeholder"] == "0")
        print(f"  {settings:16} {maker:10} {model:24} UUIDs {len(got):2}, placeholders {len(got) - n:2}, zigzags {k:2} of {n:2}, "
              f"same ID as another app {sum(v for v in times.values() if v > 1):2}")
