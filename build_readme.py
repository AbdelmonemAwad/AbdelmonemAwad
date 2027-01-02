"""Refresh the top picture and the "Recently merged" block in README.md.

The top picture is the usual banner, or the new year's for the days of NEW_YEAR.

Lists the newest merged pull requests this account wrote in public
repositories, leaving out housekeeping. Run by
.github/workflows/update-readme.yml on a schedule.
"""
import json
import os
import pathlib
import re
import urllib.error
import urllib.parse
import urllib.request
from datetime import datetime, timezone

AUTHOR = "AbdelmonemAwad"
COUNT = 4
# titles that describe upkeep rather than a finding
SKIP = ("docs:", "doc:", "chore:", "ci:", "build:", "style:", "test:", "bump ", "merge ")
# a pull request that changes only these is the repository's upkeep, whatever its title
UPKEEP = re.compile(r"\.github/|(SECURITY|CODE_OF_CONDUCT|CONTRIBUTING)\.md$|LICENSE|\.gitignore$")
# pages and pictures only: the work they describe is merged on its own, as "docs:" titles are skipped
DOCS = re.compile(r"\.md$|^docs/|\.(png|jpe?g|gif|svg)$")

README = pathlib.Path(__file__).parent / "README.md"
START, END = "<!-- merged starts -->", "<!-- merged ends -->"
TOP_START, TOP_END = "<!-- top starts -->", "<!-- top ends -->"

# shown from the first day on, gone on the second: the days the project's own READMEs show theirs
NEW_YEAR = ("2026-12-28", "2027-01-05")
# in a paragraph, so that the text under the picture keeps its distance
USUAL = """<p>
<picture>
  <source media="(min-width: 641px) and (prefers-color-scheme: dark)" srcset="assets/banner-dark.svg">
  <source media="(min-width: 641px) and (prefers-color-scheme: light)" srcset="assets/banner-light.svg">
  <source media="(prefers-color-scheme: dark)" srcset="assets/banner-narrow-dark.svg">
  <source media="(prefers-color-scheme: light)" srcset="assets/banner-narrow-light.svg">
  <img src="assets/banner-light.svg" alt="Abdelmonem Awad - Self-hosted tools for machines that run unattended. FreeBSD drivers, OPNsense plugins, Klipper, Odoo, Arabic &amp; RTL." width="100%">
</picture>
</p>"""
# the wide pictures first: a reader who chose one of GitHub's themes gets the first of that theme
GREETING = """<p>
<picture>
  <source media="(min-width: 641px) and (prefers-color-scheme: dark)" srcset="assets/new-year-dark.svg">
  <source media="(min-width: 641px) and (prefers-color-scheme: light)" srcset="assets/new-year-light.svg">
  <source media="(prefers-color-scheme: dark)" srcset="assets/new-year-narrow-dark.svg">
  <source media="(prefers-color-scheme: light)" srcset="assets/new-year-narrow-light.svg">
  <img src="assets/new-year-light.svg" alt="Abdelmonem Awad - Self-hosted tools for machines that run unattended. os-xgs-npu turns two, December 2024 to December 2026. Thank you to everyone who tested, reported and contributed. Happy New Year 2027." width="100%">
</picture>
</p>"""


def get(url):
    request = urllib.request.Request(url, headers={
        "Accept": "application/vnd.github+json",
        "User-Agent": "profile-readme-updater",
    })
    token = os.environ.get("GITHUB_TOKEN")
    if token:
        request.add_header("Authorization", f"Bearer {token}")
    with urllib.request.urlopen(request, timeout=30) as response:
        return json.load(response)


def housekeeping(row):
    files = [f["filename"] for f in get(f"{row['api']}/files?per_page=100")]
    if not files:
        return False
    if all(UPKEEP.match(name) for name in files):
        return True
    release = row["title"].lower().startswith("release")
    return not release and all(DOCS.search(name) for name in files)


def merged():
    # this repository's own pull requests are the page, not the work on it
    query = urllib.parse.quote(f"is:pr is:merged is:public author:{AUTHOR} -repo:{AUTHOR}/{AUTHOR}")
    found = get("https://api.github.com/search/issues"
                f"?q={query}&sort=updated&order=desc&per_page=50")
    rows = []
    for item in found.get("items", []):
        title = " ".join(item["title"].split())
        if title.lower().startswith(SKIP):
            continue
        rows.append({
            "title": title,
            "url": item["html_url"],
            "repo": item["repository_url"].rsplit("/", 1)[-1],
            "merged": item["pull_request"]["merged_at"],
            "api": item["pull_request"]["url"],
        })
    # the search orders by last update, which is not always the merge
    rows.sort(key=lambda row: row["merged"], reverse=True)
    # one change made in several repositories under one title is one line
    picked, seen, dropped = [], {}, set()
    for row in rows:
        key = row["title"].lower()
        if key in seen:
            seen[key]["more"] += 1
        elif key not in dropped and len(picked) < COUNT:
            if housekeeping(row):
                dropped.add(key)
            else:
                row["more"] = 0
                seen[key] = row
                picked.append(row)
    return picked


def escape(text):
    backslash = chr(92)
    for char in "[]":
        text = text.replace(char, backslash + char)
    return text.replace("<", "&lt;").replace(">", "&gt;")


def put(start, end, block):
    text = README.read_text(encoding="utf-8")
    updated = re.sub(re.escape(start) + r".*?" + re.escape(end), lambda _: f"{start}\n{block}\n{end}", text, flags=re.S)
    if updated == text:
        return False
    README.write_text(updated, encoding="utf-8", newline="\n")
    return True


def top(day=None):
    day = day or datetime.now(timezone.utc).strftime("%Y-%m-%d")
    return GREETING if NEW_YEAR[0] <= day < NEW_YEAR[1] else USUAL


def main():
    # before the search, so that a rate limit does not keep the greeting up
    print("top picture changed" if put(TOP_START, TOP_END, top()) else "top picture as it was")
    try:
        rows = merged()
    except urllib.error.HTTPError as error:
        # a rate limit should leave yesterday's list standing, not fail the run
        print(f"search unavailable ({error.code}), README left as it is")
        return
    if not rows:
        print("nothing found, README left as it is")
        return

    lines = []
    for row in rows:
        day = datetime.strptime(row["merged"][:10], "%Y-%m-%d").strftime("%d %b")
        where = f"**{row['repo']}**" + (f" and {row['more']} more" if row["more"] else "")
        lines.append(f"- [{escape(row['title'])}]({row['url']}) — {where}, {day}")

    if put(START, END, "\n".join(lines)):
        print(f"updated {len(lines)} entries")
    else:
        print("no change")


if __name__ == "__main__":
    main()
