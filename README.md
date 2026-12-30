# Index-Pairs-Research
Statistical arbitrage research by **Eshaan Kumar** · [Research portfolio](https://k23eshaan-art.github.io/quant-research/)

## Index pairs under the microscope

**Can a pairs strategy lose less simply by trading less?** In a matched simulation, a re-entry filter cut trade count by 37.7% and total loss by 34.8%. The average loss per completed pair **increased by 4.6%**. The win rate rose at the same time.

This research note examines short-horizon index CFD pairs in MetaTrader 5 Strategy Tester. It grew out of a collaborative research session with Skydive. All results are retrospective simulations. No live performance is reported.

## 1. Count a pair once

One round trip contains two opening fills and two closing fills. We grouped consecutive fills, checked that both instruments opened in opposite directions and closed with matching quantities, then summed realized profit, commissions and swap across the four fills. Each report reconciled to its reported net result.

| Sample | Rule | Pairs | Positive pairs | Win rate | Net loss index | Loss per pair index |
|---|---|---:|---:|---:|---:|---:|
| A | Baseline | 329 | 105 | 31.91% | 100.00 | 100.00 |
| A | Re-entry filter | 205 | 74 | 36.10% | 65.174 | 104.60 |
| B | Baseline | 179 | 77 | 43.02% | — | — |

The two indices each set the sample A baseline to 100. Lower is better. The index measures relative loss, with no account balances or currency amounts. Sample B covers a different period. Its filtered run had summary statistics only, so it is excluded from the fill comparison.

**713 reconstructed round trips across three reports include repeated opportunities.** Matching on both opening fills (time, instrument, side, volume and price) identified 170 shared entries in A. These had identical aggregate net results across the two variants. The baseline alone took 159 entries and the filtered rule alone took 35. Filtering changes later opportunities as well as skipping some entries.

| Sample A entry group | Pairs | Positive | Loss units |
|---|---:|---:|---:|
| Shared | 170 | 61 | 51.99 |
| Baseline only | 159 | 44 | 48.01 |
| Filter only | 35 | 13 | 13.19 |

Loss units use the same total-loss baseline as above. Components are rounded independently. The filter eliminated all 27 same-second re-entries observed in the baseline. Both exclusive groups lost money in aggregate.

## 2. Separate signal strength from trading frequency

We varied entry selectivity and the holding limit in a three-by-three grid across two previously examined samples. **All 18 runs lost money.** At each fixed holding limit, stricter entry criteria reduced reported leg count and total loss in both samples. The average result per leg sometimes worsened.

The direction reversed across samples. Moving from the loosest entry setting to the strictest increased loss per leg by 25.0–29.6% across the three holding limits in A. It decreased loss per leg by 40.2–51.9% in B. Picking a setting on total loss alone would hide this disagreement.

For example, in sample A at the shortest holding limit, the strictest setting retained 37.4% of the trades and 47.2% of the loss. The loss per leg rose by about 26%. The [aggregate data](sweep.csv) retain the ordering of settings. Each sample uses its own least selective, shortest-hold run as the loss baseline.

## 3. Why the exit data can mislead

| Sample and rule | Closed before time limit | At or beyond limit | Net sign before / later |
|---|---:|---:|---|
| A baseline | 127 | 202 | negative / negative |
| A filtered | 67 | 138 | negative / negative |
| B baseline | 62 | 117 | negative / positive |

Duration is measured from the first entry to the last close. It cannot identify which exit condition fired. A position can reach the time limit only if it survives earlier exit conditions. Using its eventual lifetime to decide whether to enter would introduce look-ahead bias. A fair exit comparison would follow the **same entries** to several fixed horizons, including entries that the original rule closed early.

## 4. Co-movement screens

We matched 15-minute close timestamps at both ends of each interval, excluded the forming bar, and removed overnight returns and gaps. Each row reports the correlation of log returns and the regression slope of the first instrument on the second.

| Index pair | Earlier n | Later n | Earlier r | Later r | Earlier slope | Later slope |
|---|---:|---:|---:|---:|---:|---:|
| US100 / US500 | 128 | 148 | 0.9471 | 0.8369 | 1.3298 | 1.2632 |
| US30 / US500 | 128 | 148 | 0.8816 | 0.8381 | 0.7620 | 0.7890 |
| FRA40 / EU50 | 147 | 148 | 0.9243 | 0.8942 | 0.7617 | 0.8481 |

All three correlations fell. On the European pair, the slope rose as correlation fell. This can happen because slope equals correlation times the ratio of return standard deviations. Neither quantity tells us how often a divergence subsequently closes. The European snapshot ended earlier than the US snapshots. These short screens were separate from the US100 / US500 one-minute strategy simulations.

## 5. Interpretation and next experiment

The simulation estimated a rolling relationship between log prices from earlier closed bars and measured the next closed bar's deviation. The model stayed fixed during each position. The modified rule required the deviation to return inside the entry band before another breach could qualify. A fitted residual can shrink even when execution at available bid and ask prices loses money.

The reports used 100 ms simulated delay. We could not independently certify real-tick coverage on both instruments or separate the full cost of crossing spreads from price movement. The two time windows have unequal lengths. Neither serves as an untouched holdout. No significance claim is made.

For the next test, freeze the entry list and sizing before comparing exits. Record executable quotes for both legs at each horizon, measure gross and net results separately, and retain missing or stale quotes as explicit failures. Evaluate by trading day across chronological folds. Reserve a final period before choosing any thresholds.

## Research context

- [Gatev, Goetzmann & Rouwenhorst (1999)](https://www.nber.org/papers/w7032) match equities using distance between normalized price paths. Our return screens answer a different question about short-window co-movement.
- [Rad, Low & Faff (2016)](https://doi.org/10.1080/14697688.2016.1164337) compare distance, cointegration and copula strategies with time-varying costs. That distinction motivates reporting turnover alongside net results.
- [Tadi & Kortchemski (2021)](https://arxiv.org/abs/2109.10662) investigate dynamic cointegration and half-life estimation in cryptocurrency markets. Transfer to intraday index CFDs needs separate validation.

## Check the arithmetic

Run `python verify.py` with Python 3.9 or newer. The script uses the standard library and the published aggregates only. It checks the pair counts, overlap, loss decomposition, duration totals and grid comparisons. It cannot recreate the underlying market simulation. Raw quotes, execution records, proprietary parameters and trading software are excluded.

## License

The public release is licensed under the [GNU General Public License v3.0](LICENSE).
