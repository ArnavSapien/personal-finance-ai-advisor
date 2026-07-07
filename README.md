# Personal Finance AI Advisor

## What It Does

This project predicts a user's financial health based on income and expenses. It also calculates spending metrics and provides beginner-friendly advice.

## Tech Stack

- Python
- FastAPI
- Scikit-learn
- Pandas
- NumPy
- Joblib
- React + Vite

## Folder Structure

```text
personal-finance-ai-advisor/
├── backend/
│   ├── main.py
│   ├── model_utils.py
│   └── requirements.txt
├── dataset/
│   └── finance_data.csv
├── frontend/
│   ├── index.html
│   ├── package.json
│   └── src/
│       ├── App.jsx
│       └── main.jsx
├── .env.example
├── train_model.py
└── README.md
```

## Dataset Setup

The project can generate a synthetic dataset automatically during training. A small starter `dataset/finance_data.csv` is included for quick understanding.

## How To Train Model

```powershell
python train_model.py
```

This creates:
- `dataset/finance_data.csv`
- `model.joblib`

## How To Run Backend

```powershell
cd backend
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
uvicorn main:app --reload
```

## How To Run Frontend

```powershell
cd frontend
npm install
npm run dev
```

## Example Input/Output

### Input
- Monthly income: `50000`
- Rent/fees: `12000`
- Food: `6000`
- Travel: `3000`
- Other: `4000`
- Savings goal: `10000`

### Output
- Total expense: `25000`
- Remaining balance: `25000`
- Savings percentage: `50.0`
- Financial status: `Good`
- Advice: `Your financial health looks strong...`

## Future Improvements

- Add expense charts using Matplotlib
- Save monthly reports in a database
- Add optional LLM-generated personalized advice
- Support yearly financial planning
