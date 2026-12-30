#!/usr/bin/env python3
"""Who to write to today, and why. Standard library only, no network, writes nothing.

usage: health.py accounts.csv [--today YYYY-MM-DD] [--dates dmy|mdy] [--good-days 5]

One row per account. Columns that must be there:
  id                    an account id, never a name or an email address
  steps_done            setup steps finished
  steps_total           setup steps there are
  active_days_14        days with real use in the last 14
  open_severe           open tickets that block the customer
  champion_last_reply   date of your contact's last answer. Write left if they left. Empty means unknown
  renews_on             next renewal or plan end. Empty means unknown
Columns that help: signed_up, severe_overdue (open severe tickets past their deadline), monthly_value

The colour of an account is its worst signal. Unknown is never green.
--good-days  active days in 14 that count as healthy. Lower it for a product people open once a week or once a month.

Exit 0: every row was scored. Exit 1: the file cannot be used. Exit 2: scored, but some rows were left out (they are listed).
"""
import argparse
import csv
import datetime as dt
import re
import sys

NEED = ("id", "steps_done", "steps_total", "active_days_14", "open_severe", "champion_last_reply", "renews_on")
RANK = {"green": 0, "amber": 1, "unknown": 1, "red": 2}
ORDER = ("tickets", "champion", "setup", "use")  # a broken product is answered before a cheerful check-in goes out
NOTE = {
    ("tickets", "red"): (1, "fix or date the ticket first, then note 1"),
    ("tickets", "amber"): (1, "note 1 with today's status of the ticket"),
    ("champion", "red"): (2, "find who took over, note 2"),
    ("champion", "amber"): (5, "short check-in, note 5"),
    ("champion", "unknown"): (5, "write down who your contact is, then note 5"),
    ("setup", "red"): (3, "note 3 for the first open step"),
    ("setup", "amber"): (3, "note 3 for the next open step"),
    ("use", "red"): (4, "note 4, ask what got in the way"),
    ("use", "amber"): (4, "note 4 with one small task"),
}


class BadRow(Exception):
    pass


def count(row, col, optional=False):
    text = (row.get(col) or "").strip()
    if not text and optional:
        return 0
    if not re.fullmatch(r"\d+(\.0+)?|\d{1,3}(,\d{3})+", text):
        raise BadRow(f"{col} is {'empty' if not text else 'not a whole number'}")
    return int(float(text.replace(",", "")))


def value(row):
    text = re.sub(r"^[^\d\-+.,(]+|\s", "", (row.get("monthly_value") or "").strip())
    if not text:
        return 0.0
    if not re.fullmatch(r"\d+(\.\d+)?|\d{1,3}(,\d{3})+(\.\d+)?", text):
        raise BadRow("monthly_value is not a number like 1200 or 1,234.50")
    return float(text.replace(",", ""))


def date(text, col, order):
    text = (text or "").strip()
    m = re.fullmatch(r"(\d{4})-(\d{1,2})-(\d{1,2})(?:[T ].*)?", text)
    try:
        if m:
            return dt.date(*map(int, m.groups()))
        m = re.fullmatch(r"(\d{1,2})[/.-](\d{1,2})[/.-](\d{4})", text)
        if m:
            a, b, y = map(int, m.groups())
            if not order and a <= 12 and b <= 12 and a != b:
                raise BadRow(f"{col} can be read two ways. Run again with --dates dmy or --dates mdy")
            day_first = order == "dmy" or (not order and a > 12) or (not order and a == b)
            return dt.date(y, b, a) if day_first else dt.date(y, a, b)
    except ValueError:
        pass
    raise BadRow(f"{col} is not a date like 2026-12-31")


def score(row, today, order=None, good_days=5):
    """One account as a dict: colour, signals {name: (colour, words)}, days to renewal, value."""
    done, total = count(row, "steps_done"), count(row, "steps_total")
    if not total or done > total:
        raise BadRow("steps_done and steps_total do not fit together")
    active = count(row, "active_days_14")
    if active > 14:
        raise BadRow("active_days_14 is above 14")
    severe, late = count(row, "open_severe"), count(row, "severe_overdue", optional=True)
    if late > severe:
        raise BadRow("severe_overdue is above open_severe")
    sig = {}
    sig["setup"] = ("green" if done == total else "amber" if 2 * done >= total else "red", f"{done} of {total} setup steps")
    sig["use"] = ("green" if active >= good_days else "amber" if active else "red", f"used on {active} of 14 days")
    words = "no severe ticket" if not severe else f"{severe} severe ticket{'s' if severe > 1 else ''} open" + (f", {late} past the deadline" if late else "")
    sig["tickets"] = ("green" if not severe else "red" if late or severe > 1 else "amber", words)
    who = (row.get("champion_last_reply") or "").strip()
    if who.lower() == "left":
        sig["champion"] = ("red", "your contact left")
    elif not who or who.lower() in ("unknown", "none", "n/a"):
        sig["champion"] = ("unknown", "contact unknown")
    else:
        quiet = (today - date(who, "champion_last_reply", order)).days
        if quiet < 0:
            raise BadRow("champion_last_reply is in the future")
        sig["champion"] = ("green" if quiet <= 30 else "amber", f"contact last replied {quiet} days ago")
    new = False
    if (row.get("signed_up") or "").strip():
        age = (today - date(row["signed_up"], "signed_up", order)).days
        if age < 0:
            raise BadRow("signed_up is in the future")
        new = age < 7
        if new:  # nobody finishes setup on day two: do not call it a rescue
            for k in ("setup", "use"):
                if sig[k][0] == "red":
                    sig[k] = ("amber", sig[k][1] + f", signed up {age} days ago")
    ends = (row.get("renews_on") or "").strip()
    left = (date(ends, "renews_on", order) - today).days if ends else None
    worst = max(RANK[c] for c, _ in sig.values())
    return {"id": row["id"].strip(), "colour": ("green", "amber", "red")[worst], "sig": sig, "left": left, "value": value(row), "new": new}


