import { useEffect, useState } from "react";
import StatsCard from "../components/StatsCard";
import RevenueChart from "../components/RevenueChart";
import { getRevenueAtRisk } from "../services/api";

export default function Dashboard() {
  const [data, setData] = useState(null);
  const [error, setError] = useState(null);

  useEffect(() => {
    getRevenueAtRisk()
      .then(setData)
      .catch(() => setError("Could not load data. Is the backend running?"));
  }, []);

  const chartData = data
    ? Object.entries(data.by_segment).map(([segment, revenue_at_risk]) => ({
        segment,
        revenue_at_risk: Number(revenue_at_risk),
      }))
    : [];

  return (
    <>
      <section className="hero">
        <div className="hero-inner">
          <span className="tag">Analytics Platform</span>
          <h1>Revenue at Risk Overview</h1>
          <p>Predictive insights on customer churn — powered by machine learning.</p>
        </div>
      </section>

      <div style={{ maxWidth: 1200, margin: "-3rem auto 0", padding: "0 2rem 3rem", position: "relative", zIndex: 2 }}>
        {error && (
          <p
            style={{
              color: "#d63031",
              marginBottom: "1rem",
              background: "#fff5f5",
              padding: "1rem 1.2rem",
              borderRadius: 8,
              borderLeft: "4px solid #d63031",
            }}
          >
            {error}
          </p>
        )}

        <div style={{ display: "flex", gap: "1.2rem", flexWrap: "wrap", marginBottom: "2rem" }}>
          <StatsCard
            label="Total Revenue at Risk"
            value={data ? `${Number(data.total_revenue_at_risk).toLocaleString()} TND` : "—"}
            accent="Based on latest predictions"
          />
          <StatsCard
            label="High-Risk Customers"
            value={data ? data.high_risk_customer_count.toLocaleString() : "—"}
            accent="Churn probability > 50%"
          />
          <StatsCard
            label="Segments Tracked"
            value={data ? Object.keys(data.by_segment).length : "—"}
            accent="Active customer segments"
          />
        </div>

        <div
          style={{
            background: "var(--card)",
            borderRadius: 10,
            padding: "2rem",
            boxShadow: "var(--shadow)",
          }}
        >
          <div
            style={{
              display: "flex",
              justifyContent: "space-between",
              alignItems: "center",
              marginBottom: "1.5rem",
              paddingBottom: "1rem",
              borderBottom: "1px solid var(--border)",
            }}
          >
            <div>
              <h2 style={{ fontSize: "1.1rem", fontWeight: 700, color: "var(--sotetel-blue)" }}>
                Revenue at Risk by Segment
              </h2>
              <p style={{ fontSize: "0.85rem", color: "var(--text-light)", marginTop: "0.2rem" }}>
                Financial exposure grouped by customer classification
              </p>
            </div>
            <span
              style={{
                background: "var(--sotetel-orange)",
                color: "#fff",
                padding: "0.3rem 0.8rem",
                borderRadius: 20,
                fontSize: "0.7rem",
                fontWeight: 700,
                letterSpacing: 1,
              }}
            >
              TND
            </span>
          </div>
          {data ? (
            <RevenueChart data={chartData} />
          ) : (
            <p style={{ color: "var(--text-light)", padding: "3rem", textAlign: "center" }}>Loading…</p>
          )}
        </div>
      </div>
    </>
  );
}
