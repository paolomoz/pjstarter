import { Hono } from "hono";

type Bindings = {
  // KV, D1, etc.
};

const app = new Hono<{ Bindings: Bindings }>();

app.get("/", (c) => {
  return c.json({ message: "Hello from {{PROJECT_NAME}}" });
});

app.get("/health", (c) => {
  return c.json({ status: "ok" });
});

export default app;
