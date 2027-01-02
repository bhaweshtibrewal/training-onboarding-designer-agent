"""Plans and dates as people write them: wrong days, a joining link nobody gets and cells read wrongly."""
import contextlib
import datetime as dt
import io
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import test_countdown as count  # noqa: E402
import test_first_month as month  # noqa: E402

C, SESSION, HEAD, run = count.C, count.SESSION, month.HEAD, month.run


def days(rows, text):
    return [r["date"] for r in rows if text in r["message"]]


def test_one_message_to_an_invitee_on_the_launch_day():
    for back in (10, 7, 3):
        rows = C.schedule(SESSION, SESSION - dt.timedelta(days=back))
        first = [r["message"] for r in rows if r["track"] == "invitee" and r["t"] == -back]
        assert first == ["invitation"], first


def test_launch_on_a_weekend_waits_for_monday():
    rows = C.schedule(SESSION, dt.date(2027, 3, 6), skip_weekends=True)
    assert days(rows, "invitation") == ["2027-03-08"], rows
    assert days(C.schedule(SESSION, dt.date(2027, 3, 6)), "invitation") == ["2027-03-06"]
    for day in (7, 8):
        assert days(C.schedule(dt.date(2027, 3, day), dt.date(2027, 3, 6), skip_weekends=True), "invitation") == ["2027-03-06"]


def test_session_on_a_weekend_starts_on_its_own_day():
    rows = C.schedule(dt.date(2027, 3, 20), dt.date(2027, 3, 1), skip_weekends=True)
    assert days(rows, "start") == ["2027-03-20", "2027-03-20"], rows


def test_everybody_gets_the_joining_link():
    for back in (1, 0):
        start = SESSION - dt.timedelta(days=back)
        assert days(C.schedule(SESSION, start), "joining link") == [start.isoformat()]
    rows = C.schedule(SESSION, dt.date(2027, 3, 1))
    for back in (3, 2, 1, 0):
        mine = C.for_registrant(rows, SESSION - dt.timedelta(days=back), SESSION)
        assert sum("joining link" in r["message"] for r in mine) == 1, mine
        assert len(days(mine, "start")) == 2, mine


def test_dates_the_wrong_way_round_are_one_line():
    for more in (["--launch", "2027-03-20"], ["--launch", "2027-03-01", "--registered", "2027-03-19"]):
        err, code = io.StringIO(), None
        with contextlib.redirect_stderr(err), contextlib.redirect_stdout(err):
            try:
                code = C.main(["--session", "2027-03-17", *more])
            except SystemExit as stop:
                code = stop.code
        assert code == 2 and "session day" in err.getvalue(), err.getvalue()


def test_no_login_needed_written_as_a_word():
    for word in ("-", "none", "None", "n/a", "nothing"):
        out = run(HEAD + "1,A,170,Page,%s,10,yes\n" % word, "name,ready\n")[1]
        assert "NO ACCESS" not in out and "\n0 thing(s)" in out, (word, out)


def test_a_ticked_box_is_a_yes():
    for word in ("TRUE", "✓", "✔", "Yes"):
        assert "NO RESULT" not in run(HEAD + "1,A,170,Page,,10,%s\n" % word)[1], word
    assert "NO RESULT" in run(HEAD + "1,A,170,Page,,10,FALSE\n")[1]


def test_a_date_without_hyphens_is_no_day():
    code, out, _ = run(HEAD + "1,A,170,Page,,10,yes\n46083,B,60,Page,,0,\n")
    assert code == 0 and "1 line(s) not read" in out and len(out) < 2000, len(out)


def test_ready_in_the_middle_of_a_day_is_not_cut():
    out = run(HEAD + "3,A,170,Page,Mail,10,yes\n", "name,ready\nMail,3.5\n")[1]
    assert "NOT READ    access line 2" in out, out
