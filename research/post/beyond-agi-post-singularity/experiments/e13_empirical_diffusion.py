"""E13 - Empirical frontier capability gap between open-weight and closed models.

Data: Epoch AI official benchmarked_models.csv (data/raw/epoch_benchmarked_models.csv; sha256 in
data/sources.json). Outputs the horizontal (time) lag distribution over a daily grid, sensitivity to
window and to the definition of "open", the vertical (ECI-point) gap, and a crude curvature check.
No bootstrap interval is reported: a naive bootstrap of a running maximum is inconsistent.
Evidence type: empirical estimate (descriptive, not causal).
"""
from pathlib import Path
import numpy as np
from _common import save, ROOT
from post_singularity import empirical as em
from post_singularity import advantage as av

CONFIG = {"data": "data/raw/epoch_benchmarked_models.csv", "window_start": "2024-01-01", "window_end": "2025-09-29",
          "n_boot": 500, "seed": 13, "r": 0.01}


def run():
    df = em.load_eci(str(ROOT / CONFIG["data"]))
    lag_events = em.horizontal_lag(df)
    daily = em.daily_lag_series(df, CONFIG["window_start"], CONFIG["window_end"])
    windows = {}
    for ws, we in (("2024-01-01", "2025-09-29"), ("2024-01-01", "2024-12-31"), ("2025-01-01", "2025-09-29"), ("2023-06-01", "2025-09-29")):
        dl = em.daily_lag_series(df, ws, we)["lag_months"]
        windows[f"{ws}..{we}"] = {"mean": float(dl.mean()), "median": float(dl.median()), "q10": float(dl.quantile(0.1)), "q90": float(dl.quantile(0.9))}
    boot = {"mean_lag": float(daily["lag_months"].mean()), "median_lag": float(daily["lag_months"].median())}
    # robustness: exclude non-commercial open weights
    df_strict = df[~df["accessibility"].str.contains("non-commercial|restricted use")]
    daily_strict = em.daily_lag_series(df_strict, CONFIG["window_start"], CONFIG["window_end"])
    trend_closed = em.frontier_trend(df, "closed")
    trend_open = em.frontier_trend(df, "open")
    mean_lag = boot["mean_lag"]
    # what a lag implies (and does not imply) for the model's lambda
    lam_equiv = av.equivalent_diffusion_rate_for_lag(mean_lag, CONFIG["r"])
    lam_naive = np.log(2) / mean_lag
    fo = em.frontier(df, "open"); fc = em.frontier(df, "closed")
    # Epoch-style vertical gap: mean ECI difference between frontiers on a daily grid
    import pandas as pd
    days = pd.date_range(CONFIG["window_start"], CONFIG["window_end"], freq="D")
    def on_grid(f):
        s_ = f.set_index("release_date")["frontier"]
        return s_.reindex(s_.index.union(days)).sort_index().ffill().reindex(days)
    vgap = (on_grid(fc) - on_grid(fo)).dropna()
    vertical_gap = float(vgap.mean())
    slope_window = float(np.polyfit((days - days[0]).days.values / 30.4375, on_grid(fc).values, 1)[0])
    save("e13", "frontier_lag", {
        "n_models": len(df), "n_open": int((df.group == "open").sum()), "n_closed": int((df.group == "closed").sum()),
        "date_range": [str(df.release_date.min().date()), str(df.release_date.max().date())],
        "open_frontier": {"date": fo.release_date.dt.strftime("%Y-%m-%d").tolist(), "eci": fo.frontier.tolist()},
        "closed_frontier": {"date": fc.release_date.dt.strftime("%Y-%m-%d").tolist(), "eci": fc.frontier.tolist()},
        "lag_events": {"date": lag_events.date.dt.strftime("%Y-%m-%d").tolist(), "lag_months": lag_events.lag_months.tolist()},
        "daily": {"date": daily.date.dt.strftime("%Y-%m-%d").tolist()[::7], "lag_months": daily.lag_months.tolist()[::7]},
        "summary": boot, "window_sensitivity": windows, "last_open_release": str(df[df.group=="open"].release_date.max().date()), "vertical_gap_eci_mean": vertical_gap, "closed_slope_eci_per_month_window": slope_window,
        "vertical_gap_in_months": vertical_gap / slope_window, "mean_lag_unrestricted_open_only": float(daily_strict.lag_months.mean()), "median_lag_unrestricted_open_only": float(daily_strict.lag_months.median()),
        "lag_quantiles": {"q10": float(daily.lag_months.quantile(0.1)), "q50": float(daily.lag_months.median()), "q90": float(daily.lag_months.quantile(0.9)), "max": float(daily.lag_months.max())},
        "trend_closed": trend_closed, "trend_open": trend_open,
        "lambda_if_lag_were_half_life": lam_naive, "lambda_equivalent_pv_rectangle": lam_equiv,
        "caveat": "Lag is a capability-equivalence delay on a modelled index; not a diffusion half-life or exclusive-value duration."},
        CONFIG, "empirical_estimate")
    return boot, trend_closed, daily_strict.lag_months.mean(), lam_naive, lam_equiv


if __name__ == "__main__":
    print(run())
