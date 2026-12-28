"""Check README.md entries: format, duplicate names, and links that are gone.

usage: python scripts/check_list.py [--base REF]

Every entry's format is checked. With --base, the links on README lines added
since REF are fetched too. Only a 404 or 410 fails, because many sites block
automated requests; any other problem prints a warning. Standard library only.
"""
import argparse
import re
import subprocess
import sys
import urllib.error
import urllib.request
from concurrent.futures import ThreadPoolExecutor

LINK = r"\[([^\]]+)\]\(https://[^\s)]+\)"
ROW_NAME = re.compile(rf"{LINK}( ✅)?")
BULLET = re.compile(rf"- \*\*{LINK}\*\*( ✅)? — \S.*")
URL = re.compile(r"https?://[^\s)>\"]+")


def cells(line):
    """Split a table row on pipes that are not escaped."""
    return [c.strip() for c in re.split(r"(?<!\\)\|", line.strip())[1:-1]]


def check_format(text):
    errors, seen, columns, section = [], {}, None, ""
    for number, line in enumerate(text.splitlines(), 1):
        if line.startswith("#"):
            section = line
        name = None
        if line.startswith("|"):
            row = cells(line)
            if columns is None:
                columns = len(row)
                continue
            if all(re.fullmatch(r":?-+:?", c) for c in row):
                continue
            match = ROW_NAME.fullmatch(row[0]) if row else None
            if not match:
                errors.append(f"line {number}: the first column must be [name](https://link)")
            elif len(row) != columns:
                errors.append(f"line {number}: expected {columns} columns, found {len(row)}")
            elif not all(row):
                errors.append(f"line {number}: a column is empty")
            else:
                name = match[1]
        else:
            columns = None
            if line.startswith("- **["):
                match = BULLET.fullmatch(line)
                if match:
                    name = match[1]
                else:
                    errors.append(f"line {number}: use - **[Title](https://link)** — Author")
        if name:
            key = (section, name.lower())
            if key in seen:
                errors.append(f"line {number}: {name} is already on line {seen[key]}")
            seen.setdefault(key, number)
    return errors


def added_urls(base):
    diff = subprocess.run(
        ["git", "diff", "--unified=0", f"{base}...HEAD", "--", "README.md"],
        check=True, capture_output=True, encoding="utf-8",
    ).stdout
    added = [l[1:] for l in diff.splitlines() if l.startswith("+") and not l.startswith("+++")]
    return sorted({u.rstrip(".,;*`") for l in added for u in URL.findall(l)})


def fetch(url):
    """Return (url, HTTP status or a short reason)."""
    request = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0 (link check)"})
    try:
        with urllib.request.urlopen(request, timeout=15) as response:
            return url, response.status
    except urllib.error.HTTPError as error:
        return url, error.code
    except Exception as error:
        return url, type(error).__name__


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--base", help="also check links added since this git ref")
    args = parser.parse_args()
    sys.stdout.reconfigure(encoding="utf-8")

    with open("README.md", encoding="utf-8") as readme:
        errors = check_format(readme.read())
    if args.base:
        with ThreadPoolExecutor(8) as pool:
            for url, status in pool.map(fetch, added_urls(args.base)):
                if status in (404, 410):
                    errors.append(f"{url} returned {status}")
                elif status != 200:
                    print(f"warning: could not confirm {url} ({status}); check it by hand")
    for error in errors:
        print(f"error: {error}")
    print("README check failed" if errors else "README check passed")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
