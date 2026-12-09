"""Write my public GitHub repositories into the On GitHub section of index.html.

GitHub lists every public repository of a user:
    https://api.github.com/users/<username>/repos
This script downloads that list, skips forks and the names in EXCLUDE, and
rewrites the part of index.html between <!-- REPOS:START --> and <!-- REPOS:END -->,
newest push first.

Run it yourself with:
    python3 scripts/repos.py kerthmfy index.html
On GitHub, .github/workflows/repos.yml runs it every day.
"""

import html
import json
import os
import re
import sys
import urllib.request

# The coloured dot next to each language, as GitHub shows it.
COLOURS = {
    "Objective-C": "#438eff",
    "Python": "#3572a5",
    "Kotlin": "#a97bff",
    "Shell": "#89e051",
    "Logos": "#8a8f98",
    "HTML": "#e34c26",
    "Java": "#b07219",
    "Swift": "#f05138",
    "JavaScript": "#f1e05a",
}
DEFAULT_COLOUR = "#8a8f98"

# Repositories that stay off the site, by name. Add a name here to hide a repo.
EXCLUDE = {"kerthmfy", "thegoat", "geedeportfolio", "portfolio_"}


def fetch_repos(user):
    """All repositories GitHub lists for this user, newest push first."""
    headers = {"Accept": "application/vnd.github+json", "User-Agent": "personal website repo list"}
    token = os.environ.get("GITHUB_TOKEN")
    if token:
        headers["Authorization"] = f"Bearer {token}"
    repos, page = [], 1
    while True:
        url = f"https://api.github.com/users/{user}/repos?type=owner&sort=pushed&per_page=100&page={page}"
        with urllib.request.urlopen(urllib.request.Request(url, headers=headers), timeout=30) as response:
            batch = json.load(response)
        repos.extend(batch)
        if len(batch) < 100:
            return repos
        page += 1


def row(repo):
    """One row of the iOS 6 table: name, description, language."""
    description = html.escape(repo["description"] or "")
    small = f"<small>{description}</small>" if description else ""
    language = ""
    if repo["language"]:
        colour = COLOURS.get(repo["language"], DEFAULT_COLOUR)
        language = f'<em><i style="--c:{colour}"></i>{html.escape(repo["language"])}</em>'
    return (
        f'      <li><a href="{html.escape(repo["html_url"])}" target="_blank" rel="noopener noreferrer">'
        f'<span class="src-t"><b>{html.escape(repo["name"])}</b>{small}{language}</span>'
        f'<i class="chev" aria-hidden="true">›</i></a></li>'
    )


def main():
    user, page_path = sys.argv[1], sys.argv[2]

    try:
        repos = fetch_repos(user)
    except Exception as error:  # network trouble, GitHub down, etc.
        # "::warning::" shows up as a yellow note in the GitHub Actions log.
        print(f"::warning::Could not read GitHub ({error}). Keeping the old list.")
        return

    repos = [r for r in repos if not r["fork"] and not r["private"] and r["name"] not in EXCLUDE]
    if not repos:
        print("::warning::GitHub returned no public repositories. Keeping the old list.")
        return

    rows = "\n".join(row(r) for r in repos)
    block = f'    <h3 class="src-h">Newest first</h3>\n    <ul class="src">\n{rows}\n    </ul>'

    with open(page_path, encoding="utf-8") as f:
        page = f.read()
    new_page, count = re.subn(
        r"(<!-- REPOS:START -->).*?(<!-- REPOS:END -->)",
        lambda m: m.group(1) + "\n" + block + "\n    " + m.group(2),
        page,
        flags=re.S,
    )
    if count != 1:
        print("index.html needs one <!-- REPOS:START --> and one <!-- REPOS:END --> pair.")
        sys.exit(1)

    with open(page_path, "w", encoding="utf-8") as f:
        f.write(new_page)
    print(f"Listed {len(repos)} repositories in {page_path}.")


if __name__ == "__main__":
    main()
