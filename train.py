import joblib, numpy as np
from sklearn.ensemble import \
    RandomForestClassifier
# demo data: 2,000 synthetic applicants
rng = np.random.default_rng(42)
n = 2000
income = rng.integers(15000, 150001, n)
credit = rng.integers(300, 901, n)
years = rng.integers(0, 21, n)
emi = income * rng.uniform(0, 0.6, n)
loan = rng.integers(50000, 2000001, n)
kyc = (rng.random(n) < 0.9).astype(int)
# demo rules plus a little noise
load = (emi + loan / 60) / income
ok = (kyc == 1) & (credit >= 650) \
     & (years >= 1) & (load <= 0.5)
flip = rng.random(n) < 0.03
y = (ok ^ flip).astype(int)
X = np.column_stack(
    [income, credit, years, emi, loan, kyc])
model = RandomForestClassifier(random_state=42)
model.fit(X, y)
joblib.dump(model, "model.joblib")
print("model saved")
