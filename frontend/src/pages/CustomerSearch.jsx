import { useState } from "react";
import RiskCard from "../components/RiskCard";
import { getCustomerRisk, predictSingle } from "../services/api";

const styles = {
  form: { display: "flex", gap: "0.7rem", marginBottom: "1.5rem", flexWrap: "wrap" },
  input: {
    flex: 1,
    minWidth: 300,
    padding: "0.85rem 1.2rem",
    borderRadius: 8,
    border: "1px solid var(--border)",
    fontSize: "0.9rem",
    outline: "none",
    fontFamily: "Poppins",
    transition: "border-color 0.2s, box-shadow 0.2s",
    background: "#fff",
  },
  btn: (color, hover) => ({
    padding: "0.85rem 1.6rem",
    borderRadius: 8,
    border: "none",
    background: color,
    color: "#fff",
    fontWeight: 600,
    cursor: "pointer",
    fontSize: "0.85rem",
    letterSpacing: 0.5,
    textTransform: "uppercase",
    transition: "background 0.2s, transform 0.1s",
  }),
  error: {
    color: "#d63031",
    background: "#fff5f5",
    padding: "1rem 1.2rem",
    borderRadius: 8,
    borderLeft: "4px solid #d63031",
    fontSize: "0.9rem",
  },
  hint: {
    color: "var(--text-light)",
    fontSize: "0.9rem",
    marginBottom: "1.5rem",
  },
  panel: {
    background: "var(--card)",
    borderRadius: 10,
    padding: "2rem",
    boxShadow: "var(--shadow)",
  },
};

export default function CustomerSearch() {
  const [customerId, setCustomerId] = useState("");
  const [result, setResult] = useState(null);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState(null);

  const fetchRisk = async () => {
    if (!customerId.trim()) return;
    setLoading(true);
    setError(null);
    setResult(null);
    try {
      setResult(await getCustomerRisk(customerId.trim()));
    } catch {
      setError("Customer not found or backend error.");
    } finally {
      setLoading(false);
    }
  };

  const runPredict = async () => {
    if (!customerId.trim()) return;
    setLoading(true);
    setError(null);
    try {
      await predictSingle(customerId.trim());
      setResult(await getCustomerRisk(customerId.trim()));
    } catch {
      setError("Prediction failed. Make sure the model is trained.");
    } finally {
      setLoading(false);
    }
  };

  return (
    <>
      <section className="hero">
        <div className="hero-inner">
          <span className="tag">Individual Analysis</span>
          <h1>Customer Churn Risk</h1>
          <p>Analyze churn probability and revenue impact for individual customers.</p>
        </div>
      </section>

      <div
        style={{
          maxWidth: 1200,
          margin: "-3rem auto 0",
          padding: "0 2rem 3rem",
          position: "relative",
          zIndex: 2,
        }}
      >
        <div style={styles.panel}>
          <p style={styles.hint}>Enter a customer UUID to view or compute their churn risk profile.</p>

          <div style={styles.form}>
            <input
              style={styles.input}
              placeholder="Customer UUID (e.g. d66eeb5e-2805-4b4f-8d35-2053377dcedc)"
              value={customerId}
              onChange={(e) => setCustomerId(e.target.value)}
              onKeyDown={(e) => e.key === "Enter" && fetchRisk()}
              onFocus={(e) => {
                e.target.style.borderColor = "var(--sotetel-blue)";
                e.target.style.boxShadow = "0 0 0 3px rgba(0, 61, 122, 0.1)";
              }}
              onBlur={(e) => {
                e.target.style.borderColor = "var(--border)";
                e.target.style.boxShadow = "none";
              }}
            />
            <button
              style={styles.btn("var(--sotetel-blue)")}
              onClick={fetchRisk}
              disabled={loading}
              onMouseEnter={(e) => (e.currentTarget.style.background = "var(--sotetel-blue-dark)")}
              onMouseLeave={(e) => (e.currentTarget.style.background = "var(--sotetel-blue)")}
            >
              {loading ? "Loading…" : "View Risk"}
            </button>
            <button
              style={styles.btn("var(--sotetel-orange)")}
              onClick={runPredict}
              disabled={loading}
              onMouseEnter={(e) => (e.currentTarget.style.background = "var(--sotetel-orange-dark)")}
              onMouseLeave={(e) => (e.currentTarget.style.background = "var(--sotetel-orange)")}
            >
              {loading ? "Loading…" : "Run Prediction"}
            </button>
          </div>

          {error && <p style={styles.error}>{error}</p>}
        </div>

        {result && <RiskCard data={result} />}
      </div>
    </>
  );
}
