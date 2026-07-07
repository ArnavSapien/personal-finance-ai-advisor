import { useState } from "react";

const defaultForm = {
  monthly_income: 50000,
  rent_fees: 12000,
  food_expense: 6000,
  travel_expense: 3000,
  other_expenses: 4000,
  savings_goal: 10000,
};

export default function App() {
  const [formData, setFormData] = useState(defaultForm);
  const [result, setResult] = useState(null);
  const [error, setError] = useState("");
  const [loading, setLoading] = useState(false);

  const updateField = (event) => {
    const { name, value } = event.target;
    setFormData((previous) => ({ ...previous, [name]: Number(value) }));
  };

  const handleSubmit = async (event) => {
    event.preventDefault();
    setLoading(true);
    setError("");
    setResult(null);

    try {
      const response = await fetch("http://127.0.0.1:8000/budget-advice", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify(formData),
      });
      const data = await response.json();
      if (!response.ok) {
        throw new Error(data.detail || "Failed to fetch advice.");
      }
      setResult(data);
    } catch (err) {
      setError(err.message);
    } finally {
      setLoading(false);
    }
  };

  return (
    <div style={{ minHeight: "100vh", padding: "32px", background: "linear-gradient(135deg, #fff7ed, #ffedd5)", fontFamily: "Segoe UI, sans-serif" }}>
      <div style={{ maxWidth: "920px", margin: "0 auto", background: "#ffffff", padding: "24px", borderRadius: "20px", boxShadow: "0 18px 45px rgba(124, 45, 18, 0.12)" }}>
        <h1>Personal Finance AI Advisor</h1>
        <p>Enter your income and expenses to receive financial insights and simple savings advice.</p>

        <form onSubmit={handleSubmit} style={{ display: "grid", gridTemplateColumns: "repeat(auto-fit, minmax(220px, 1fr))", gap: "16px" }}>
          {Object.entries(formData).map(([key, value]) => (
            <label key={key} style={{ display: "flex", flexDirection: "column", gap: "8px" }}>
              <strong>{key.replaceAll("_", " ")}</strong>
              <input
                type="number"
                name={key}
                value={value}
                onChange={updateField}
                style={{ padding: "12px", borderRadius: "12px", border: "1px solid #fdba74" }}
              />
            </label>
          ))}

          <button
            type="submit"
            disabled={loading}
            style={{ gridColumn: "1 / -1", padding: "12px 16px", border: "none", borderRadius: "12px", background: "#ea580c", color: "#ffffff", cursor: "pointer" }}
          >
            {loading ? "Calculating..." : "Get Budget Advice"}
          </button>
        </form>

        {error && <p style={{ color: "#b91c1c", marginTop: "16px" }}>{error}</p>}

        {result && (
          <div style={{ marginTop: "24px", background: "#fff7ed", padding: "20px", borderRadius: "16px" }}>
            <p><strong>Total Expense:</strong> {result.total_expense}</p>
            <p><strong>Remaining Balance:</strong> {result.remaining_balance}</p>
            <p><strong>Savings Percentage:</strong> {result.savings_percentage}%</p>
            <p><strong>Financial Status:</strong> {result.financial_status}</p>
            <p><strong>Advice:</strong> {result.advice}</p>
          </div>
        )}
      </div>
    </div>
  );
}
