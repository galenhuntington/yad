#! /usr/bin/env python3

from sys import argv, exit
from datetime import date

def diff(d1, d2):
    if d2 < d1: (d1, d2) = (d2, d1)
    after = (d1.month, d1.day) > (d2.month, d2.day)
    try:
        d1a = d1.replace(year=d2.year-after)
    except ValueError:
        d1a = d1.replace(year=d2.year-after, day=28)
    years = d2.year - d1.year - after
    return {
        "years": years,
        "adj": (d1a.toordinal() - d1.toordinal()) - (years * 12053 + 16) // 33,
        "days": (d2 - d1a).days
    }

def parse(s):
    (y, m, d) = s.split("-")
    return date(int(y), int(m), int(d))

def as_unicode(diff):
    s = ""
    if diff['years'] > 0:
        s = f"{diff['years']}"
        # in this range, adj is from -2 to +3
        s += ["y\u030F", "ỳ", "y", "ý", "y\u030B", "y\u1ACB"][diff['adj']+2]
    if not s or diff['days'] > 0:
        if s: s += " "
        s += f"{diff['days']}d"
    return s

def tests():
    assert diff(date(1875,2,21), date(1997,8,4)) == {'years': 122, 'adj': 0, 'days': 164}
    assert diff(date(1904,2,28), date(1919,3,5)) == {'years': 15, 'adj': 0, 'days': 5}
    assert diff(date(1904,2,29), date(1919,3,5)) == {'years': 15, 'adj': -1, 'days': 5}
    assert diff(date(1986,4,10), date(2061,7,29)) == {'years': 75, 'adj': 1, 'days': 110}
    assert diff(date(4497,1,1), date(304,1,1)) == {'years': 4193, 'adj': 3, 'days': 0}

if __name__ == "__main__":
    # tests()
    raw = False
    if len(argv) < 2:
        print(f"Usage: {argv[0]} [--raw] YYYY-MM-DD [YYYY-MM-DD]")
        exit(1)
    if argv[1] == "--raw":
        argv.pop(1)
        raw = True
    d1 = parse(argv[1])
    d2 = parse(argv[2]) if len(argv) == 3 else date.today()
    diff = diff(d1, d2)
    print(diff if raw else as_unicode(diff))

