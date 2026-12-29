"""Collect again the three tables that anyone can download, and print the zigzags by period.

    python collect.py julia      the General registry of Julia packages
    python collect.py winget     the index of winget, the Windows package manager
    python collect.py firefox    the extensions in the Firefox store (it asks slowly: from 15 minutes to an hour)

The date of a Julia or winget package is the first "New package" pull request with its name. Up to September 2025 I read it from the public
GitHub events that ClickHouse keeps at play.clickhouse.com. After that the archive has no titles, so I ask GitHub search,
which needs the GitHub command line program (gh) signed in. Julia takes about a minute and winget some minutes.
The Firefox store gives the date of each extension itself.
The numbers move a little from data/, because the registries grow every day and I had filled more of the missing dates."""
import datetime
import io
import json
import os
import random
import re
import sqlite3
import subprocess
import sys
import tempfile
import time
import urllib.request
import zipfile
from collections import Counter, defaultdict

from count import by_period, period
from zigzag import THRESHOLD, UUID, changes, is_placeholder

EVENTS = """SELECT extract(title, '(?i)^new package:? *([^ ]+)') AS name, min(created_at) FROM github_events
WHERE repo_name = '{}' AND event_type = 'PullRequestEvent' AND title ILIKE 'new package%' GROUP BY name FORMAT TSV"""
SEARCH = """query($q: String!, $c: String) { search(query: $q, type: ISSUE, first: 100, after: $c) {
issueCount pageInfo { hasNextPage endCursor } nodes { ... on PullRequest { title createdAt } } } }"""


def download(url, data=None):
    with urllib.request.urlopen(urllib.request.Request(url, data=data), timeout=300) as answer:
        return answer.read()


def search(repository, first, last):
    """Titles and months of the "New package" pull requests. GitHub gives at most 1,000 results, so I split the days."""
    question, cursor = f'repo:{repository} is:pr "New package" in:title created:{first}..{last}', None
    while True:
        body = json.dumps({"query": SEARCH, "variables": {"q": question, "c": cursor}})
        for wait in (5, 20, 60, None):
            answer = subprocess.run(["gh", "api", "graphql", "--input", "-"], input=body, capture_output=True, text=True,
                                    encoding="utf-8")
            if answer.returncode == 0:
                break
            if wait is None:
                sys.exit("GitHub search does not answer: " + answer.stderr[:200])
            time.sleep(wait)
        page = json.loads(answer.stdout)["data"]["search"]
        if page["issueCount"] > 1000 and first < last:
            middle = first + (last - first) // 2
            yield from search(repository, first, middle)
            yield from search(repository, middle + datetime.timedelta(1), last)
            return
        for node in page["nodes"]:
            yield node["title"], node["createdAt"][:7]
        if not page["pageInfo"]["hasNextPage"]:
            return
        cursor = page["pageInfo"]["endCursor"]


def dates(repository):
    text = download("https://play.clickhouse.com/?user=play", EVENTS.format(repository).encode()).decode()
    out = {}
    for line in text.splitlines():
        name, day = line.split("\t")
        out[name.lower()] = min(out.get(name.lower(), "9"), day[:7])
    for title, month in search(repository, datetime.date(2025, 10, 1), datetime.date.today()):
        name = re.match(r"\W*new package:? *(\S+)", title, re.I)
        if name:
            out[name[1].lower()] = min(out.get(name[1].lower(), "9"), month)
    return out


def row(uuid, month):
    return {"month": month, "changes": changes(uuid), "placeholder": str(int(is_placeholder(uuid)))}


def julia():
    text = download("https://raw.githubusercontent.com/JuliaRegistries/General/master/Registry.toml").decode()
    when = dates("JuliaRegistries/General")
    rows = [row(u, when.get(n.lower(), "")) for u, n in re.findall(r'^([0-9a-f-]{36}) = \{ name = "([^"]+)"', text, re.M)]
    print("Julia packages:", len(rows))
    by_period(rows)


def winget():
    package = zipfile.ZipFile(io.BytesIO(download("https://cdn.winget.microsoft.com/cache/source.msix")))
    when = dates("microsoft/winget-pkgs")
    with tempfile.TemporaryDirectory() as folder:
        path = package.extract("Public/index.db", folder)
        base = sqlite3.connect(path)
        found = defaultdict(set)
        for name, code in base.execute(
                "SELECT DISTINCT ids.id, p.productcode FROM productcodes_map x JOIN manifest m ON m.rowid = x.manifest "
                "JOIN ids ON ids.rowid = m.id JOIN productcodes p ON p.rowid = x.productcode"):
            uuid = UUID.search(code)
            if uuid:
                found["Inno Setup" if code.lower().endswith("_is1") else "other", name].add(uuid[0].upper())
        base.close()
    for kind in ("Inno Setup", "other"):
        rows = [row(min(u), when.get(n.lower(), "")) for (k, n), u in found.items() if k == kind]
        print(f"winget, {kind} installers, one per program:", len(rows))
        by_period(rows)


STORE = "https://addons.mozilla.org/api/v5/addons/"


def ask_store(path):
    for wait in (10, 30, 60, None):
        try:
            return json.loads(download(STORE + path))
        except OSError as error:
            if wait is None:
                sys.exit(f"The Firefox store does not answer: {error}")
            time.sleep(wait)


def firefox():
    """The store shows at most 30,000 results for a question, so I ask for every category and then put them together.
    One category has a few more than 30,000, so some hundreds of extensions are missing."""
    found = {}
    questions = [""] + ["&category=" + c["slug"] for c in ask_store("categories/") if c["type"] == "extension"]
    for question in dict.fromkeys(questions):
        page = pages = 1
        while page <= pages:
            answer = ask_store(f"search/?app=firefox&type=extension&page_size=50&sort=created&page={page}{question}")
            for x in answer["results"]:
                found[x["id"]] = (x["guid"], x["created"][:7], min((a["id"] for a in x["authors"]), default=-x["id"]))
            pages = min(answer["page_count"], 600)
            page += 1
            time.sleep(0.1)
    rows, authors, writers = [], defaultdict(list), Counter()
    for code, month, author in found.values():
        uuid = UUID.fullmatch(code.strip("{}"))
        if uuid and uuid[0][14] == "4" and uuid[0][19] in "89ABab":
            rows.append(row(uuid[0], month))
            if rows[-1]["placeholder"] == "0":
                authors[author, period(month)].append(rows[-1])
                if month >= "2026" and int(rows[-1]["changes"]) >= THRESHOLD:
                    writers[author] += 1
    print(f"Firefox extensions: {len(found)}, with a version 4 UUID: {len(rows)}")
    by_period(rows)
    print(" one ID for each author in each period, chosen at random")
    by_period([random.choice(group) for group in authors.values()])
    print(f"  up to November 2022: all extensions {sum(month < '2022-12' for _, month, _ in found.values())}")
    print(f"  in 2026: all extensions {sum(month >= '2026' for _, month, _ in found.values())}, authors with a zigzag {len(writers)}, "
          f"the most for one author {max(writers.values(), default=0)}")


if __name__ == "__main__":
    {"julia": julia, "winget": winget, "firefox": firefox}.get(sys.argv[1] if len(sys.argv) > 1 else "", lambda: print(__doc__))()
