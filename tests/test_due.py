"""Tests for due.py: the calendar sums, the promise and the hard inputs. Standard library only."""
import contextlib
import csv
import datetime as dt
import importlib.util
import io
import pathlib
import tempfile

S = pathlib.Path(__file__).resolve().parents[1] / "skills/customer-success-lead-agent/scripts"
spec = importlib.util.spec_from_file_location("due", S / "due.py")
due = importlib.util.module_from_spec(spec)
spec.loader.exec_module(due)
HEAD = "id,kind,where,received,first_reply,solved\n"
WEEK = due.Week(9, 18, {0, 1, 2, 3, 4}, {dt.date(2026, 12, 25)})


def run(text, *more, now="2026-11-02T09:00", raw=None):
    out = io.StringIO()
    with tempfile.TemporaryDirectory() as tmp:
        p = pathlib.Path(tmp, "t.csv")
        p.write_bytes(raw if raw is not None else text.encode("utf-8"))
        with contextlib.redirect_stdout(out), contextlib.redirect_stderr(out):
            try:
                rc = due.main([str(p), "--now", now, *more])
            except SystemExit as e:
                rc = e.code
    return rc, out.getvalue()


def at(text):
    return dt.datetime.fromisoformat(text)


def test_the_clocks_have_a_source_and_a_day():
    clocks = due.load_clocks(S / "clocks.csv")
    for c in clocks:
        assert c["rule"] and c["what"]
        assert c["rule"] == "your own promise" or (c["source"].startswith("https://") and dt.date.fromisoformat(c["read on"])), c


def test_calendar_sums():
    d = due.deadline
    assert d(at("2026-01-31T10:00"), 1, "months", WEEK).date() == dt.date(2026, 2, 28)
    assert d(at("2026-12-15T10:00"), 1, "months", WEEK).date() == dt.date(2027, 1, 15)
    assert d(at("2026-10-20T08:00"), 10, "business days", WEEK).date() == dt.date(2026, 11, 3)
    assert d(at("2026-12-24T08:00"), 1, "business days", WEEK).date() == dt.date(2026, 12, 28)  # Christmas, then a weekend
    assert d(at("2026-10-30T23:00"), 72, "hours", WEEK) == at("2026-11-02T23:00")
    assert d(at("2026-10-30T17:20"), 4, "work hours", WEEK) == at("2026-11-02T12:20")  # Friday evening to Monday
    assert WEEK.between(at("2026-10-30T17:00"), at("2026-11-02T10:00")) == 2
    assert WEEK.between(at("2026-10-31T10:00"), at("2026-11-01T10:00")) == 0


def test_a_deadline_on_a_sunday_moves_to_friday():
    out = run(HEAD + "A,data-request,eu,2026-10-15T10:00,2026-10-15T11:00,\n")[1]
    assert "done by Fri 13 Nov 18:00 (Sun 15 Nov is a day off)" in out


def test_no_place_takes_the_shortest_clock_and_says_so():
    out = run(HEAD + "A,data-request,,2026-10-28T10:00,2026-10-28T11:00,\n")[1]
    assert "GDPR" in out and "Where do they live?" in out
    out = run(HEAD + "A,data-request,california,2026-10-28T10:00,2026-10-28T11:00,\n")[1]
    assert "Sat 12 Dec" in out and "Where do they live?" not in out
    assert "NO LAW A" in run(HEAD + "A,data-request,brazil,2026-10-28T10:00,,\n")[1]


def test_sample_and_exit_code():
    rc, out = run((S / "tickets.csv").read_text(encoding="utf-8"))
    assert rc == 0 and "0 late" in out
    assert "1 working day    kept 21 of 22" in out and 'We answer within 1 working day."' in out
    assert "27 came in, 20 were solved. The pile grew by 7" in out
    rc, out = run((S / "tickets.csv").read_text(encoding="utf-8"), now="2026-11-04T09:00")
    assert rc == 1 and "LATE   T-127" in out


def test_few_replies_promise_nothing():
    out = run(HEAD + "A,question,,2026-10-28T10:00,2026-10-28T11:00,2026-10-28T11:00\n")[1]
    assert "Too early to promise" in out and "contact page" not in out and "Nothing waits" in out


def test_empty_and_missing_column():
    assert run("")[0] == 2
    assert run(HEAD)[0] == 2
    rc, out = run("id,received\nA,2026-10-28T10:00\n")
    assert rc == 2 and 'no column "kind"' in out


def test_a_row_it_cannot_read_is_named():
    rc, out = run(HEAD + 'A,question,,03/04/2026,,\n"B, ""the big one""",question,,2026-11-02T08:00,,\nC,question,,2026-10-05T10:00,2026-10-04T10:00,\n')
    assert rc == 1 and 'NOT READ  A: "03/04/2026"' in out and 'B, "the big one"' in out and "NOT READ  C: first reply is before" in out
    assert run(HEAD + "A,question,,yesterday,,\n")[0] == 2


