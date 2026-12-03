const styles = {
  card: {
    background: "var(--card)",
    borderRadius: 10,
    padding: "1.6rem 1.4rem",
    boxShadow: "var(--shadow)",
    borderTop: "3px solid var(--sotetel-orange)",
    flex: 1,
    minWidth: 220,
    transition: "transform 0.2s, box-shadow 0.2s",
  },
  label: {
    fontSize: "0.72rem",
    color: "var(--text-light)",
    marginBottom: "0.6rem",
    textTransform: "uppercase",
    letterSpacing: 1.2,
    fontWeight: 600,
  },
  value: {
    fontSize: "2rem",
    fontWeight: 700,
    color: "var(--sotetel-blue)",
    lineHeight: 1.1,
  },
  accent: {
    fontSize: "0.8rem",
    color: "var(--text-light)",
    marginTop: "0.6rem",
    fontWeight: 400,
  },
};

export default function StatsCard({ label, value, accent }) {
  return (
    <div
      style={styles.card}
      onMouseEnter={(e) => {
        e.currentTarget.style.transform = "translateY(-3px)";
        e.currentTarget.style.boxShadow = "var(--shadow-hover)";
      }}
      onMouseLeave={(e) => {
        e.currentTarget.style.transform = "translateY(0)";
        e.currentTarget.style.boxShadow = "var(--shadow)";
      }}
    >
      <p style={styles.label}>{label}</p>
      <p style={styles.value}>{value}</p>
      {accent && <p style={styles.accent}>{accent}</p>}
    </div>
  );
}
