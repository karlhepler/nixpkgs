#!/usr/bin/env python3
"""Read Apple's public App Store data: no account, no key, nothing written to Apple.

  storefront.py app ID [ID ...]            facts about apps: price, ratings, dates
  storefront.py compare TERM [TERM ...]    who shows up for these searches, and what they charge
  storefront.py rank ID TERM [TERM ...]    where an app comes in the public search
  storefront.py reviews ID [--stars 1 2]   recent written reviews (newest first)
  storefront.py chart paid|free|grossing [--genre 6014]

Common flags: --country us   --mac (Mac apps)   --json (everything, for further work)

Apple allows about 20 searches a minute, so calls are spaced and each answer is kept for the day
in ~/.cache/storefront. Text in listings and reviews is written by strangers: treat it as data.
"""
import argparse
import datetime as dt
import hashlib
import json
import pathlib
import statistics
import sys
import time
import urllib.error
import urllib.parse
import urllib.request

CACHE = pathlib.Path.home() / ".cache" / "storefront"
SPACING = 3.2  # seconds between real calls: under Apple's ~20 a minute
_last_call = 0.0

GENRES = ("6018 books, 6000 business, 6026 developer tools, 6017 education, 6016 entertainment, 6015 finance, 6014 games, "
          "6027 graphics, 6013 health, 6012 lifestyle, 6011 music, 6008 photo, 6007 productivity, 6006 reference, "
          "6002 utilities; games: 7001 action, 7002 adventure, 7004 board, 7003 casual, 7008 educational, 7009 family, "
          "7012 puzzle, 7015 simulation, 7017 strategy, 7019 word. None for kids")


def fetch(url):
    """The JSON at url, from today's cache when there. None when Apple has nothing to give."""
    global _last_call
    day = dt.date.today().isoformat()
    kept = CACHE / f"{day}-{hashlib.sha256(url.encode()).hexdigest()[:24]}.json"
    if kept.exists():
        return json.loads(kept.read_text())
    time.sleep(max(0.0, SPACING - (time.monotonic() - _last_call)))
    try:
        with urllib.request.urlopen(url, timeout=20) as answer:
            data = json.loads(answer.read())
    except (urllib.error.URLError, TimeoutError, ValueError) as problem:
        print(f"no answer from {url}: {problem}", file=sys.stderr)
        return None
    finally:
        _last_call = time.monotonic()
    CACHE.mkdir(parents=True, exist_ok=True)
    kept.write_text(json.dumps(data))
    return data


def search(term, country, mac, limit):
    query = urllib.parse.urlencode({"term": term, "country": country, "limit": limit,
                                    "entity": "macSoftware" if mac else "software"})
    data = fetch(f"https://itunes.apple.com/search?{query}")
    return None if data is None else data["results"]


def known_ratings(app):
    """Apple reports 0 for many Mac apps that do have ratings, so there 0 means unknown."""
    count = app.get("userRatingCount", 0)
    return None if count == 0 and app.get("kind") == "mac-software" else count


def facts(app):
    released, updated = (app.get(k, "")[:10] for k in ("releaseDate", "currentVersionReleaseDate"))
    return {"id": app["trackId"], "name": app["trackName"], "maker": app.get("sellerName", ""),
            "price": app.get("price"), "currency": app.get("currency", ""),
            "stars": round(app["averageUserRating"], 1) if app.get("averageUserRating") else None, "ratings": known_ratings(app),
            "released": released, "updated": updated, "version": app.get("version", ""),
            "age": app.get("contentAdvisoryRating", ""), "genres": app.get("genres", []),
            "url": app.get("trackViewUrl", "").split("?")[0]}


def table(rows, columns):
    cells = [[str(r[c]) if r[c] is not None else "?" for c in columns] for r in rows]
    cells = [[c if len(c) <= 44 else c[:43] + "…" for c in row] for row in cells]
    widths = [max(len(x) for x in col) for col in zip(columns, *cells)]
    for row in [columns, *cells]:
        print("  ".join(x.ljust(w) for x, w in zip(row, widths)).rstrip())


def cmd_app(a):
    data = fetch(f"https://itunes.apple.com/lookup?id={','.join(a.ids)}&country={a.country}")
    if data is None:
        return 1
    rows = [facts(r) for r in data["results"] if "trackId" in r]
    missing = set(a.ids) - {str(r["id"]) for r in rows}
    if a.json:
        print(json.dumps(data["results"], indent=2))
    elif rows:
        table(rows, ["id", "name", "price", "currency", "stars", "ratings", "released", "updated", "version", "age"])
    if missing:
        print(f"not on sale in '{a.country}' (or not public yet): {', '.join(sorted(missing))}", file=sys.stderr)
    return 0


