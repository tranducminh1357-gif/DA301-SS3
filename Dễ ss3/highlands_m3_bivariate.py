import math
import pandas as pd
import numpy as np

ORD_PATH = r"c:\Users\Admin\Documents\DA301\datasets_s03\highlands_store_orders.csv"
WTH_PATH = r"c:\Users\Admin\Documents\DA301\datasets_s03\highlands_daily_weather.csv"
OUT_CSV = r"c:\Users\Admin\Documents\DA301\datasets_s03\highlands_m3_bivariate_summary.csv"

df_ord = pd.read_csv(ORD_PATH)
df_wth = pd.read_csv(WTH_PATH)

df_ord["record_date"] = pd.to_datetime(df_ord["order_timestamp"]).dt.strftime("%Y-%m-%d")

# 1. Weather summary (93 rows)
print("=== WEATHER SUMMARY (93 rows) ===")
print(df_wth.groupby("region")[["avg_temperature_c", "rainfall_mm", "peak_footfall_index"]].mean().round(2).to_string())

def pearson_with_p(x, y):
    x = np.asarray(x, dtype=float)
    y = np.asarray(y, dtype=float)
    n = len(x)
    r = float(np.corrcoef(x, y)[0, 1])
    # t-statistic for Pearson r (df = n - 2)
    t_stat = r * math.sqrt((n - 2) / max(1e-12, 1 - r * r))
    # Normal approx or scipy if available
    try:
        from scipy import stats
        r_sp, p_val = stats.pearsonr(x, y)
        return float(r_sp), float(p_val), n
    except ImportError:
        # two-tailed approx
        p_approx = math.erfc(abs(t_stat) / math.sqrt(2))
        return r, p_approx, n

r_rain_foot, p_rain_foot, n_w = pearson_with_p(df_wth["rainfall_mm"], df_wth["peak_footfall_index"])
r_temp_foot, p_temp_foot, _ = pearson_with_p(df_wth["avg_temperature_c"], df_wth["peak_footfall_index"])
print(f"\nWeather (n={n_w}):")
print(f"  rainfall_mm vs peak_footfall_index       : r = {r_rain_foot:.4f}, p = {p_rain_foot:.2e}")
print(f"  avg_temperature_c vs peak_footfall_index : r = {r_temp_foot:.4f}, p = {p_temp_foot:.4f}")

# 2. Aggregate daily orders & daily weather (31 days in Oct 2024)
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

print(f"\n=== DAILY MERGED BIVARIATE ANALYSIS (n={len(df_merged)} days) ===")
print(f"Control Total Revenue: {df_merged['daily_revenue_vnd'].sum():,.0f} VND | Units: {df_merged['daily_units'].sum()}")

pairs = [
    ("avg_temp_c", "daily_revenue_vnd", "Nhiệt độ TB vs Doanh thu ngày"),
    ("avg_temp_c", "daily_units", "Nhiệt độ TB vs Sản lượng ngày"),
    ("avg_temp_c", "Freeze", "Nhiệt độ TB vs Doanh thu Freeze"),
    ("avg_temp_c", "Tea", "Nhiệt độ TB vs Doanh thu Tea"),
    ("avg_temp_c", "Traditional Coffee", "Nhiệt độ TB vs Doanh thu Traditional Coffee"),
    ("avg_rain_mm", "daily_revenue_vnd", "Lượng mưa TB vs Doanh thu ngày"),
    ("avg_footfall", "daily_revenue_vnd", "Chỉ số Footfall vs Doanh thu ngày"),
]

for x_col, y_col, label in pairs:
    r, p, n = pearson_with_p(df_merged[x_col], df_merged[y_col])
    print(f"  {label:42s}: r = {r:+.4f}, p = {p:.4f} (n={n})")

print("\n=== WEEKDAY vs WEEKEND COMPARISON ===")
wk = df_merged.groupby("is_weekend")[["daily_orders", "daily_units", "daily_revenue_vnd", "avg_footfall"]].mean().round(2)
print(wk.to_string())

