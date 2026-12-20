# SDG 17: Who sends more money: family, donors or investors?

An interactive dashboard on money sent home by people working abroad, foreign aid, foreign investment and debt payments. Part of a series with one project for each Sustainable Development Goal.

**Finding.** Family comes first: across 104 low- and middle-income countries, money sent home from abroad ($596 billion) was worth more than foreign aid and foreign investment together ($510 billion) in 2023.

![Two charts. Left: money sent home, aid and foreign investment in 104 countries in 2023, with money sent home the largest. Right: Kenya's flows since 2000, where money sent home has passed aid.](results/money_flows.png)

## Open the dashboard

Download the project and open `dashboard/index.html` in a browser. It needs no server and no internet connection. You can:

- guess how much of the money was sent home by relatives, then check
- follow four money flows in any country since 2000
- see which flow comes first in each region
- compare debt payments with aid, country by country

## Problem

SDG 17 asks countries to work together to pay for development. This project asks where the money from abroad really comes from, and how much goes back out in debt payments.

## Key findings

- In 2023, 104 low- and middle-income countries received $596 billion sent home from abroad, $136 billion in aid and $374 billion in foreign investment.
- Ten years earlier, in the 100 of these countries with figures for 2013, investment came to $636 billion and money sent home to $353 billion.
- Aid was the biggest of the three in 19 of 37 countries in Sub-Saharan Africa.
- Kenya received $4.2 billion from people abroad, $2.6 billion in aid and $0.6 billion in foreign investment. It paid $3.9 billion on foreign debt.
- In 70 of the 104 countries, debt payments were larger than aid.

## Data and ethics

| Series | Code | Original source |
|---|---|---|
| Money sent home (personal remittances received) | `BX.TRF.PWKR.CD.DT` | IMF |
| Net official development assistance received | `DT.ODA.ODAT.CD` | OECD |
| Foreign direct investment, net inflows | `BX.KLT.DINV.CD.WD` | IMF |
| Payments on foreign debt, total | `DT.TDS.DECT.CD` | World Bank |

Licence: CC BY 4.0, as stated in the World Bank's record for each series. Download date, web address and checksum for each file are in [`data/sources.json`](data/sources.json).

The data are national and regional figures, with no personal information. Limits to keep in mind:

- The comparison covers the 104 countries that report all four figures for 2023. Countries outside the World Bank's debt records, mostly high-income ones, are not included.
- Money sent home is hard to measure. Cash carried by hand or sent informally is often missing.
- These are three flows among many. Exports, bank loans and bond sales are not shown.
- Aid here includes grants and the net value of cheap loans.
- The flows reach different people: money sent home goes to households, while aid and debt payments mostly involve governments.
- There is no forecast here, only what has been reported.

## Methods

1. **One group, one year.** Countries with all four figures for 2023, the latest year with aid data. The same countries are used for every total.
2. **Biggest flow.** For each country, the largest of money sent home, aid and investment.
3. **No forecast.** These flows move with wars, prices and policy, which the data do not hold.

## Reproduce it

Python 3.13.

```
pip install -r requirements.txt
python src/build.py
python src/check.py
```

`build.py` rebuilds every table and the dashboard data from the files in `data/raw`. `check.py` recalculates the published figures with separate code and confirms they match. To refresh the data, run `python src/download_data.py` first; newer files will change the results. [`notebooks/main.ipynb`](notebooks/main.ipynb) walks through the analysis.

## Future improvements

- Adjust for prices and population.
- Add the cost of sending money home.

Author: Clarence Karanja
