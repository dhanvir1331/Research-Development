# main.py
"""
Compute L1 distance between given xy_data.csv and the parametric model:
x(t) = t*cos(theta) - exp(M*|t|)*sin(0.3*t)*sin(theta) + X
y(t) = 42 + t*sin(theta) + exp(M*|t|)*sin(0.3*t)*cos(theta)

This script:
- loads xy_data.csv (must contain columns 'x' and 'y')
- constructs uniform t in [6,60] with same N rows
- evaluates predicted points using given theta,M,X
- computes mean L1 and sum L1 between predicted and observed
- writes fitted_curve.csv and results/plot.png and results/metrics.txt
"""

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import os

theta = 0.52235       
M = -0.0049271
X = 55.0934

IN_CSV = "xy_data.csv"
OUT_CURVE = "fitted_curve.csv"
RESULTS_DIR = "results"
PLOT_PNG = os.path.join(RESULTS_DIR, "expected_vs_predicted.png")
METRICS_TXT = os.path.join(RESULTS_DIR, "metrics.txt")

os.makedirs(RESULTS_DIR, exist_ok=True)

df = pd.read_csv(IN_CSV)
if not set(["x","y"]).issubset(df.columns):
    raise SystemExit("xy_data.csv must contain columns 'x' and 'y'")

x_obs = df['x'].values
y_obs = df['y'].values
N = len(x_obs)

t = np.linspace(6, 60, N)

def predict_xy(t_arr, theta, M, X):
    expterm = np.exp(M * np.abs(t_arr))
    s = np.sin(0.3 * t_arr)
    x0 = t_arr * np.cos(theta) - expterm * s * np.sin(theta)
    y0 = 42 + t_arr * np.sin(theta) + expterm * s * np.cos(theta)
    x_pred = x0 + X
    return x_pred, y0

x_pred, y_pred = predict_xy(t, theta, M, X)

absdiff_x = np.abs(x_pred - x_obs)
absdiff_y = np.abs(y_pred - y_obs)
per_point_L1 = absdiff_x + absdiff_y
mean_L1 = np.mean(per_point_L1)
sum_L1 = np.sum(per_point_L1)

per_point_L2 = np.sqrt((x_pred - x_obs)**2 + (y_pred - y_obs)**2)
mean_L2 = np.mean(per_point_L2)

out_df = pd.DataFrame({
    "t": t,
    "x_pred": x_pred,
    "y_pred": y_pred
})
out_df.to_csv(OUT_CURVE, index=False)

with open(METRICS_TXT, "w") as f:
    f.write(f"theta = {theta}\n")
    f.write(f"M = {M}\n")
    f.write(f"X = {X}\n\n")
    f.write(f"N = {N}\n")
    f.write(f"mean_L1 = {mean_L1}\n")
    f.write(f"sum_L1 = {sum_L1}\n")
    f.write(f"mean_L2 = {mean_L2}\n")

print("Results:")
print(f" mean_L1 = {mean_L1}")
print(f" sum_L1  = {sum_L1}")
print(f" mean_L2 = {mean_L2}")
print(f" Saved fitted curve to {OUT_CURVE}")
print(f" Saved metrics to {METRICS_TXT}")

plt.figure(figsize=(9,6))
plt.scatter(x_obs, y_obs, s=6, label="observed (xy_data.csv)")
plt.plot(x_pred, y_pred, linewidth=2, label="predicted (model)", color="tab:orange")
plt.legend()
plt.xlabel("x")
plt.ylabel("y")
plt.title(f"Observed vs Predicted (mean L1 = {mean_L1:.4f})")
plt.gca().set_aspect('equal', adjustable='box')
plt.grid(alpha=0.3)
plt.savefig(PLOT_PNG, dpi=200, bbox_inches='tight')
plt.close()
print(f"Saved plot to {PLOT_PNG}")