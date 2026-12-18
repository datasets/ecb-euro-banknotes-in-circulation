Euro banknotes in circulation were worth €1.6 trillion in October 2026, seven times the €220 billion of January 2002, yet cards overtook cash in euro-area shops in 2026 (45% of payments against 44%). Monthly ECB data on the nominal value of euro banknotes outstanding, from January 2002 to October 2026, with a separate table of cash and card shares of point-of-sale payments in five ECB surveys.

## What stands out

Euro banknotes in circulation were worth €1.6 trillion in October 2026, up 26% from December 2019. Yet cash’s share of point-of-sale transactions fell from 72% in 2019 to 44% in the 2026 ECB survey. Banknotes outstanding and payments made measure different things: notes can be saved, held abroad or held by banks, while cash payments also include coins.

The €50 note accounts for about 48% of the value outstanding in October 2026. October was below the July 2026 high of €1.64 trillion.

## Data

| File | Coverage | Measures |
|---|---|---|
| `data/monthly-total.csv` | 298 months, January 2002–October 2026 | Month-end value of all euro banknotes, euros |
| `data/monthly-denominations.csv` | 2,086 rows, seven denominations each month | Month-end value by €5, €10, €20, €50, €100, €200 and €500 denomination, euros |
| `data/payment-shares.csv` | 2016, 2019, 2022, 2024, 2026 | Cash and card shares of POS transactions by number, percent |

## Method and limitations

Banknote data are ECB BKN series `M.U2.NC10.B.[denomination].AS.S.E`: euro area with changing composition, net circulation, banknotes, all design series, stocks, euro-denominated. Source values are in thousands of euros; `value_eur` multiplies them by 1,000 without rounding. All seven denomination values sum exactly to the reported total in every month. Values are nominal and not seasonally adjusted; they are not adjusted for inflation or euro-area enlargement.

The stock counts euro notes issued less those returned to national central banks. It does not locate the notes, identify their owner or measure how often they are used. It includes notes held outside the euro area and differs from monetary statistics that subtract banks’ vault cash. Coins are excluded from the stock series.

Payment shares are transcribed from Chart 5a in [ECB SPACE 2026](https://www.ecb.europa.eu/stats/ecb_surveys/space/html/ecb.space2026.en.html). They measure the number of point-of-sale transactions, not the value spent. Cash includes coins; card payments and cash are not exhaustive categories. Other methods are omitted, and the published percentages are rounded. Survey years are not monthly or full-calendar-year measurements. The 2026 survey collected observations in September–November 2025 and March–May 2026. Euro-area membership and survey composition change across waves.

## Upkeep and reproduction

This is a frozen snapshot retrieved on 10 December 2026. It is not automatically refreshed. Run `python3 scripts/build.py` to regenerate the CSVs from the archived ECB API response and payment-chart transcription, with no network access. The build checks source units, dimensions, observation counts and every monthly denomination sum. A workflow checks the dataset on push.

## Source and licence

Source: European Central Bank, [banknotes and coins circulation](https://www.ecb.europa.eu/stats/policy_and_exchange_rates/banknotes+coins/circulation/html/index.en.html), [BKN API download](https://data-api.ecb.europa.eu/service/data/BKN/M.U2.NC10.B..AS.S.E?startPeriod=2002-01&format=csvdata), and [SPACE 2026](https://www.ecb.europa.eu/stats/ecb_surveys/space/html/ecb.space2026.en.html). The source data can be obtained free of charge from the ECB.

Underlying ECB observations remain subject to the [ECB’s own reuse terms](https://www.ecb.europa.eu/services/using-our-site/disclaimer/html/index.en.html), which require accurate reproduction, source acknowledgement and disclosure of modifications, with additional conditions for paid redistribution. The ECB does not state a Creative Commons licence for these data. Our changes are selection, tabulation, conversion from thousands of euros to euros, chart transcription, and the calculations described above.

Only this package’s original compilation and documentation are offered under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). That licence does not replace the ECB terms on the underlying observations. See `LICENSE.md` and `PROVENANCE.md` for scope and retrieval details.
