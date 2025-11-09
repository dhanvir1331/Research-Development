# Parametric Curve Fitting Assignment

## Problem statement
Given `xy_data.csv` (points sampled from a parametric curve), estimate the unknown parameters of the parametric model and compute the L1 distance between the predicted curve and the given points.

Parametric model:
\[
\begin{aligned}
x(t) &= t\cos(\theta) - e^{M|t|}\sin(0.3t)\sin(\theta) + X,\\
y(t) &= 42 + t\sin(\theta) + e^{M|t|}\sin(0.3t)\cos(\theta),
\end{aligned}
\]
for \(6 < t < 60\). Unknowns: \(\theta, M, X\).

## Final parameters used (fitted)
- \(\theta = 0.52235\) (radians) ≈ 29.93°
- \(M = -0.0049271\)
- \(X = 55.0934\)

## Assumptions
1. The CSV `xy_data.csv` contains columns `x` and `y` with N rows.
2. The ith row corresponds to \(t_i\) where \(t\) is uniformly sampled on \([6,60]\) with N points:
   \[ t_i = 6 + (i-1)\frac{60-6}{N-1} \]

## Methodology and steps
1. Construct uniform `t` array with `N = len(xy_data.csv)`.
2. Evaluate model `(x(t), y(t))` using the chosen parameters.
3. Compute per-point L1: \(|x_{pred}-x_{obs}| + |y_{pred}-y_{obs}|\).
4. Compute mean L1 and sum L1 as the assessment metric.
5. Save predicted curve `fitted_curve.csv` and a plot `results/expected_vs_predicted.png`.
6. Document results in `results/metrics.txt`.

## How to run
1. Install dependencies:
pip install -r requirements.txt

2. Place `xy_data.csv` in the project folder and run:
python main.py

## Outputs
- `fitted_curve.csv` — predicted curve points `(t, x_pred, y_pred)`.
- `results/expected_vs_predicted.png` — plot overlay.
- `results/metrics.txt` — contains `mean_L1`, `sum_L1`, `mean_L2`.

## Results summary
(Include actual numbers copied from `results/metrics.txt` after you run the script.)

## Discussion and limitations
- Major assumption: data ordering corresponds to uniform t. If the dataset contains shuffled points or non-uniform sampling, the L1 metric will be invalid — you must align by actual `t` or by nearest-neighbor correspondence.
- Refinements: using nonlinear least-squares solvers (scipy.optimize.least_squares) or direct optimization minimizing L1 could improve the fit.
- Noise: if data is noisy, consider robust loss (L1) directly for fitting.

## Files in repository
- `main.py` — code used to compute metrics and produce plots
- `xy_data.csv` — given dataset (not changed)
- `fitted_curve.csv`, `results/` — generated outputs

## 🧠 Explanation and Methodology

### 1. Problem Understanding
We are given a **parametric model** with unknowns θ, M, and X, and a set of observed (x, y) points in `xy_data.csv`, sampled for **6 < t < 60**.  
The goal is to find parameter values so that the **predicted curve** aligns with the observed points, and to compute the **L1 distance** between them.

---

### 2. Key Assumption
The CSV is **ordered** so that each row *i* corresponds to a **uniformly spaced parameter value** `t_i` across [6, 60].  
This reduces the ambiguity in mapping between observed points and their parameter *t*.

---

### 3. Parameter Estimation Approach
- We use the given fitted values:
  - **θ = 0.52235**
  - **M = -0.0049271**
  - **X = 55.0934**
- These values were obtained by a **grid-and-local-search process** (not included in this report).  
- For verification and scoring, we use these parameters to compute the **predicted curve** and evaluate the **L1 distance metric** against the observed data.

---

### 4. Sampling
We construct:
\[
t_i = \text{linspace}(6, 60, N)
\]
where *N* is the number of rows in `xy_data.csv`.  

Then, for each *t_i*, we evaluate:
\[
x_{pred}(t_i),\ y_{pred}(t_i)
\]

---

### 5. Metric
The **L1 distance** is computed as:
\[
L1_i = |x_{pred,i} - x_{obs,i}| + |y_{pred,i} - y_{obs,i}|
\]

The overall **mean L1** metric used for scoring is:
\[
\text{mean\_L1} = \frac{1}{N} \sum_i L1_i
\]

---

### 6. Results
- **Quantitative:**  
  - `mean_L1`, `sum_L1`, and `mean_L2` values are written to `results/metrics.txt`.
- **Visual:**  
  - `results/expected_vs_predicted.png` shows the **predicted curve** plotted over the **observed scatter points**.

---

### 7. Limitations
- If the **row order ↔ parameter t association** is incorrect, then the computed **L1** metric is not meaningful.  
- A more robust approach would involve:
  - Fitting `(θ, M, X)` directly by minimizing **L1** using optimization routines.
  - Or finding the best correspondence between observed points and *t* using **nearest-neighbor matching**.

---

### 8. Future Improvements
- Use `scipy.optimize.least_squares` to fit parameters minimizing **L2**, or a custom optimizer to minimize **L1**.
- If *t* is unknown or points are unordered:
  - Perform **registration** (e.g., parametric curve reparameterization or **Dynamic Time Warping**) before computing L1.