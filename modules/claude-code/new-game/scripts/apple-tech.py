"""What Apple has today, asked of Apple's own pages: never go by memory for this.

  apple-tech.py status realitykit spritekit swiftui/canvas …   is it current, since which iOS and macOS, or has Apple ended it?
  apple-tech.py sessions game realitykit touch [--year 2026]   the latest WWDC's sessions about any of these

A name for `status` is the end of its address at developer.apple.com/documentation/. "Current" means only that Apple hasn't ended it: whether it still
gains anything new shows in `sessions`."""
import argparse, datetime, html, json, re, sys, urllib.error, urllib.request

APPLE = "https://developer.apple.com"


def get(address):
    try:
        with urllib.request.urlopen(urllib.request.Request(APPLE + address, headers={"User-Agent": "curl/8"}), timeout=20) as answer:
            return answer.read().decode("utf-8", "replace")
    except urllib.error.HTTPError as error:
        return "" if error.code == 404 else sys.exit(f"{APPLE}{address}: {error}")
    except OSError as error:
        sys.exit(f"{APPLE}{address}: {error}")


def status(names):
    for name in names:
        page = get(f"/documentation/{name.lower()}.md")
        facts = re.match(r"\s*<!--\s*(\{.*?\})\s*-->", page, re.S)
        where = json.loads(facts[1]).get("availability", []) if facts else []
        kept = [w for w in where if w.startswith(("iOS:", "macOS:"))]
        if not kept: print(f"{name}: Apple's page gives no versions; look at {APPLE}/documentation/{name.lower()}"); continue
        ended = [w for w in kept if not w.rstrip().endswith("-")]
        print(f"{name}: {'ENDED BY APPLE' if ended else 'current'} · {' · '.join(w.replace(' -', '+') if w.rstrip().endswith('-') else w for w in kept)} · {APPLE}/documentation/{name.lower()}")


def sessions(words, year):
    page = get(f"/videos/wwdc{year}/")
    if not page: sys.exit(f"No WWDC {year} page yet: try --year {year - 1}")
    cards = re.findall(rf'<a[^>]+href="(/videos/play/wwdc{year}/\d+/)"[^>]*>(.*?)</a>', page, re.S)
    if not cards: sys.exit(f"Apple's page has changed: read {APPLE}/videos/wwdc{year}/ yourself")
    hits = {}
    for link, card in cards:
        title = re.search(r'class="vc-card__title">(.*?)</', card, re.S)
        about = " ".join(re.findall(r'data-filter-(?:title-en|keywords|topics|description-en)="([^"]*)"', card))
        if title and any(re.search(rf"\b{re.escape(word)}", about, re.I) for word in words): hits[link] = html.unescape(title[1].strip())
    for link, title in sorted(hits.items(), key=lambda hit: hit[1]): print(f"{title} · {APPLE}{link}")
    print(f"({len(hits)} of {len(dict(cards))} sessions of WWDC {year})")


def main():
    ask = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ask.add_argument("what", choices=["status", "sessions"])
    ask.add_argument("words", nargs="+")
    today = datetime.date.today()
    ask.add_argument("--year", type=int, default=today.year if today.month >= 7 else today.year - 1, help="WWDC is in June")
    asked = ask.parse_args()
    status(asked.words) if asked.what == "status" else sessions(asked.words, asked.year)


main()
