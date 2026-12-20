"""Turn the raw World Bank files into the results tables and the dashboard data.

Run from anywhere:  python src/build.py
"""
import pandas as pd

import worldbank as wb

FLOWS = {"sent": "BX.TRF.PWKR.CD.DT", "aid": "DT.ODA.ODAT.CD", "fdi": "BX.KLT.DINV.CD.WD", "debt": "DT.TDS.DECT.CD"}
YEAR = 2023                # the latest year with aid figures
IN = ["sent", "aid", "fdi"]


def flows():
    """Each flow in billions of US dollars."""
    return {key: wb.load(code) / 1e9 for key, code in FLOWS.items()}


def compare(data, people, year):
    """Countries with every flow reported in one year, and the largest flow coming in."""
    table = pd.DataFrame({key: t[year] for key, t in data.items()}).reindex(people.index).dropna()
    table.insert(0, "region", people["region"])
    table.insert(0, "country", people["name"])
    table["biggest"] = table[IN].idxmax(axis=1)
    return table


def main():
    """Build everything."""
    data = flows()
    people = wb.countries(FLOWS["sent"])
    table = compare(data, people, YEAR)
    before = compare(data, people, YEAR - 10)
    before = before[before.index.isin(table.index)]
    totals, africa = table[IN].sum(), table[table["region"] == "SSF"]
    first = table["biggest"].value_counts()
    head = {
        "year": YEAR, "before": YEAR - 10, "countries": len(table), "same": len(before),
        "sent": round(totals["sent"]), "aid": round(totals["aid"]), "fdi": round(totals["fdi"]), "others": round(totals["aid"] + totals["fdi"]),
        "share": round(100 * totals["sent"] / totals.sum()),
        "sent_before": round(before["sent"].sum()), "fdi_before": round(before["fdi"].sum()),
        "first_sent": int(first["sent"]), "first_aid": int(first["aid"]), "first_fdi": int(first["fdi"]),
        "africa_countries": len(africa), "africa_first_aid": int((africa["biggest"] == "aid").sum()),
        "debt_over_aid": int((table["debt"] > table["aid"]).sum()),
        **{f"kenya_{key}": round(float(table.loc["KEN", key]), 1) for key in FLOWS},
    }
    recent = {key: t.loc[:, 2000:] for key, t in data.items()}
    wb.write_table("flows", table.round(3).rename_axis("code").reset_index())
    wb.publish(17, head, recent, people, 3, compared=table[[*IN, "debt"]].round(3).rename_axis("code").reset_index().to_numpy().tolist())
    return table


if __name__ == "__main__":
    main()
