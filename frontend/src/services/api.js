import axios from "axios";

const client = axios.create({
  baseURL: "/api",
});

export const predictSingle = (customerId) =>
  client.post("/predict", { customer_id: customerId }).then((r) => r.data);

export const getCustomerRisk = (customerId) =>
  client.get(`/customers/${customerId}/risk`).then((r) => r.data);

export const getRevenueAtRisk = () =>
  client.get("/revenue-at-risk").then((r) => r.data);