def cause(acc):
    worst = RANK[acc["colour"]]
    return [k for k in ORDER if RANK[acc["sig"][k][0]] == worst]


def urgency(acc):
    soon = acc["left"] if acc["left"] is not None and acc["left"] <= 60 else 9999
    return (-RANK[acc["colour"]], soon, -acc["value"], -len(cause(acc)), acc["id"])


def renewal_words(left):
    return "renewal date unknown" if left is None else f"renewal date passed {-left} days ago" if left < 0 else f"renews in {left} days"


def report(accounts, skipped):
    out = []
    todo = [a for a in sorted(accounts, key=urgency) if a["colour"] != "green"]
    out.append("WRITE TO THESE, IN THIS ORDER")
    for i, a in enumerate(todo, 1):
        keys = cause(a)
        out.append(f"{i:>3}. {a['id']}  {a['colour'].upper()}  " + "; ".join(a["sig"][k][1] for k in keys))
        out.append(f"     do: {NOTE[(keys[0], a['sig'][keys[0]][0])][1]}. {renewal_words(a['left'])}")
    if not todo:
        out.append("     nobody is amber or red in the rows that were read")
    out += ["", "RENEWALS IN THE NEXT 60 DAYS"]
    soon = sorted((a for a in accounts if a["left"] is not None and a["left"] <= 60), key=lambda a: a["left"])
    out += [f"     {a['id']}  {a['colour']}  {renewal_words(a['left'])}" + ("" if a["colour"] == "green" else "  do not send note 6 before the cause above is dealt with") for a in soon] or ["     none with a known date"]
    n = {c: sum(a["colour"] == c for a in accounts) for c in ("red", "amber", "green")}
    out += ["", f"{len(accounts)} account{'' if len(accounts) == 1 else 's'} scored: {n['red']} red, {n['amber']} amber, {n['green']} green."]
    total = sum(a["value"] for a in accounts)
    if total and n["red"]:
        risk = sum(a["value"] for a in accounts if a["colour"] == "red")
        out.append(f"Red accounts pay {risk:,.2f} of {total:,.2f} a month ({100 * risk / total:.0f}%).".replace(".00", ""))
    blind = sum(a["left"] is None for a in accounts)
    if blind:
        out.append(f"{blind} without a renewal date: they cannot show up in the renewal list.")
    if skipped:
        out += ["", "NOT SCORED (fix these rows, they may be the ones in trouble)"] + [f"     line {n}: {why}" for n, why in skipped]
    return out


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("file")
    ap.add_argument("--today")
    ap.add_argument("--dates", choices=("dmy", "mdy"))
    ap.add_argument("--good-days", type=int, default=5)
    a = ap.parse_args(argv)
    try:
        today = date(a.today, "--today", a.dates) if a.today else dt.date.today()
        if not 1 <= a.good_days <= 14:
            raise BadRow("--good-days must be 1 to 14")
        with open(a.file, encoding="utf-8-sig", newline="") as fh:
            reader = csv.DictReader(fh)
            head = [h.strip().lower() for h in reader.fieldnames or []]
            reader.fieldnames = head
            rows = [(reader.line_num, r) for r in reader if any((v or "").strip() for v in r.values() if isinstance(v, str))]
    except (OSError, UnicodeDecodeError, csv.Error, BadRow) as e:
        print(f"health: cannot start: {e if isinstance(e, BadRow) else e.__class__.__name__ + ' while reading the file'}", file=sys.stderr)
        return 1
    missing = [c for c in NEED if c not in head]
    if missing or not rows:
        print("health: " + (f"missing column: {', '.join(missing)}" if missing else "the file has no accounts"), file=sys.stderr)
        return 1
    accounts, skipped, seen = [], [], set()
    for line, row in rows:
        key = (row["id"] or "").strip()
        try:
            if not key:
                raise BadRow("no id")
            if "@" in key:
                raise BadRow("the id is an email address. Use an account id")
            if key.lower() in seen:
                raise BadRow("this id is already in the file")
            if None in row:
                raise BadRow("more fields than the header. A comma inside a field needs quotes round it")
            accounts.append(score(row, today, a.dates, a.good_days))
            seen.add(key.lower())
        except BadRow as e:
            skipped.append((line, str(e)))
    print("\n".join(report(accounts, skipped)))
    return 2 if skipped else 0


if __name__ == "__main__":
    sys.exit(main())
