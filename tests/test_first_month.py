"""Tests for first_month.py: what it finds and the hard inputs. Standard library only."""
import contextlib
import importlib.util
import io
import os
import pathlib
import tempfile

ROOT = pathlib.Path(__file__).resolve().parent.parent
SKILL = ROOT / "skills/training-onboarding-designer-agent"
SPEC = importlib.util.spec_from_file_location("first_month", SKILL / "scripts/first_month.py")
fm = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(fm)
HEAD = "day,task,minutes,done when,needs,you,result\n"
FLAGS = ["--hours-day", "3", "--my-hours", "3"]


def call(args):
    out, err, code = io.StringIO(), io.StringIO(), 0
    with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
        try:
            code = fm.main(args)
        except SystemExit as stop:
            code = stop.code
    return code, out.getvalue(), err.getvalue()


def run(plan, access=None):
    with tempfile.TemporaryDirectory() as tmp:
        args = [os.path.join(tmp, "p.csv"), *FLAGS]
        for name, text in (("p.csv", plan), ("a.csv", access)):
            if text is not None:
                with open(os.path.join(tmp, name), "w", encoding="utf-8", newline="") as fh:
                    fh.write(text)
        return call(args + (["--access", os.path.join(tmp, "a.csv")] if access is not None else []))


def test_shipped_month_has_nothing_to_fix():
    code, out, _ = call([str(SKILL / "references/first-month-plan.csv"), "--access", str(SKILL / "references/first-month-access.csv"), *FLAGS])
    assert code == 0 and "\n0 thing(s) to fix" in out and "not read" not in out
    for line in out.strip().splitlines():
        assert line in (SKILL / "references/worked-example.md").read_text(encoding="utf-8"), line


def test_draft_example_finds_each_kind():
    _, out, _ = call([str(ROOT / "examples/draft-plan.csv"), "--access", str(ROOT / "examples/draft-access.csv"), *FLAGS])
    for part in ("TOO FULL    day 1", "YOUR TIME   week 1: 6h20", "BLOCKED     day 2", "VAGUE       day 1", "NO END      day 5", "EMPTY       day 5",
                 "LATE WIN", "NO ACCESS   day 9", "ALONE       days 7 to 9", "NOT NEEDED  Payment account"):
        assert part in out, part


def test_empty_header_only_and_missing_column():
    assert run("")[0] == 2 and "empty" in run("")[2]
    assert run(HEAD)[0] == 2 and "no task" in run(HEAD)[2]
    code, _, err = run("day,task\n1,x\n")
    assert code == 2 and "minutes, done, needs, you" in err


def test_one_row_and_access_not_given():
    code, out, _ = run(HEAD + "1,Write a page,180,Page is live,Help page,10,yes\n")
    assert code == 0 and "0 thing(s)" in out and "ACCESS      not checked" in out


def test_comma_quote_and_number_styles():
    out = run(HEAD + '1,"Sort ""old"", odd mails","1,234.50",A table,"Mail; Help desk",10,yes\n', "name,ready\nMail,0\nHelp desk,0\n")[1]
    assert "20h34" in out and "NO ACCESS" not in out and "TOO FULL" in out


def test_a_date_as_day_is_named():
    code, out, _ = run(HEAD + "2026-03-02,A,60,B,,0,\n1,C,170,D,,10,yes\nx,E,soon,F,,0,\n")
    assert code == 0 and out.count("NOT READ") == 2 and "2 line(s) not read" in out
