import datetime as dt
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1] / "skills" / "training-onboarding-designer-agent" / "scripts"))
import countdown as C  # noqa: E402

SESSION = dt.date(2027, 3, 17)  # a Wednesday


def test_full_runway_has_both_tracks_and_after_session():
    rows = C.schedule(SESSION, dt.date(2027, 3, 1))
    tracks = {r["track"] for r in rows}
    assert tracks == {"invitee", "registrant"}
    assert any(r["message"] == "feedback form" and r["t"] == 2 for r in rows)


def test_short_runway_starts_with_invitation_on_launch_day():
    rows = C.schedule(SESSION, dt.date(2027, 3, 10))
    inv = [r for r in rows if r["track"] == "invitee"]
    assert inv[0]["date"] == "2027-03-10" and inv[0]["message"] == "invitation"
    assert sum(1 for r in inv if r["message"] == "invitation") == 1
    assert all(r["date"] >= "2027-03-10" for r in rows)


def test_skip_weekends_moves_touches_off_weekends():
    rows = C.schedule(SESSION, dt.date(2027, 3, 1), skip_weekends=True)
    assert all(dt.date.fromisoformat(r["date"]).weekday() < 5 for r in rows)


def test_late_registrant_gets_only_touches_ahead():
    rows = C.schedule(SESSION, dt.date(2027, 3, 1))
    late = C.for_registrant(rows, dt.date(2027, 3, 14), SESSION)
    assert late[0]["message"] == "confirmation" and late[0]["date"] == "2027-03-14" and late[0]["t"] == -3
    assert all(r["date"] > "2027-03-14" for r in late[1:])
    assert not any("agenda" in r["message"] for r in late)


def test_launch_after_session_is_refused():
    try:
        C.schedule(SESSION, dt.date(2027, 3, 20))
    except ValueError:
        return
    raise AssertionError("expected ValueError")



# --- crew profile (.crew/) -------------------------------------------------------------------------------
def _load_fresh(rel, name):
    import importlib.util as _iu
    import pathlib as _pl
    root = _pl.Path(__file__).resolve().parents[1]
    sp = _iu.spec_from_file_location(name + "_profile_test", root / rel)
    mod = _iu.module_from_spec(sp)
    sp.loader.exec_module(mod)
    return mod


def _in_temp_dir(fn):
    import os as _os
    import tempfile as _tf
    old = _os.getcwd()
    with _tf.TemporaryDirectory() as tmp:
        _os.chdir(tmp)
        try:
            return fn(tmp)
        finally:
            _os.chdir(old)

REL = "skills/training-onboarding-designer-agent/scripts/countdown.py"


def test_runs_with_no_crew_folder_and_reads_profile():
    import contextlib, io, os
    mod = _load_fresh(REL, "countdown")
    def body(tmp):
        out = io.StringIO()
        with contextlib.redirect_stdout(out):
            assert mod.main(["--session", "2026-03-20", "--launch", "2026-03-01"]) in (0, None)
        os.makedirs(".crew")
        with open(".crew/profile.md", "w") as fh:
            fh.write("skip_weekends: yes\n")
        assert mod.load_profile(".crew/profile.md")["skip_weekends"] == "yes"
        out2 = io.StringIO()
        with contextlib.redirect_stdout(out2):
            assert mod.main(["--session", "2026-03-20", "--launch", "2026-03-01"]) in (0, None)
    _in_temp_dir(body)


def test_t_label_matches_the_date_when_the_runway_is_short():
    import datetime as dt
    rows = C.schedule(dt.date(2026, 3, 18), dt.date(2026, 3, 10))
    first = rows[0]
    assert first["message"] == "invitation" and first["date"] == "2026-03-10" and first["t"] == -8
    assert all(r["t"] == (dt.date.fromisoformat(r["date"]) - dt.date(2026, 3, 18)).days for r in rows)
