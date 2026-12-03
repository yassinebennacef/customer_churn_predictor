import {
  BarChart, Bar, XAxis, YAxis, CartesianGrid, Tooltip, ResponsiveContainer, Cell,
} from "recharts";

const COLORS = ["#003d7a", "#f7941d", "#005eaa", "#00a5cf", "#7fc8f8"];

export default function RevenueChart({ data }) {
  if (!data || data.length === 0)
    return <p style={{ color: "var(--text-light)", padding: "2rem", textAlign: "center" }}>No prediction data yet.</p>;

  return (
    <ResponsiveContainer width="100%" height={320}>
      <BarChart data={data} margin={{ top: 20, right: 30, left: 10, bottom: 40 }}>
        <CartesianGrid strokeDasharray="3 3" stroke="#e4ebf5" vertical={false} />
        <XAxis
          dataKey="segment"
          tick={{ fontSize: 12, fill: "#6b7a99", fontFamily: "Poppins" }}
          axisLine={{ stroke: "#e4ebf5" }}
        />
        <YAxis
          tickFormatter={(v) => `${v.toLocaleString()} TND`}
          tick={{ fontSize: 11, fill: "#6b7a99", fontFamily: "Poppins" }}
          axisLine={{ stroke: "#e4ebf5" }}
        />
        <Tooltip
          formatter={(v) => [`${Number(v).toLocaleString()} TND`, "Revenue at Risk"]}
          contentStyle={{
            background: "#fff",
            border: "1px solid var(--border)",
            borderRadius: 8,
            fontFamily: "Poppins",
            fontSize: 13,
          }}
          cursor={{ fill: "rgba(0, 61, 122, 0.05)" }}
        />
        <Bar dataKey="revenue_at_risk" radius={[6, 6, 0, 0]} maxBarSize={80}>
          {data.map((_, i) => (
            <Cell key={i} fill={COLORS[i % COLORS.length]} />
          ))}
        </Bar>
      </BarChart>
    </ResponsiveContainer>
  );
}
