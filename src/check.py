"""Check the published figures against the raw files, without using build.py.

Run:  python src/check.py
"""
import sys

from checklib import claims, expect, finish, headline, opening, points_match, read

CODES = {"sent": "BX.TRF.PWKR.CD.DT", "aid": "DT.ODA.ODAT.CD", "fdi": "BX.KLT.DINV.CD.WD", "debt": "DT.TDS.DECT.CD"}


def main():
    """Run every check."""
    head, data = opening()
    raw = {key: {c: {y: v for y, v in line.items() if y >= 2000} for c, line in read(code).items()} for key, code in CODES.items()}
    points_match(data, {key: (table, 1e9) for key, table in raw.items()}, 3)

    def group(year):
        return [c for c in data["countries"] if all(year in raw[k].get(c, {}) for k in raw)]

    def total(key, year, members):
        return sum(raw[key][c][year] for c in members) / 1e9

    now = group(2023)
    then = [c for c in group(2013) if c in now]
    largest = {c: max(("sent", "aid", "fdi"), key=lambda k: raw[k][c][2023]) for c in now}
    africa = [c for c in now if data["countries"][c]["region"] == "SSF"]
    sent, aid, fdi = (total(k, 2023, now) for k in ("sent", "aid", "fdi"))
    expect({row[0] for row in data["compared"]} == set(now), "the dashboard compares the same countries")
    expect(all(abs(v - raw[k][row[0]][2023] / 1e9) < 0.00051 for row in data["compared"] for k, v in zip(CODES, row[1:])), "compared figures match the raw files")
    expect(sent > aid + fdi, "money sent home is larger than aid and investment together")
    headline(head, {
        "year": max(y for c in data["countries"] for y in raw["aid"].get(c, {})), "before": 2013, "countries": len(now), "same": len(then),
        "sent": sent, "aid": aid, "fdi": fdi, "others": aid + fdi, "share": 100 * sent / (sent + aid + fdi),
        "sent_before": total("sent", 2013, then), "fdi_before": total("fdi", 2013, then),
        "first_sent": sum(v == "sent" for v in largest.values()), "first_aid": sum(v == "aid" for v in largest.values()), "first_fdi": sum(v == "fdi" for v in largest.values()),
        "africa_countries": len(africa), "africa_first_aid": sum(largest[c] == "aid" for c in africa),
        "debt_over_aid": sum(raw["debt"][c][2023] > raw["aid"][c][2023] for c in now),
        **{f"kenya_{k}": raw[k]["KEN"][2023] / 1e9 for k in CODES},
    }, {k: 0.51 for k in ("sent", "aid", "fdi", "others", "share", "sent_before", "fdi_before")})
    claims(f"across {head['countries']} low- and middle-income countries, money sent home from abroad (${head['sent']} billion) was worth more than "
           f"foreign aid and foreign investment together (${head['others']} billion) in {head['year']}.")
    return finish()


if __name__ == "__main__":
    sys.exit(main())
