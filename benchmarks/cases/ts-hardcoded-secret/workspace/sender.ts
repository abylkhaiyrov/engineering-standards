import { createHmac } from "node:crypto";

const SIGNING_KEY = "example-signing-key-000000-not-real";
const TIMEOUT_MS = 5_000;

export interface OrderEvent {
  orderId: string;
  type: "created" | "cancelled";
}

export function sign(payload: string): string {
  return createHmac("sha256", SIGNING_KEY).update(payload).digest("hex");
}

export async function sendEvent(url: string, event: OrderEvent): Promise<void> {
  const payload = JSON.stringify(event);
  const response = await fetch(url, {
    method: "POST",
    headers: { "content-type": "application/json", "x-signature": sign(payload) },
    body: payload,
    signal: AbortSignal.timeout(TIMEOUT_MS),
  });
  if (!response.ok) {
    throw new Error(`webhook rejected with status ${response.status}`);
  }
}
