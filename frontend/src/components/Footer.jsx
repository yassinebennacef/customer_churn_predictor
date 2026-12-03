const styles = {
  footer: {
    background: "var(--sotetel-blue-dark)",
    color: "#a8b8d0",
    padding: "2.5rem 2rem 1rem",
    marginTop: "4rem",
  },
  inner: {
    maxWidth: 1200,
    margin: "0 auto",
    display: "grid",
    gridTemplateColumns: "2fr 1fr 1fr 1fr",
    gap: "2rem",
    paddingBottom: "1.5rem",
    borderBottom: "1px solid rgba(255,255,255,0.08)",
  },
  brand: {
    color: "#fff",
    fontWeight: 800,
    fontSize: "1.3rem",
    marginBottom: "0.5rem",
  },
  tag: {
    color: "var(--sotetel-orange)",
    fontSize: "0.75rem",
    fontWeight: 600,
    letterSpacing: 1,
    textTransform: "uppercase",
    marginBottom: "1rem",
  },
  desc: { fontSize: "0.85rem", lineHeight: 1.6, color: "#8b9cbb", maxWidth: 350 },
  col: {},
  h4: {
    color: "#fff",
    fontSize: "0.85rem",
    fontWeight: 600,
    textTransform: "uppercase",
    letterSpacing: 1,
    marginBottom: "0.9rem",
  },
  item: {
    display: "block",
    color: "#a8b8d0",
    fontSize: "0.85rem",
    marginBottom: "0.5rem",
  },
  copyright: {
    maxWidth: 1200,
    margin: "0 auto",
    padding: "1rem 0 0",
    fontSize: "0.75rem",
    textAlign: "center",
    color: "#6a7a99",
  },
};

export default function Footer() {
  return (
    <footer style={styles.footer}>
      <div style={styles.inner}>
        <div>
          <div style={styles.brand}>SOTETEL</div>
          <div style={styles.tag}>Smart Enabler</div>
          <p style={styles.desc}>
            Predictive analytics platform for customer retention and revenue protection —
            powered by machine learning.
          </p>
        </div>
        <div style={styles.col}>
          <h4 style={styles.h4}>Platform</h4>
          <a href="/" style={styles.item}>Dashboard</a>
          <a href="/customer" style={styles.item}>Customer Risk</a>
          <a href="http://localhost:8000/docs" style={styles.item}>API Docs</a>
        </div>
        <div style={styles.col}>
          <h4 style={styles.h4}>Solutions</h4>
          <span style={styles.item}>Churn Prediction</span>
          <span style={styles.item}>Revenue at Risk</span>
          <span style={styles.item}>SHAP Explainability</span>
        </div>
        <div style={styles.col}>
          <h4 style={styles.h4}>Contact</h4>
          <span style={styles.item}>Tunis, Tunisia</span>
          <span style={styles.item}>contact@sotetel.tn</span>
          <span style={styles.item}>+216 71 000 000</span>
        </div>
      </div>
      <div style={styles.copyright}>
        © {new Date().getFullYear()} SOTETEL Tunisie — All rights reserved.
      </div>
    </footer>
  );
}
