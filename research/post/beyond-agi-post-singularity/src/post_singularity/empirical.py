"""Empirical frontier lag between open-weight and closed models (E13, F14).

Data: Epoch AI's official 'benchmarked_models.csv' (ECI scores), downloaded 2026-12-02
(sha256 recorded in data/sources.json). Model versions are rows; the frontier is the running
maximum over all versions released on or before each date.

Definitions:
    open frontier   O(t) = max ECI among open-weight models released on or before t
    closed frontier C(t) = max ECI among API / hosted models released on or before t
    horizontal lag  lag(t) = t - min{ s : C(s) >= O(t) }   (months)
The lag is a capability-equivalence delay. It is not a diffusion half-life, not the duration of
exclusive economic value, and not a measure of operational adoption.
"""
from __future__ import annotations

from typing import Dict, Optional

import numpy as np
import pandas as pd

DAYS_PER_MONTH = 30.4375


def load_eci(path: str) -> pd.DataFrame:
    df = pd.read_csv(path)
    if "ECI" in df.columns:  # official Epoch schema
        df = df.rename(columns={"Model": "model_name", "Version release date": "release_date",
                                "Model accessibility": "accessibility", "ECI": "eci_score"})
        df = df[["model_name", "release_date", "accessibility", "eci_score"]]
    df["release_date"] = pd.to_datetime(df["release_date"])
    df = df.dropna(subset=["eci_score"])
    acc = df["accessibility"].str.lower()
    df["group"] = np.where(acc.str.startswith("open weights"), "open",
                           np.where(acc.str.contains("api|hosted"), "closed", "other"))
    return df[df["group"] != "other"].sort_values("release_date").reset_index(drop=True)


def frontier(df: pd.DataFrame, group: str) -> pd.DataFrame:
    d = df[df["group"] == group].groupby("release_date")["eci_score"].max().sort_index()
    return d.cummax().rename("frontier").reset_index()


def horizontal_lag(df: pd.DataFrame, start: Optional[str] = None) -> pd.DataFrame:
    """Lag in months at each open-frontier date (only dates where the open frontier is matched by the closed one)."""
    o = frontier(df, "open")
    c = frontier(df, "closed")
    rows = []
    for _, row in o.iterrows():
        t, level = row["release_date"], row["frontier"]
        reached = c[c["frontier"] >= level]
        if reached.empty:
            rows.append({"date": t, "open_frontier": level, "lag_months": np.nan, "open_ahead": True})
            continue
        s = reached["release_date"].iloc[0]
        lag = (t - s).days / DAYS_PER_MONTH
        rows.append({"date": t, "open_frontier": level, "lag_months": max(lag, 0.0), "open_ahead": lag < 0})  # lag < 0 flagged, not hidden
    out = pd.DataFrame(rows)
    if start:
        out = out[out["date"] >= pd.Timestamp(start)]
    return out.reset_index(drop=True)


def daily_lag_series(df: pd.DataFrame, start: str, end: str) -> pd.DataFrame:
    """Lag evaluated on a daily grid: for each day, how long ago the closed frontier first reached
    the current open frontier. Averaging over days avoids over-weighting dates with many releases."""
    o = frontier(df, "open").set_index("release_date")["frontier"]
    c = frontier(df, "closed")
    days = pd.date_range(start, end, freq="D")
    o_daily = o.reindex(o.index.union(days)).sort_index().ffill().reindex(days)
    lags = []
    for t, level in o_daily.items():
        reached = c[c["frontier"] >= level]
        # reached.empty means the open frontier is ahead of every closed model: recorded as NaN (flagged), not 0
        lags.append(np.nan if reached.empty else (t - reached["release_date"].iloc[0]).days / DAYS_PER_MONTH)
    return pd.DataFrame({"date": days, "open_frontier": o_daily.values, "lag_months": lags})


def bootstrap_mean_lag(df: pd.DataFrame, start: str, end: str, n_boot: int, seed: int) -> Dict[str, float]:
    """Model-level bootstrap (resample models with replacement) of the day-averaged lag."""
    rng = np.random.default_rng(seed)
    base = daily_lag_series(df, start, end)["lag_months"].mean()
    vals = []
    for _ in range(n_boot):
        idx = rng.integers(0, len(df), len(df))
        s = daily_lag_series(df.iloc[idx], start, end)["lag_months"].mean()
        if np.isfinite(s):
            vals.append(s)
    vals = np.array(vals)
    return {"mean_lag": float(base), "boot_mean": float(vals.mean()), "ci_low": float(np.quantile(vals, 0.025)),
            "ci_high": float(np.quantile(vals, 0.975)), "n_valid": int(len(vals))}


def frontier_trend(df: pd.DataFrame, group: str = "closed") -> Dict[str, float]:
    """Descriptive linear vs quadratic fit of frontier ECI on time (years). NOT a test: the running
    maximum is a step function with strongly autocorrelated residuals, so the AIC comparison carries
    no inferential weight. Reported only to document the shape on the ECI scale."""
    f = frontier(df, group)
    t0 = f["release_date"].min()
    yrs = (f["release_date"] - t0).dt.days.values / 365.25
    y = f["frontier"].values
    lin = np.polyfit(yrs, y, 1)
    quad = np.polyfit(yrs, y, 2)
    rss_l = float(np.sum((np.polyval(lin, yrs) - y) ** 2))
    rss_q = float(np.sum((np.polyval(quad, yrs) - y) ** 2))
    n = len(y)
    aic_l = n * np.log(rss_l / n) + 2 * 2
    aic_q = n * np.log(rss_q / n) + 2 * 3
    return {"slope_per_year": float(lin[0]), "quad_coef": float(quad[0]), "aic_linear": float(aic_l),
            "aic_quadratic": float(aic_q), "n_points": int(n)}
