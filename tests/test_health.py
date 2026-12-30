import contextlib
import importlib.util
import io
import pathlib
import tempfile

S = pathlib.Path(__file__).resolve().parents[1] / "skills/customer-success-lead-agent/scripts"
spec = importlib.util.spec_from_file_location("health", S / "health.py")
h = importlib.util.module_from_spec(spec)
spec.loader.exec_module(h)
HEAD = "id,signed_up,steps_done,steps_total,active_days_14,open_severe,severe_overdue,champion_last_reply,renews_on,monthly_value\n"
GOOD = "A1,2026-01-01,5,5,9,0,0,2026-10-30,2027-01-01,50\n"


def run(text, *extra):
    out, err = io.StringIO(), io.StringIO()
    with tempfile.TemporaryDirectory() as tmp:
        p = pathlib.Path(tmp, "a.csv")
        p.write_text(text, encoding="utf-8")
        with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
            rc = h.main([str(p), "--today", "2026-11-02", *extra])
    return rc, out.getvalue(), err.getvalue()


def test_worked_example():
    rc, out, _ = run((S / "accounts.csv").read_text(encoding="utf-8"))
    assert rc == 0
    assert out.index("STUDIO-C") < out.index("STUDIO-F") < out.index("STUDIO-B")
    assert "2 red, 3 amber, 3 green" in out and "180 of 500 a month (36%)" in out
    assert "STUDIO-C  red  renews in 45 days  do not send" in out


def test_empty_file():
    for text in ("", HEAD):
        rc, out, err = run(text)
        assert rc == 1 and out == "" and err


def test_one_row_that_is_fine_says_only_what_was_read():
    rc, out, _ = run(HEAD + GOOD)
    assert rc == 0 and "in the rows that were read" in out and "1 account scored" in out


def test_comma_and_quote_in_a_field():
    rc, out, _ = run(HEAD + '"North, ""the big one""",2026-01-01,5,5,9,0,0,left,2027-01-01,"1,234.50"\n')
    assert rc == 0 and 'North, "the big one"  RED  your contact left' in out and "1,234.50 of 1,234.50" in out
    rc, out, _ = run(HEAD + "North, big,2026-01-01,5,5,9,0,0,left,2027-01-01,50\n")
    assert rc == 2 and "needs quotes" in out


def test_dates():
    rc, out, _ = run(HEAD + "A1,2026-01-01,5,5,9,0,0,03/10/2026,2027-01-01,50\n")
    assert rc == 2 and "two ways" in out
    rc, out, _ = run(HEAD + "A1,2026-01-01,5,5,9,0,0,03/10/2026,2027-01-01,50\n", "--dates", "dmy")
    assert rc == 0 and "0 amber" in out
    rc, out, _ = run(HEAD + "A1,2026-01-01,5,5,9,0,0,31/09/2026,2027-01-01,50\n")
    assert rc == 2 and "not a date" in out


def test_missing_column_is_named():
    rc, _, err = run("id,steps_done\nA1,3\n")
    assert rc == 1 and "steps_total" in err


def test_unknown_is_never_green():
    rc, out, _ = run(HEAD + "A1,2026-01-01,5,5,9,0,0,,,50\n")
    assert rc == 0 and "AMBER  contact unknown" in out and "1 without a renewal date" in out


def test_two_day_old_account_is_not_a_rescue():
    rc, out, _ = run(HEAD + "A1,2026-10-31,0,5,0,0,0,2026-10-31,2027-10-31,50\n")
    assert rc == 0 and "AMBER" in out and "RED" not in out


def test_bad_rows_are_listed_and_change_the_exit_code():
    rc, out, _ = run(HEAD + GOOD + GOOD + "x" + chr(64) + "example.com,2026-01-01,5,5,9,0,0,left,,\nA3,2026-01-01,9,5,9,0,0,left,,\nA4,2026-01-01,5,5,,0,0,left,,\n")
    assert rc == 2 and out.count("     line ") == 4 and "example.com" not in out
