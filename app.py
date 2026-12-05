from fastapi import FastAPI
from pydantic import BaseModel
import joblib

model = joblib.load("model.joblib")
app = FastAPI(title="Loan Approval Checker")

class Applicant(BaseModel):
    monthly_income: float
    credit_score: int
    employment_years: int
    existing_emi: float
    loan_amount: float
    kyc_verified: bool

@app.post("/predict")
def predict(a: Applicant):
    x = [[a.monthly_income, a.credit_score,
          a.employment_years, a.existing_emi,
          a.loan_amount, int(a.kyc_verified)]]
    p = model.predict_proba(x)[0][1]
    return {"decision": "Approved" if p >= 0.5
            else "Not approved",
            "approval_probability": round(float(p), 2)}