def test_an_unknown_kind_is_never_quiet():
    out = run(HEAD + "A,angry,,2026-11-02T08:00,,\n")[1]
    assert 'SORT   A: kind "angry"' in out and "first reply by" in out


def test_an_address_is_not_printed():
    assert "@" not in run(HEAD + "ann" + "@" + "example.com,question,,2026-11-02T08:00,,\n")[1]


def test_offsets_need_a_zone_and_are_turned():
    text = HEAD + "A,urgent,,2026-11-02T06:00:00Z,,\n"
    assert run(text)[0] == 2
    assert "Mon 2 Nov 15:30" in run(text, "--zone", "Asia/Kolkata", now="2026-11-02T12:00")[1]


def test_excel_and_other_headers():
    text = "Ticket ID;Type;Created at\nA;question;2026-11-02T08:00\n"
    for raw in (text.encode("utf-8-sig"), text.encode("utf-16")):
        assert "A  question, first reply by Mon 2 Nov 18:00" in run("", raw=raw)[1]


def test_own_clocks_and_bad_ones():
    with tempfile.TemporaryDirectory() as tmp:
        p = pathlib.Path(tmp, "c.csv")
        head = "kind,where,stage,amount,unit,what,rule,source\n"
        p.write_text(head + "any,,first reply,2,work hours,answer,your own promise,\n", encoding="utf-8")
        assert "by Mon 2 Nov 11:00" in run(HEAD + "A,question,,2026-11-02T08:00,,\n", "--clocks", str(p))[1]
        p.write_text(head + "any,,first reply,\"1,234.50\",weeks,answer,x,\n", encoding="utf-8")
        assert run(HEAD + "A,question,,2026-11-02T08:00,,\n", "--clocks", str(p))[0] == 2


def test_a_clock_in_hours_never_moves_to_a_day_before():
    text = HEAD + "A,data-leak,eu,2026-12-31T22:00,2026-12-31T22:10,\n"
    out = run(text, "--holidays", "2027-01-01", now="2027-01-01T10:00")[1]
    assert "NOW    A" in out and "by Sun 3 Jan 22:00" in out and "31 Dec" not in out


def test_a_ticket_from_the_future_is_not_read():
    rc, out = run(HEAD + "A,question,,2026-11-02T08:00,,\nB,question,,2026-11-05T08:00,,\n")
    assert rc == 1 and "NOT READ  B: it arrives after --now" in out and "1 open" in out


def test_uk_and_india_have_clocks_and_another_place_is_said_plainly():
    """A blind reader of 2026-12-31: a deletion request from the UK only got "look it up"."""
    for name in ("uk", "UK", "GB", "United Kingdom"):
        out = run(HEAD + f"A,data-request,{name},2026-10-28T10:00,2026-10-28T11:00,\n")[1]
        assert "done by Fri 27 Nov 18:00 (Sat 28 Nov is a day off)" in out and "gov.uk" in out and "NO LAW" not in out, out
    out = run(HEAD + "A,data-request,India,2026-10-28T10:00,2026-10-28T11:00,\n")[1]
    assert "done by Tue 26 Jan" in out and "may not bind you yet" in out and "NO LAW" not in out, out
    out = run(HEAD + "A,data-leak,india,2026-11-02T08:00,,\n")[1]
    assert "Mon 2 Nov 14:00" in out and "CERT-In" in out, out
    out = run(HEAD + "A,data-request,Brazil,2026-10-28T10:00,,\n")[1]
    assert 'NO LAW A: "brazil" is not in clocks.csv, so no legal date was counted' in out, out
    out = run(HEAD + "A,intimate-image,india,2026-10-28T10:00,,\n")[1]
    assert 'NO LAW A: clocks.csv has no legal clock for intimate-image in "india", so no legal date was counted' in out, out


def test_a_place_far_away_does_not_shorten_a_blank_one():
    out = run(HEAD + "A,data-leak,,2026-11-02T08:00,,\n")[1]
    assert "GDPR Art. 33" in out and "CERT-In" in out, out


def test_california_keeps_the_clocks_of_the_whole_us():
    out = run(HEAD + "A,intimate-image,california,2026-11-02T08:00,2026-11-02T08:10,\nB,unsubscribe,California,2026-10-28T10:00,,\n")[1]
    assert "NOW    A" in out and "by Wed 4 Nov 08:00" in out and "B  unsubscribe, done by Wed 11 Nov" in out and "NO LAW" not in out, out
    assert "NO LAW A" in run(HEAD + "A,data-request,us,2026-10-28T10:00,,\n")[1]  # the other way round does not hold


def test_a_reply_from_the_future_does_not_close_a_deadline():
    for cells in ("2026-10-05T11:00,2027-10-06T10:00", "2027-10-05T11:00,"):
        rc, out = run(HEAD + f"A,data-request,eu,2026-10-05T10:00,{cells}\nB,question,,2026-11-02T08:00,,\n")
        assert rc == 1 and "NOT READ  A: " in out and "is after --now" in out, out
