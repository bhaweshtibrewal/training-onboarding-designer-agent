#!/usr/bin/env python3
"""Will this first month work? Checks a new joiner's plan for hours, your own time, missing access and vague tasks.

Usage:
    python3 -I first_month.py plan.csv --access access.csv --hours-day 3 --my-hours 3 [--days-week 5]

plan.csv    day, task, minutes, done when, needs, you, result
            day       working day, 1 is the first day
            needs     what they must be able to open, with ; between
            you       your own minutes for this task
            result    yes when somebody outside could use it
access.csv  name, ready    the working day it is ready, 0 for before the first day

An eye reads the tasks and finds them fine. It does not add up your hours and it does not see that Tuesday's task needs a login that
comes on Thursday. The script does. Reads only, no network. Exit code 0 when it ran, 2 when it could not read a file.
"""
import argparse
import csv
import datetime as dt
import io
import re
import sys

TOOL = "first_month"
PLAN = {"day": ("day",), "task": ("task", "what"), "minutes": ("minutes", "min"), "done": ("done when", "done", "finished when"),
        "needs": ("needs", "access", "tools"), "you": ("you", "your minutes", "manager minutes"), "result": ("result", "ships", "ship")}
ACCESS = {"name": ("name", "access", "tool"), "ready": ("ready", "day")}
VAGUE = re.compile(r"\b(understand|understands|familiar|get to know|learn|learns|comfortable|aware|up to speed|good overview|feels?)\b", re.I)

def fail(message):
    print(f"{TOOL}: {message}", file=sys.stderr)
    raise SystemExit(2)


def read_table(path, wanted, required, search_rows=1):
    """Rows of a CSV as dicts with lower-case keys, each with its line number under "_line".

    `wanted` maps a field to the header names it may have. Handles commas, semicolons and tabs, quoted fields and
    the byte order mark spreadsheets add. Stops with a clear message instead of guessing at a missing column.
    """
    try:
        with open(path, "rb") as fh:
            raw = fh.read()
    except OSError as err:
        fail(f"cannot open {path}: {err.strerror}")
    text = None
    for enc in (["utf-16"] if raw[:2] in (b"\xff\xfe", b"\xfe\xff") else ["utf-8-sig", "cp1252"]):
        try:
            text = raw.decode(enc)
            break
        except UnicodeDecodeError:
            continue
    if text is None:
        fail(f"{path} is not a text file. Save it as CSV first")
    if not text.strip():
        fail(f"{path} is empty")
    sample = "\n".join(text.splitlines()[:max(search_rows, 5)])
    delim = max(",;\t", key=sample.count)
    reader = csv.reader(io.StringIO(text, newline=""), delimiter=delim)
    head, cols, seen, rows = None, {}, [], []
    for row in reader:
        if not any(c.strip() for c in row):
            continue
        if head is None:
            names = [c.strip().lower().replace("_", " ") for c in row]
            seen.append(", ".join(n for n in names if n)[:90])
            cols = {}
            for field, options in wanted.items():
                hit = next((names.index(o) for o in options if o in names), None)
                if hit is not None:
                    cols[field] = hit
            if all(f in cols for f in required):
                head = names
            elif len(seen) >= search_rows:
                missing = [f for f in required if f not in cols]
                fail(f"{path} has no column for: {', '.join(missing)}. The header read was: {seen[0]}")
            continue
        out = {f: (row[i].strip() if i < len(row) else "") for f, i in cols.items()}
        out["_line"] = reader.line_num
        rows.append(out)
    if head is None:
        fail(f"{path} has no header row with: {', '.join(required)}. The first line read was: {seen[0]}")
    return rows


def iso_day(value):
    """A date written 2026-12-31, or None. Other styles are reported, never guessed."""
    try:
        return dt.date.fromisoformat((value or "").strip())
    except ValueError:
        return None


def day_arg(value):
    day = iso_day(value)
    if day is None:
        raise argparse.ArgumentTypeError(f"{value!r} is not a date like 2026-12-31")
    return day


def whole(value):
    """A number of minutes or a day: 90 or 1,234.50. None when it is not one."""
    text = (value or "").strip()
    if not re.fullmatch(r"\d{1,3}(,\d{3})+(\.\d+)?|\d+(\.\d+)?", text):
        return None
    return float(text.replace(",", ""))


def clock(value):
    whole_minutes = int(round(value))
    return f"{whole_minutes // 60}h{whole_minutes % 60:02d}"


def split(value):
    return [x.strip() for x in (value or "").split(";") if x.strip().lower() not in ("", "-", "none", "nothing", "n/a")]


