# Project material — Demand Forecasting Dashboard

**Course:** Data Science & Analytics · **Lesson 6:** Time-Series Forecasting & Anomaly Detection
**Project:** *Demand Forecasting Dashboard for a Retailer*

## What this is
`daily_sales_3y_50sku.csv` is the supplied dataset from the brief
("Download the supplied dataset — we provide a CSV of 3 years × 50 SKUs × daily sales").
It is realistic retail demand: strong **weekly** and **yearly** seasonality, a mild upward
**trend**, occasional **promotions**, some **missing days**, and a few genuine **anomalies**
in the most recent two weeks.

## File
| File | Rows | Span | Size |
|------|------|------|------|
| `daily_sales_3y_50sku.csv` | 53,974 | 2022-01-01 → 2024-12-31 (1,096 days) | ~1.8 MB |

## Columns
| Column | Type | Meaning |
|--------|------|---------|
| `date` | date (`YYYY-MM-DD`) | Sales day |
| `sku` | string | `SKU-001` … `SKU-050` |
| `category` | string | One of: Beverages, Snacks, Household, Personal Care, Electronics |
| `units` | integer ≥ 0 | Units sold that day for that SKU |
| `on_promo` | 0/1 | Whether the SKU was on promotion that day |

## Structure you should discover during profiling
- **50 SKUs** in three volume cohorts: fast movers (`SKU-001`–`010`), mid (`011`–`035`), slow (`036`–`050`). Choose your method per cohort — the `MODEL_CARD.md` deliverable asks you to justify this.
- **Seasonality:** weekend uplift (weekly) + a Q4 peak (yearly).
- **Missing days:** ~1.5% of SKU-days are absent (reporting gaps) — you must handle these, not assume a dense index.
- **Promotions:** ~2,100 promo rows cause demand spikes; `on_promo` explains them (useful as a Prophet regressor — see the stretch goal).
- **Anomalies:** a small number of unexplained spikes/drops were injected into the **last 14 days** for **8 SKUs** (with `on_promo = 0`, so they are *not* explained by a promotion). Your rolling-window anomaly detector should surface these.

## Notes
- Splits must be **temporal** — never shuffle. Backtest on the last 28 days; report **MASE** and **sMAPE** per cohort (not a single global RMSE).
