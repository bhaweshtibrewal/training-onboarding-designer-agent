#!/usr/bin/env python3
"""Build a partner training countdown calendar anchored to the session day (T-0).

Usage: countdown.py --session YYYY-MM-DD --launch YYYY-MM-DD [--skip-weekends] [--registered YYYY-MM-DD]
                    [--csv plan.csv]
"""
import argparse
import csv
import datetime as dt
import sys

TOUCHES = [
    (-14, "invitee", "invitation"),
    (-10, "invitee", "reminder: why it matters"),
    (-7, "invitee", "reminder: agenda and speakers"),
    (-3, "invitee", "last call to register"),
    (-14, "registrant", "confirmation and why it matters"),
    (-7, "registrant", "agenda and speakers"),
    (-2, "registrant", "pre-read and joining link"),
    (0, "registrant", "starts soon"),
    (0, "registrant", "we have started (not yet joined)"),
    (1, "registrant", "recording for no-shows"),
    (2, "registrant", "feedback form"),
]
import re

MEMBER = "training-onboarding-designer-agent"


def load_profile(path, member=MEMBER):
    """Key: value facts from the crew profile and this member's file beside it (.crew/<member>.md).

    A missing folder or file gives an empty dict, so the script runs the same with no .crew/ at all.
    Only plain keys are read; secrets never belong in these files.
    """
    import os
    facts = {}
    if not path:
        return facts
    folder = os.path.dirname(os.path.abspath(path))
    for p in (path, os.path.join(folder, member + ".md")):
        try:
            with open(p, encoding="utf-8") as fh:
                for line in fh:
                    m = re.match(r"^([a-z][a-z0-9_]*):[ \t]*(.*?)\s*$", line)
                    if m and m.group(2):
                        facts[m.group(1)] = m.group(2)
        except (OSError, UnicodeDecodeError):
            continue
    return facts


def _pick(cli, facts, key, cast, default):
    """Command-line value first, then the profile key, then the built-in default."""
    if cli is not None:
        return cli
    try:
        return cast(facts[key])
    except (KeyError, ValueError, TypeError):
        return default

def shift_back(day, skip_weekends):
    while skip_weekends and day.weekday() >= 5:
        day -= dt.timedelta(days=1)
    return day


def schedule(session, launch, skip_weekends=False):
    if launch > session:
        raise ValueError("launch must be on or before the session day")
    start = launch
    while skip_weekends and start.weekday() >= 5:
        start += dt.timedelta(days=1)
    launch = start if start < session else launch  # an invitation on the session day is too late
    rows, first_invite = [], None
    for offset, track, msg in sorted(TOUCHES, key=lambda t: (t[0], t[1])):
        day = session + dt.timedelta(days=offset)
        if offset < 0:  # what belongs to the session day itself never moves
            day = shift_back(day, skip_weekends)
        elif offset and skip_weekends:
            while day.weekday() >= 5:
                day += dt.timedelta(days=1)
        if day < launch:
            if track == "invitee" and not first_invite:
                day, msg = launch, "invitation"
            elif "joining link" in msg:
                day = launch  # nobody can join without it
            else:
                continue
        if track == "invitee" and msg == "invitation":
            if first_invite:
                continue
            first_invite = day
        elif track == "invitee" and day == first_invite:
            continue  # one message a day
        # t is the real distance from the session, so an invitation pulled forward to the launch day reads T-8, not T-14
        rows.append({"date": day.isoformat(), "t": (day - session).days, "track": track, "message": msg})
    rows.sort(key=lambda r: (r["date"], r["track"]))
    return rows


def for_registrant(rows, registered, session):
    reg = registered.isoformat()
    if registered > session:
        raise ValueError("registered must be on or before the session day")
    late = any("joining link" in r["message"] and r["date"] <= reg for r in rows)
    out = [{"date": reg, "t": (registered - session).days, "track": "registrant",
            "message": "confirmation, pre-read and joining link" if late else "confirmation"}]
    out += [r for r in rows if r["track"] == "registrant" and (r["date"] > reg or r["t"] == 0 and "joining link" not in r["message"])
            and "confirmation" not in r["message"]]
    return out


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--session", required=True, type=dt.date.fromisoformat)
    ap.add_argument("--launch", required=True, type=dt.date.fromisoformat)
    ap.add_argument("--skip-weekends", action="store_true", default=None, help="profile key skip_weekends: yes")
    ap.add_argument("--registered", type=dt.date.fromisoformat)
    ap.add_argument("--csv")
    ap.add_argument("--profile", default=".crew/profile.md", help="crew profile with project facts (default .crew/profile.md; a missing file is fine)")
    a = ap.parse_args(argv)
    facts = load_profile(a.profile)
    a.skip_weekends = _pick(a.skip_weekends, facts, "skip_weekends", lambda v: v.strip().lower() in ("yes", "true", "1"), False)
    try:
        rows = schedule(a.session, a.launch, a.skip_weekends)
        if a.registered:
            rows = for_registrant(rows, a.registered, a.session)
    except ValueError as err:
        ap.error(str(err))
    if a.csv:
        with open(a.csv, "w", newline="", encoding="utf-8") as f:
            w = csv.DictWriter(f, fieldnames=["date", "t", "track", "message"])
            w.writeheader()
            w.writerows(rows)
    for r in rows:
        print(f"{r['date']}  T{r['t']:+d}  {r['track']:<10} {r['message']}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