def load(plan_path, access_path):
    rows, bad, access = [], [], {}
    for row in read_table(plan_path, PLAN, ("day", "task", "minutes", "done", "needs", "you")):
        day, spent, you = whole(row["day"]), whole(row["minutes"]), whole(row["you"] or "0")
        wrong = [f for f, v in (("day", day), ("minutes", spent), ("you", you)) if v is None]
        if wrong or not 1 <= day <= 999 or day != int(day):
            bad.append(f"plan line {row['_line']} {row['task'][:40]}: {' and '.join(wrong) or 'day'} is not a plain number (a day is 1, 2, 3)")
        else:
            rows.append(dict(day=int(day), task=row["task"].rstrip(".?!"), minutes=spent, done=row["done"], needs=split(row["needs"]), you=you,
                             result=(row.get("result") or "").lower() in ("yes", "y", "x", "1", "true", "\u2713", "\u2714")))
    if access_path:
        for row in read_table(access_path, ACCESS, ("name", "ready")):
            ready = whole(row["ready"])
            if ready is None or ready != int(ready):
                bad.append(f"access line {row['_line']} {row['name'][:40]}: ready must be a working day such as 0 or 3")
            else:
                access[row["name"].lower()] = (row["name"], int(ready))
    return sorted(rows, key=lambda r: r["day"]), access, bad


def check(rows, access, with_access, day_minutes, my_minutes, week):
    out = []
    last = max(r["day"] for r in rows)
    for r in rows:
        for need in r["needs"]:
            if not with_access:
                continue
            if need.lower() not in access:
                out.append((r["day"], f"NO ACCESS   day {r['day']} {r['task']}: needs {need} and nobody is getting it ready"))
            elif access[need.lower()][1] > r["day"]:
                out.append((r["day"], f"BLOCKED     day {r['day']} {r['task']}: {need} is ready on day {access[need.lower()][1]}"))
        if not r["done"]:
            out.append((r["day"], f"NO END      day {r['day']} {r['task']}: how do both of you see that it is finished?"))
        elif VAGUE.search(r["done"]):
            out.append((r["day"], f"VAGUE       day {r['day']} {r['task']}: nobody can check \"{r['done']}\". Name a thing they hand you"))
    for day in range(1, last + 1):
        used = sum(r["minutes"] for r in rows if r["day"] == day)
        if used > day_minutes:
            out.append((day, f"TOO FULL    day {day}: {clock(used)} planned, {clock(day_minutes)} paid"))
        elif used < day_minutes / 2:
            out.append((day, f"EMPTY       day {day}: {clock(used)} of {clock(day_minutes)} planned. They will wait for you or invent work"))
    for first in range(1, last + 1, week):
        mine = sum(r["you"] for r in rows if first <= r["day"] < first + week)
        if mine > my_minutes:
            out.append((first, f"YOUR TIME   week {(first - 1) // week + 1}: {clock(mine)} from you, you have {clock(my_minutes)}"))
    alone = 0
    for day in range(1, last + 1):
        alone = 0 if any(r["you"] for r in rows if r["day"] == day) else alone + 1
        if alone == 3:
            out.append((day, f"ALONE       days {day - 2} to {day}: three days without a minute from you"))
    results = [r["day"] for r in rows if r["result"]]
    if not results:
        out.append((last, "NO RESULT   nothing in the plan is marked as a result somebody could use"))
    elif min(results) > week:
        out.append((min(results), f"LATE WIN    the first result somebody can use is on day {min(results)}. Put a small one in week 1"))
    used = {n.lower() for r in rows for n in r["needs"]}
    for key in sorted(set(access) - used):
        out.append((last + 1, f"NOT NEEDED  {access[key][0]}: no task uses it. Do not give it"))
    return [t for _, t in sorted(out, key=lambda x: x[0])]


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("plan")
    ap.add_argument("--access", help="CSV of what they need to open: name, ready")
    ap.add_argument("--hours-day", type=float, required=True, help="their paid hours a day")
    ap.add_argument("--my-hours", type=float, required=True, help="hours a week you really have for them")
    ap.add_argument("--days-week", type=int, default=5, help="their working days in a week (default 5)")
    args = ap.parse_args(argv)
    if not 0 < args.hours_day <= 12 or not 0 <= args.my_hours <= 60 or not 1 <= args.days_week <= 7:
        fail("--hours-day must be above 0 and at most 12, --my-hours at most 60, --days-week 1 to 7")
    rows, access, bad = load(args.plan, args.access)
    if not rows:
        for line in bad:
            print(f"NOT READ    {line}")
        fail("no task in the plan could be read")
    last, week = max(r["day"] for r in rows), args.days_week
    print(f"{len(rows)} tasks over {last} working days, {clock(sum(r['minutes'] for r in rows))} for them, {clock(sum(r['you'] for r in rows))} for you")
    for first in range(1, last + 1, week):
        part = [r for r in rows if first <= r["day"] < first + week]
        wins = [r["task"] for r in part if r["result"]]
        print(f"WEEK {(first - 1) // week + 1}      {clock(sum(r['minutes'] for r in part))} for them, {clock(sum(r['you'] for r in part))} for you. "
              + (f"Results: {'; '.join(wins)}" if wins else "No result to show"))
    found = check(rows, access, bool(args.access), args.hours_day * 60, args.my_hours * 60, week)
    for line in found:
        print(line)
    for line in bad:
        print(f"NOT READ    {line}")
    if access:
        names = [n for n, _ in access.values()]
        print(f"LAST DAY    take back: {', '.join(names)}")
    if not args.access:
        print("ACCESS      not checked. Give --access to find a login that comes too late")
    print(f"{len(found)} thing(s) to fix before day 1" + (f", {len(bad)} line(s) not read" if bad else ""))
    return 0


if __name__ == "__main__":
    sys.exit(main())
