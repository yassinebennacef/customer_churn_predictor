import { Link, useLocation } from "react-router-dom";

const styles = {
  wrap: { background: "#fff", boxShadow: "0 1px 3px rgba(0,0,0,0.05)", position: "sticky", top: 0, zIndex: 100 },
  nav: {
    maxWidth: 1200,
    margin: "0 auto",
    padding: "0 2rem",
    display: "flex",
    alignItems: "center",
    height: 72,
    gap: "2.5rem",
  },
  brand: {
    display: "flex",
    alignItems: "baseline",
    gap: "0.5rem",
    marginRight: "auto",
  },
  brandName: {
    fontWeight: 800,
    fontSize: "1.4rem",
    color: "var(--sotetel-blue)",
    letterSpacing: "-0.5px",
  },
  brandTag: {
    fontSize: "0.7rem",
    color: "var(--sotetel-orange)",
    fontWeight: 600,
    textTransform: "uppercase",
    letterSpacing: 1,
  },
  link: {
    color: "#4a5a7a",
    fontSize: "0.9rem",
    fontWeight: 500,
    padding: "0.5rem 0",
    position: "relative",
    transition: "color 0.2s",
  },
  activeLink: {
    color: "var(--sotetel-blue)",
    fontWeight: 600,
  },
  underline: {
    position: "absolute",
    bottom: -25,
    left: 0,
    right: 0,
    height: 3,
    background: "var(--sotetel-orange)",
    borderRadius: 2,
  },
};

export default function Navbar() {
  const { pathname } = useLocation();
  const isActive = (path) => pathname === path;

  return (
    <>
      <div className="topbar">
        <span>📞 +216 71 000 000</span>
        <span>✉ contact@sotetel.tn</span>
        <span>FR | EN</span>
      </div>
      <div style={styles.wrap}>
        <nav style={styles.nav}>
          <div style={styles.brand}>
            <span style={styles.brandName}>SOTETEL</span>
            <span style={styles.brandTag}>Smart Enabler</span>
          </div>
          <Link to="/" style={{ ...styles.link, ...(isActive("/") ? styles.activeLink : {}) }}>
            Dashboard
            {isActive("/") && <span style={styles.underline}></span>}
          </Link>
          <Link
            to="/customer"
            style={{ ...styles.link, ...(isActive("/customer") ? styles.activeLink : {}) }}
          >
            Customer Risk
            {isActive("/customer") && <span style={styles.underline}></span>}
          </Link>
        </nav>
      </div>
    </>
  );
}
