from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, Field

from model_utils import generate_advice, load_or_train_model, predict_financial_status


app = FastAPI(title="Personal Finance AI Advisor")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

model_bundle = load_or_train_model()


class BudgetRequest(BaseModel):
    monthly_income: float = Field(..., gt=0)
    rent_fees: float = Field(..., ge=0)
    food_expense: float = Field(..., ge=0)
    travel_expense: float = Field(..., ge=0)
    other_expenses: float = Field(..., ge=0)
    savings_goal: float = Field(..., ge=0)


@app.get("/")
def health_check():
    return {"message": "Personal finance advisor API is running."}


@app.post("/budget-advice")
def budget_advice(payload: BudgetRequest):
    try:
        total_expense = payload.rent_fees + payload.food_expense + payload.travel_expense + payload.other_expenses
        remaining_balance = payload.monthly_income - total_expense
        savings_percentage = round((remaining_balance / payload.monthly_income) * 100, 2)

        features = [
            payload.monthly_income,
            payload.rent_fees,
            payload.food_expense,
            payload.travel_expense,
            payload.other_expenses,
            payload.savings_goal,
            total_expense,
            remaining_balance,
        ]

        financial_status = predict_financial_status(model_bundle, features)
        advice = generate_advice(
            monthly_income=payload.monthly_income,
            total_expense=total_expense,
            remaining_balance=remaining_balance,
            savings_goal=payload.savings_goal,
            savings_percentage=savings_percentage,
            financial_status=financial_status,
        )

        return {
            "total_expense": round(total_expense, 2),
            "remaining_balance": round(remaining_balance, 2),
            "savings_percentage": savings_percentage,
            "financial_status": financial_status,
            "advice": advice,
        }
    except Exception as exc:
        raise HTTPException(status_code=500, detail=f"Could not generate financial advice: {exc}") from exc
