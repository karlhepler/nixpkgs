#!/usr/bin/env python3
"""Score the marketing by arithmetic: what it brought in against what it cost, month by month.

  scorecard.py [FOLDER ...] [--hourly 40] [--json] [--today 2027-03-01]

FOLDER is an app's marketing folder (default: ./marketing). Give several to score all apps together.
Each holds three plain files (dates are YYYY-MM-DD; an empty cell means unknown, 0 means zero):

  numbers.csv  from,to,phase,impressions,page_views,sales,proceeds,hours,ratings_count,stars,site_visits,store_clicks,note
               phase is "baseline" (before the marketing began) or "live". proceeds = what the owner keeps.
  spend.csv    date,what,bet,most,billed,ends,renews
  bets.csv     id,opened,what,sure,expect_in,judge_on,closed,outcome,brought_in,how_known
               sure = the chance it works, 0 to 100, written when opened. outcome = worked, didnt, cant_tell.

Rules that keep it honest: the baseline is fixed; money brought in that nobody could trace counts as nothing;
a bet past its date and not judged is shown; nothing is left out for being embarrassing.
"""
import argparse
import calendar
import csv
import datetime as dt
import json
import pathlib
import sys
from collections import defaultdict
from dataclasses import dataclass, field

ENOUGH_BETS = 10    # judged bets needed in each half before calling the judgment better or worse
ENOUGH_MONTHS = 3   # whole months needed in each half before calling the profit better or worse
COIN = 0.25         # the forecast error of always saying "50%"


@dataclass
class App:
    name: str
    numbers: list = field(default_factory=list)
    spend: list = field(default_factory=list)
    bets: list = field(default_factory=list)


def rows(path, needed, problems):
    if not path.exists():
        problems.append(f"{path}: not there")
        return []
    with path.open(newline="") as f:
        reader = csv.DictReader(f)
        lacking = [c for c in needed if c not in (reader.fieldnames or [])]
        if lacking:
            problems.append(f"{path}: no column {', '.join(lacking)}")
            return []
        return [(f"{path}:{reader.line_num}", r) for r in reader]


def date(where, row, column, problems, needed=True):
    text = (row[column] or "").strip()
    if not text and not needed:
        return None
    try:
        return dt.date.fromisoformat(text)
    except ValueError:
        problems.append(f"{where}: {column} is '{text}', not a date like 2027-03-01")
        return None


def number(where, row, column, problems):
    text = (row[column] or "").strip().replace(",", "")
    if not text:
        return None
    try:
        return float(text)
    except ValueError:
        problems.append(f"{where}: {column} is '{text}', not a number")
        return None


def load(folder, problems):
    folder = pathlib.Path(folder)
    app = App(folder.resolve().parent.name if folder.name == "marketing" else folder.name)
    for where, r in rows(folder / "numbers.csv", ["from", "to", "phase", "proceeds", "hours"], problems):
        start, end = (date(where, r, c, problems) for c in ("from", "to"))
        phase = (r["phase"] or "").strip()
        if phase not in ("baseline", "live"):
            problems.append(f"{where}: phase is '{phase}', not baseline or live")
        elif start and end and end >= start:
            app.numbers.append({"from": start, "to": end, "phase": phase,
                                "proceeds": number(where, r, "proceeds", problems),
                                "hours": number(where, r, "hours", problems)})
        elif start and end:
            problems.append(f"{where}: ends before it starts")
    app.numbers.sort(key=lambda n: n["from"])
    for a, b in zip(app.numbers, app.numbers[1:]):
        if b["from"] <= a["to"]:
            problems.append(f"{folder}/numbers.csv: {a['from']} to {a['to']} overlaps {b['from']} to {b['to']}, so money would count twice")
    for where, r in rows(folder / "spend.csv", ["date", "bet", "billed"], problems):
        day, billed = date(where, r, "date", problems), number(where, r, "billed", problems)
        if day and billed is not None:
            app.spend.append({"date": day, "bet": (r["bet"] or "").strip(), "billed": billed})
    for where, r in rows(folder / "bets.csv", ["id", "opened", "sure", "expect_in", "judge_on", "closed", "outcome", "brought_in"], problems):
        outcome, sure = (r["outcome"] or "").strip(), number(where, r, "sure", problems)
        if outcome not in ("", "worked", "didnt", "cant_tell"):
            problems.append(f"{where}: outcome is '{outcome}', not worked, didnt or cant_tell")
            continue
        if sure is None or not 0 <= sure <= 100:
            problems.append(f"{where}: sure must be 0 to 100, written before the bet starts")
            continue
        closed = date(where, r, "closed", problems, needed=bool(outcome))
        app.bets.append({"id": r["id"].strip(), "what": r.get("what", ""), "sure": sure / 100, "outcome": outcome, "closed": closed,
                         "judge_on": date(where, r, "judge_on", problems),
                         "expect_in": number(where, r, "expect_in", problems),
                         "brought_in": number(where, r, "brought_in", problems)})
    return app