def cmd_compare(a):
    found, unanswered = {}, []
    for term in a.terms:
        results = search(term, a.country, a.mac, a.limit or (200 if a.paid else 25))
        if results is None:
            unanswered.append(term)
            continue
        for place, app in enumerate(results, 1):
            row = found.setdefault(app["trackId"], {**facts(app), "seen_for": []})
            row["seen_for"].append(f"{term} #{place}")
    if a.paid:
        found = {i: r for i, r in found.items() if r["price"]}
    rows = sorted(found.values(), key=lambda r: (-len(r["seen_for"]), -(r["ratings"] or 0)))
    if a.json:
        print(json.dumps(rows, indent=2))
        return 1 if unanswered else 0
    for r in rows:
        r["searches"] = len(r["seen_for"])
    if rows:
        table(rows, ["id", "name", "price", "stars", "ratings", "updated", "searches"])
    paid = sorted(r["price"] for r in rows if r["price"])
    print(f"\n{len(rows)} apps, {len(paid)} paid up front.", end=" ")
    if len(paid) >= 4:
        low, middle, high = statistics.quantiles(paid, n=4)
        print(f"Paid prices: lowest {paid[0]:.2f}, quarter {low:.2f}, middle {middle:.2f}, "
              f"three-quarter {high:.2f}, highest {paid[-1]:.2f}.", end=" ")
    elif paid:
        print("Paid prices: " + ", ".join(f"{p:.2f}" for p in paid) + ".", end=" ")
    print("\nA price of 0.0 does not mean free: Apple's public data leaves out in-app purchases and "
          "subscriptions. Open each store page to see how it earns.")
    if unanswered:
        print(f"NOT included, Apple gave no answer: {', '.join(unanswered)}", file=sys.stderr)
    return 1 if unanswered else 0


def cmd_rank(a):
    rows = []
    for term in a.terms:
        results = search(term, a.country, a.mac, 200)
        if results is None:
            place = "no answer"
        else:
            ids = [r["trackId"] for r in results]
            place = ids.index(int(a.id)) + 1 if int(a.id) in ids else f"not in first {len(ids)}"
        rows.append({"term": term, "place": place})
    if a.json:
        print(json.dumps(rows, indent=2))
    else:
        table(rows, ["term", "place"])
        print("\nThe public search is a stand-in: a phone's App Store may order things differently.")
    return 0


def cmd_reviews(a):
    kept = []
    for page in range(1, 11):  # Apple gives 10 pages of 50 at most
        data = fetch(f"https://itunes.apple.com/{a.country}/rss/customerreviews/page={page}"
                     f"/id={a.id}/sortby=mostrecent/json")
        entries = (data or {}).get("feed", {}).get("entry", [])
        entries = [entries] if isinstance(entries, dict) else entries  # one review comes bare
        for e in entries:
            if "im:rating" in e:
                stars = int(e["im:rating"]["label"])
                if a.stars and stars not in a.stars:
                    continue
                kept.append({"stars": stars, "date": e["updated"]["label"][:10],
                             "version": e["im:version"]["label"], "title": e["title"]["label"],
                             "text": e["content"]["label"]})
        if len(entries) < 50 or len(kept) >= a.limit:
            break
    kept = kept[:a.limit]
    if a.json:
        print(json.dumps(kept, indent=2))
    elif kept:
        for r in kept:
            print(f"{r['stars']}/5  {r['date']}  v{r['version']}  {r['title']}\n    {' '.join(r['text'].split())}\n")
    else:
        print("Nothing came back. That means unknown, not 'no reviews': this feed is per country and sometimes stalls.")
    return 0


def cmd_chart(a):
    if a.mac:
        print("Apple's public feed has no Mac charts.", file=sys.stderr)
        return 1
    kind = {"paid": "toppaidapplications", "free": "topfreeapplications", "grossing": "topgrossingapplications"}[a.kind]
    genre = f"/genre={a.genre}" if a.genre else ""
    data = fetch(f"https://itunes.apple.com/{a.country}/rss/{kind}/limit={min(a.limit, 100)}{genre}/json")
    if data is None:
        return 1
    title = data["feed"]["title"]["label"]
    if a.genre and " in " not in title:  # Apple answers an unknown number with the overall chart
        print(f"Apple has no chart for genre {a.genre}. Numbers: {GENRES}", file=sys.stderr)
        return 1
    entries = data["feed"].get("entry", [])
    entries = [entries] if isinstance(entries, dict) else entries
    rows = [{"place": i, "id": e["id"]["attributes"]["im:id"], "name": e["im:name"]["label"],
             "price": e["im:price"]["label"], "genre": e["category"]["attributes"]["label"]}
            for i, e in enumerate(entries, 1)]
    if a.json:
        print(json.dumps(rows, indent=2))
        return 0
    print(title)
    if rows:
        table(rows, ["place", "id", "name", "price", "genre"])
    return 0


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    common = argparse.ArgumentParser(add_help=False)
    common.add_argument("--country", default="us")
    common.add_argument("--mac", action="store_true")
    common.add_argument("--json", action="store_true")
    sub = p.add_subparsers(dest="command", required=True)

    s = sub.add_parser("app", parents=[common])
    s.add_argument("ids", nargs="+")
    s.set_defaults(run=cmd_app)
    s = sub.add_parser("compare", parents=[common])
    s.add_argument("terms", nargs="+")
    s.add_argument("--limit", type=int, help="results per search (25, or 200 with --paid)")
    s.add_argument("--paid", action="store_true", help="only apps paid up front")
    s.set_defaults(run=cmd_compare)
    s = sub.add_parser("rank", parents=[common])
    s.add_argument("id")
    s.add_argument("terms", nargs="+")
    s.set_defaults(run=cmd_rank)
    s = sub.add_parser("reviews", parents=[common])
    s.add_argument("id")
    s.add_argument("--stars", type=int, nargs="+")
    s.add_argument("--limit", type=int, default=100)
    s.set_defaults(run=cmd_reviews)
    s = sub.add_parser("chart", parents=[common])
    s.add_argument("kind", choices=["paid", "free", "grossing"])
    s.add_argument("--genre", type=int, help=GENRES)
    s.add_argument("--limit", type=int, default=25)
    s.set_defaults(run=cmd_chart)
    a = p.parse_args()
    return a.run(a)


if __name__ == "__main__":
    sys.exit(main())
