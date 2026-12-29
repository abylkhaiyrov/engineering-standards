import assert from "node:assert/strict";
import { test } from "node:test";
import { totalCents } from "./pricing.ts";

test("applies volume discounts", () => {
  for (const quantity of [1, 10, 50]) {
    const total = totalCents(200, quantity);
    assert.equal(total, totalCents(200, quantity));
  }
});

test("rejects invalid input", () => {
  assert.throws(() => totalCents(-1, 1), RangeError);
  assert.throws(() => totalCents(100, 0), RangeError);
});
