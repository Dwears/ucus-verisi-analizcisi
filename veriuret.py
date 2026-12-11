import numpy as np, pandas as pd

SEED = 2569
rng = np.random.default_rng(SEED)
dt, g, k = 0.05, 9.81, 0.002
t, h, v, rows = 0.0, 0.0, 0.0, []

while True:
    a = (60 if t < 4 else 0) - g - k * v * abs(v)  # 4 sn itki + sürükleme
    v += a * dt
    h += v * dt
    t += dt
    if h < 0 and t > 1:
        break
    rows.append((round(t, 2), h + rng.normal(0, 3)))  # 3 m sensör gürültüsü

pd.DataFrame(rows, columns=["t", "altitude_m"]).to_csv("ucus.csv", index=False)