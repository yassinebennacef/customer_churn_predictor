const riskColor = (prob) => {
  if (prob >= 0.7) return "#d63031";
  if (prob >= 0.4) return "#f7941d";
  return "#27ae60";
};

const riskLabel = (prob) => {
  if (prob >= 0.7) return "HIGH RISK";
  if (prob >= 0.4) return "MEDIUM RISK";
  return "LOW RISK";
};

const styles = {
  card: {
    background: "var(--card)",
    borderRadius: 10,
    padding: "2rem",
    boxShadow: "var(--shadow)",
    marginTop: "1.5rem",
    borderTop: "3px solid var(--sotetel-blue)",
  },
  header: {
    display: "flex",
    justifyContent: "space-between",
    alignItems: "center",
    marginBottom: "1.5rem",
    paddingBottom: "1rem",
    borderBottom: "1px solid var(--border)",
  },
  title: { fontSize: "1.1rem", fontWeight: 700, color: "var(--sotetel-blue)" },
  grid: {
    display: "grid",
    gridTemplateColumns: "repeat(2, 1fr)",
    gap: "1rem 2rem",
    marginBottom: "1.5rem",
  },
  cell: { display: "flex", flexDirection: "column" },
  label: {
    fontSize: "0.7rem",
    color: "var(--text-light)",
    textTransform: "uppercase",
    letterSpacing: 1,
    marginBottom: "0.3rem",
    fontWeight: 600,
  },
  value: { fontSize: "0.95rem", color: "var(--text)", fontWeight: 500 },
  riskSection: {
    background: "#f8fafc",
    padding: "1.2rem",
    borderRadius: 8,
    marginTop: "1rem",
  },
  riskHeader: {
    display: "flex",
    justifyContent: "space-between",
    alignItems: "center",
    marginBottom: "0.8rem",
  },
  badge: (prob) => ({
    display: "inline-block",
    padding: "0.4rem 1rem",
    borderRadius: 20,
    background: riskColor(prob),
    color: "#fff",
    fontWeight: 700,
    fontSize: "0.75rem",
    letterSpacing: 1,
  }),
  bar: { height: 12, borderRadius: 6, background: "#e4ebf5", overflow: "hidden" },
  fill: (prob) => ({
    height: "100%",
    width: `${prob * 100}%`,
    background: `linear-gradient(90deg, ${riskColor(prob)} 0%, ${riskColor(prob)}dd 100%)`,
    transition: "width 0.6s ease",
  }),
  revenueRisk: {
    fontSize: "1.5rem",
    fontWeight: 700,
    color: "var(--sotetel-orange)",
    marginTop: "0.5rem",
  },
};

export default function RiskCard({ data }) {
  const prob = data.churn_probability ?? 0;
  return (
    <div style={styles.card}>
      <div style={styles.header}>
        <span style={styles.title}>Customer Risk Profile</span>
        <span style={styles.badge(prob)}>{riskLabel(prob)}</span>
      </div>

      <div style={styles.grid}>
        <div style={styles.cell}>
          <span style={styles.label}>Customer ID</span>
          <span style={{ ...styles.value, fontSize: "0.8rem", fontFamily: "monospace" }}>
            {data.customer_id}
          </span>
        </div>
        <div style={styles.cell}>
          <span style={styles.label}>Segment</span>
          <span style={styles.value}>{data.segment ?? "—"}</span>
        </div>
        <div style={styles.cell}>
          <span style={styles.label}>Region</span>
          <span style={styles.value}>{data.region ?? "—"}</span>
        </div>
        <div style={styles.cell}>
          <span style={styles.label}>Monthly Revenue</span>
          <span style={styles.value}>{Number(data.monthly_revenue).toLocaleString()} TND</span>
        </div>
      </div>

      <div style={styles.riskSection}>
        <div style={styles.riskHeader}>
          <span style={styles.label}>Churn Probability — {(prob * 100).toFixed(1)}%</span>
        </div>
        <div style={styles.bar}>
          <div style={styles.fill(prob)} />
        </div>
        {data.revenue_at_risk != null && (
          <>
            <div style={{ ...styles.label, marginTop: "1.2rem" }}>Revenue at Risk</div>
            <div style={styles.revenueRisk}>
              {Number(data.revenue_at_risk).toLocaleString()} TND
            </div>
          </>
        )}
      </div>
    </div>
  );
}