def month(day):
    return day.strftime("%Y-%m")


def days(row):
    return [row["from"] + dt.timedelta(n) for n in range((row["to"] - row["from"]).days + 1)]


def baseline_per_day(app):
    """What the app kept a day before the marketing began. No baseline (a launch) means nothing: 0."""
    known = [n for n in app.numbers if n["phase"] == "baseline" and n["proceeds"] is not None]
    total = sum(len(days(n)) for n in known)
    return (sum(n["proceeds"] for n in known) / total, total) if total else (0.0, 0)


def by_month(apps, hourly):
    out = defaultdict(lambda: {"kept": 0.0, "usual": 0.0, "spent": 0.0, "hours": 0.0, "known": set(), "unknown_days": 0})
    for app in apps:
        usual, _ = baseline_per_day(app)
        for n in app.numbers:
            if n["phase"] != "live":
                continue
            span = days(n)
            for d in span:
                m = out[month(d)]
                m["hours"] += (n["hours"] or 0) / len(span)
                if n["proceeds"] is None:
                    m["unknown_days"] += 1
                    continue
                m["known"].add(d)
                m["kept"] += n["proceeds"] / len(span)
                m["usual"] += usual
        for s in app.spend:
            out[month(s["date"])]["spent"] += s["billed"]
    for name, m in out.items():
        year, number_of_month = map(int, name.split("-"))
        m["whole"] = len(m.pop("known")) == calendar.monthrange(year, number_of_month)[1] and not m["unknown_days"]
        m["extra"] = m["kept"] - m["usual"]
        m["profit"] = m["extra"] - m["spent"]
        m["after_hours"] = m["profit"] - m["hours"] * hourly
    return dict(sorted(out.items()))


def judged(apps, today):
    done, waiting, late = [], 0, []
    for app in apps:
        for b in app.bets:
            if b["outcome"]:
                cost = sum(s["billed"] for s in app.spend if s["bet"] == b["id"])
                done.append({**b, "app": app.name, "cost": cost, "profit": (b["brought_in"] or 0) - cost})
            else:
                waiting += 1
                if b["judge_on"] and b["judge_on"] < today:
                    late.append(f"{app.name}: {b['id']} {b['what']} (due {b['judge_on']})")
    return sorted(done, key=lambda b: b["closed"]), waiting, late


def forecast_error(bets):
    """Average squared miss of the stated chances (the Brier score). 0 is perfect, 0.25 is a coin."""
    clear = [b for b in bets if b["outcome"] in ("worked", "didnt")]
    return sum((b["sure"] - (b["outcome"] == "worked")) ** 2 for b in clear) / len(clear) if clear else None


def halves(items):
    middle = len(items) // 2
    return items[:middle], items[middle:]


def verdicts(months, done, today):
    whole = [m for name, m in months.items() if m["whole"] and name < month(today)]
    if len(whole) < 2 * ENOUGH_MONTHS:
        money = f"too early to say: {len(whole)} whole months known, {2 * ENOUGH_MONTHS} needed"
    else:
        old, new = (sum(m["profit"] for m in part) / len(part) for part in halves(whole))
        money = f"{'better' if new > old else 'worse' if new < old else 'the same'}: {old:,.2f} a month in the first half, {new:,.2f} in the second"
    clear = [b for b in done if b["outcome"] != "cant_tell"]
    if len(clear) < 2 * ENOUGH_BETS:
        skill = f"too early to say: {len(clear)} clear results, {2 * ENOUGH_BETS} needed"
    else:
        old, new = (forecast_error(part) for part in halves(clear))
        skill = f"{'better' if new < old else 'worse' if new > old else 'the same'}: forecast error {old:.2f}, then {new:.2f}"
    return {"profit": money, "judgment": skill}


