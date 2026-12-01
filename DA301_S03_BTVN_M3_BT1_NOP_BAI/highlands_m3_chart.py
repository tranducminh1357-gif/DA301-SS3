import pandas as pd
import matplotlib.pyplot as plt

WTH_PATH = r"c:\Users\Admin\Documents\DA301\datasets_s03\highlands_daily_weather.csv"
MERGED_PATH = r"c:\Users\Admin\Documents\DA301\datasets_s03\highlands_m3_bivariate_summary.csv"
CHART_PATH = r"c:\Users\Admin\Documents\DA301\datasets_s03\highlands_m3_correlation_chart.png"

df_wth = pd.read_csv(WTH_PATH)
df_m = pd.read_csv(MERGED_PATH)

fig, axes = plt.subplots(1, 3, figsize=(15, 4.5))

# Plot 1: Rainfall vs Footfall (n=93)
axes[0].scatter(df_wth["rainfall_mm"], df_wth["peak_footfall_index"], alpha=0.7, color="#b22830")
axes[0].set_title("Rainfall vs Footfall Index (r = -0.8326)")
axes[0].set_xlabel("Rainfall (mm)")
axes[0].set_ylabel("Peak Footfall Index")
axes[0].grid(True, linestyle="--", alpha=0.4)

# Plot 2: Avg Temp vs Daily Revenue (n=31)
axes[1].scatter(df_m["avg_temp_c"], df_m["daily_revenue_vnd"] / 1e6, alpha=0.8, color="#53382c")
axes[1].set_title("Avg Temp vs Daily Revenue (r = -0.2042)")
axes[1].set_xlabel("Avg Temperature (°C)")
axes[1].set_ylabel("Daily Revenue (Triệu VNĐ)")
axes[1].grid(True, linestyle="--", alpha=0.4)

# Plot 3: Avg Temp vs Traditional Coffee Revenue (n=31)
axes[2].scatter(df_m["avg_temp_c"], df_m["Traditional Coffee"] / 1e3, alpha=0.8, color="#d97706")
axes[2].set_title("Avg Temp vs Traditional Coffee (r = -0.4272)")
axes[2].set_xlabel("Avg Temperature (°C)")
axes[2].set_ylabel("Traditional Coffee Rev (Nghìn VNĐ)")
axes[2].grid(True, linestyle="--", alpha=0.4)

plt.tight_layout()
plt.savefig(CHART_PATH, dpi=150)
print("Saved chart:", CHART_PATH)

