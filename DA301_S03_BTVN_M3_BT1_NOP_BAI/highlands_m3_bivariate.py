import math
import os
import pandas as pd
import numpy as np

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
ORD_PATH = r"c:\Users\Admin\Documents\DA301\datasets_s03\highlands_store_orders.csv"
WTH_PATH = r"c:\Users\Admin\Documents\DA301\datasets_s03\highlands_daily_weather.csv"
OUT_CSV = os.path.join(BASE_DIR, "highlands_m3_bivariate_summary.csv")

df_ord = pd.read_csv(ORD_PATH)
df_wth = pd.read_csv(WTH_PATH)
df_ord["record_date"] = pd.to_datetime(df_ord["order_timestamp"]).dt.strftime("%Y-%m-%d")

def pearson_with_p(x, y):
    x = np.asarray(x, dtype=float)
    y = np.asarray(y, dtype=float)
    n = len(x)
    r = float(np.corrcoef(x, y)[0, 1])
    t_stat = r * math.sqrt((n - 2) / max(1e-12, 1 - r * r))
    try:
        from scipy import stats
        r_sp, p_val = stats.pearsonr(x, y)
        return float(r_sp), float(p_val), n
    except ImportError:
        p_approx = math.erfc(abs(t_stat) / math.sqrt(2))
        return r, p_approx, n

daily_ord = df_ord.groupby("record_date").agg(
    daily_orders=("order_id", "count"),
    daily_units=("quantity", "sum"),
    daily_revenue_vnd=("total_amount_vnd", "sum"),
).reset_index()

cat_daily = df_ord.pivot_table(
    index="record_date", columns="drink_category", values="total_amount_vnd", aggfunc="sum", fill_value=0
).reset_index()

daily_wth = df_wth.groupby("record_date").agg(
    avg_temp_c=("avg_temperature_c", "mean"),
    avg_rain_mm=("rainfall_mm", "mean"),
    avg_footfall=("peak_footfall_index", "mean"),
    is_weekend=("is_weekend", "max"),
).reset_index()

df_merged = daily_ord.merge(daily_wth, on="record_date", how="inner").merge(cat_daily, on="record_date", how="left")
df_merged.to_csv(OUT_CSV, index=False, encoding="utf-8-sig")

r_rain_foot, p_rain_foot, _ = pearson_with_p(df_wth["rainfall_mm"], df_wth["peak_footfall_index"])
r_temp_rev, p_temp_rev, _ = pearson_with_p(df_merged["avg_temp_c"], df_merged["daily_revenue_vnd"])
r_temp_coffee, p_temp_coffee, _ = pearson_with_p(df_merged["avg_temp_c"], df_merged["Traditional Coffee"])
print(f"Saved {OUT_CSV} ({len(df_merged)} rows)")
print(f"rain vs footfall: r={r_rain_foot:.4f}, p={p_rain_foot:.2e}")
print(f"temp vs revenue : r={r_temp_rev:.4f}, p={p_temp_rev:.4f}")
print(f"temp vs coffee  : r={r_temp_coffee:.4f}, p={p_temp_coffee:.4f}")

