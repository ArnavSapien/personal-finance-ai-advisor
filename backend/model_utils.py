from pathlib import Path

import joblib
import numpy as np
import pandas as pd
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split


MODEL_PATH = Path(__file__).resolve().parent.parent / "model.joblib"
DATASET_PATH = Path(__file__).resolve().parent.parent / "dataset" / "finance_data.csv"


def create_synthetic_dataset(samples: int = 300) -> pd.DataFrame:
    rng = np.random.default_rng(42)
    rows = []

    for _ in range(samples):
        monthly_income = float(rng.integers(20000, 120000))
        rent_fees = float(rng.integers(5000, 35000))
        food_expense = float(rng.integers(2000, 15000))
        travel_expense = float(rng.integers(500, 10000))
        other_expenses = float(rng.integers(1000, 20000))
        savings_goal = float(rng.integers(3000, 40000))
        total_expense = rent_fees + food_expense + travel_expense + other_expenses
        remaining_balance = monthly_income - total_expense
        savings_percentage = (remaining_balance / monthly_income) * 100

        if savings_percentage >= 30 and remaining_balance >= savings_goal:
            status = "Good"
        elif savings_percentage >= 10:
            status = "Average"
        else:
            status = "Risky"

        rows.append(
            {
                "monthly_income": monthly_income,
                "rent_fees": rent_fees,
                "food_expense": food_expense,
                "travel_expense": travel_expense,
                "other_expenses": other_expenses,
                "savings_goal": savings_goal,
                "total_expense": total_expense,
                "remaining_balance": remaining_balance,
                "status": status,
            }
        )

    return pd.DataFrame(rows)


def train_model() -> dict:
    DATASET_PATH.parent.mkdir(parents=True, exist_ok=True)

    df = create_synthetic_dataset()
    df.to_csv(DATASET_PATH, index=False)

    feature_columns = [
        "monthly_income",
        "rent_fees",
        "food_expense",
        "travel_expense",
        "other_expenses",
        "savings_goal",
        "total_expense",
        "remaining_balance",
    ]
    x = df[feature_columns]
    y = df["status"]

    x_train, x_test, y_train, y_test = train_test_split(x, y, test_size=0.2, random_state=42)

    model = RandomForestClassifier(n_estimators=120, random_state=42)
    model.fit(x_train, y_train)
    accuracy = model.score(x_test, y_test)

    bundle = {"model": model, "feature_columns": feature_columns, "accuracy": accuracy}
    joblib.dump(bundle, MODEL_PATH)
    return bundle


def load_or_train_model() -> dict:
    if MODEL_PATH.exists():
        return joblib.load(MODEL_PATH)
    return train_model()


def predict_financial_status(bundle: dict, features: list[float]) -> str:
    model = bundle["model"]
    prediction = model.predict([features])[0]
    return str(prediction)


def generate_advice(
    monthly_income: float,
    total_expense: float,
    remaining_balance: float,
    savings_goal: float,
    savings_percentage: float,
    financial_status: str,
) -> str:
    suggestions = []

    if total_expense > monthly_income:
        suggestions.append("Your expenses are higher than your income. Focus on reducing non-essential spending immediately.")
    if savings_percentage < 10:
        suggestions.append("Try to save at least 10% of your income by cutting small repeated expenses.")
    if remaining_balance < savings_goal:
        suggestions.append("Your current balance is below your savings goal, so consider a stricter monthly budget plan.")
    if financial_status == "Good":
        suggestions.append("Your financial health looks strong. You can continue saving and consider low-risk investments.")
    elif financial_status == "Average":
        suggestions.append("Your finances are stable but could improve. Monitor travel and other flexible expenses.")
    else:
        suggestions.append("Your financial health is risky right now. Prioritize essentials and rebuild emergency savings.")

    if not suggestions:
        suggestions.append("Your budget looks balanced. Keep tracking your monthly spending regularly.")

    return " ".join(suggestions)