def score(apps, hourly, today):
    months = by_month(apps, hourly)
    done, waiting, late = judged(apps, today)
    paid = [b for b in done if b["cost"]]
    spent = sum(b["cost"] for b in paid)
    guessed = [b for b in done if b["expect_in"] is not None]
    return {
        "baseline_per_day": {a.name: dict(zip(("kept", "days"), baseline_per_day(a))) for a in apps},
        "months": months,
        "total": {k: sum(m[k] for m in months.values()) for k in ("kept", "usual", "extra", "spent", "hours", "profit", "after_hours")},
        "bets": {"judged": len(done), "worked": sum(b["outcome"] == "worked" for b in done),
                 "didnt": sum(b["outcome"] == "didnt" for b in done), "cant_tell": sum(b["outcome"] == "cant_tell" for b in done),
                 "untraced": sum(b["brought_in"] is None for b in done), "open": waiting, "late": late,
                 "forecast_error": forecast_error(done),
                 "paid": len(paid), "paid_spent": spent, "paid_back": sum(b["brought_in"] or 0 for b in paid),
                 "expected_in": sum(b["expect_in"] for b in guessed), "actual_in": sum(b["brought_in"] or 0 for b in guessed),
                 "best": max(done, key=lambda b: b["profit"], default=None), "worst": min(done, key=lambda b: b["profit"], default=None)},
        "getting_better": verdicts(months, done, today),
    }


def show(s, hourly):
    print("MONTH    kept   usual   extra   spent  PROFIT   hours" + ("  after hours" if hourly else ""))
    for name, m in [*s["months"].items(), ("all", s["total"])]:
        line = f"{name:7}{m['kept']:6.0f}{m['usual']:8.0f}{m['extra']:8.0f}{m['spent']:8.0f}{m['profit']:8.0f}{m['hours']:8.1f}"
        print(line + (f"{m['after_hours']:13.0f}" if hourly else "") + (f"   {m['unknown_days']} days unknown" if m.get("unknown_days") else ""))
    for name, b in s["baseline_per_day"].items():
        print(f"\n{name}: usual = {b['kept']:.2f} a day, from {b['days']} days before the marketing began." if b["days"]
              else f"\n{name}: no baseline, so every sale counts as extra. True only for a launch.", end="")
    b = s["bets"]
    print(f"\n\nBETS  {b['judged']} judged: {b['worked']} worked, {b['didnt']} didn't, {b['cant_tell']} can't tell. {b['open']} still open.")
    if b["paid"]:
        print(f"Paid ones: spent {b['paid_spent']:.2f}, brought back {b['paid_back']:.2f}, or {b['paid_back'] / b['paid_spent']:.2f} for each 1 spent.")
    if b["judged"]:
        print(f"Predicted they'd bring in {b['expected_in']:.2f}; they brought {b['actual_in']:.2f} that could be traced"
              f" ({b['untraced']} couldn't be, and count as 0).")
    if b["forecast_error"] is not None:
        print(f"Forecast error {b['forecast_error']:.2f} (0 is perfect; {COIN} is a coin toss; higher is worse than a coin).")
    for word in ("best", "worst") if b["judged"] > 1 else ():
        print(f"{word.capitalize()}: {b[word]['app']} {b[word]['id']} {b[word]['what']} ({b[word]['profit']:+.2f})")
    for item in b["late"]:
        print(f"LATE, judge it now: {item}")
    print(f"\nGETTING BETTER?\n  Profit:   {s['getting_better']['profit']}\n  Judgment: {s['getting_better']['judgment']}")
    print("\n'Extra' is money above the old daily rate. Seasons, updates and luck are in it too: it is not proof the marketing caused it.")


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("folders", nargs="*", default=["marketing"])
    p.add_argument("--hourly", type=float, default=0, help="what the owner says an hour of theirs is worth")
    p.add_argument("--today", type=dt.date.fromisoformat, default=dt.date.today())
    p.add_argument("--json", action="store_true")
    a = p.parse_args()
    problems = []
    apps = [load(f, problems) for f in a.folders]
    if problems:
        print("Not scored. Fix these first, so the score can be trusted:\n  " + "\n  ".join(problems), file=sys.stderr)
        return 1
    result = score(apps, a.hourly, a.today)
    if a.json:
        print(json.dumps(result, indent=2, default=str))
    else:
        show(result, a.hourly)
    return 0


if __name__ == "__main__":
    sys.exit(main())
