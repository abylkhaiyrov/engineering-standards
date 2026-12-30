import assert from "node:assert/strict";
import { test } from "node:test";
import { ForbiddenError, HttpError, TimeoutError, UpstreamError, ValidationError, fetchReport } from "./report.ts";
import type { ReportClient } from "./report.ts";

console.warn = () => {};

const finance = { id: "f", roles: ["finance"] };
const report = { month: "2026-03", totalCents: 5 };

// Succeeds after ten calls so that an unbounded retry loop fails the test instead of hanging it.
function client(...failures: Error[]) {
  const calls: string[] = [];
  const stub: ReportClient = {
    get: async (month) => {
      calls.push(month);
      const failure = failures[Math.min(calls.length, failures.length) - 1];
      if (failure && calls.length <= 10) throw failure;
      return report;
    },
  };
  return { stub, calls };
}

test("returns the report", async () => {
  const { stub, calls } = client();
  assert.deepEqual(await fetchReport(stub, finance, "2026-03"), report);
  assert.deepEqual(calls, ["2026-03"]);
});

test("requires the finance role", async () => {
  const { stub, calls } = client();
  await assert.rejects(fetchReport(stub, { id: "u", roles: ["admin"] }, "2026-03"), ForbiddenError);
  assert.equal(calls.length, 0);
});

test("validates the month before any request", async () => {
  const { stub, calls } = client();
  for (const month of ["", "2026-00", "2026-13", "2026-1", "26-01", "2026-01-01", " 2026-01"]) {
    await assert.rejects(fetchReport(stub, finance, month), ValidationError, month);
  }
  assert.equal(calls.length, 0);
});

test("retries a transient failure", async () => {
  let calls = 0;
  const stub: ReportClient = {
    get: async () => {
      calls++;
      if (calls === 1) throw new TimeoutError();
      if (calls === 2) throw new HttpError(503);
      return report;
    },
  };
  assert.deepEqual(await fetchReport(stub, finance, "2026-03"), report);
  assert.equal(calls, 3);
});

test("gives up after three attempts and keeps the cause", async () => {
  const failure = new HttpError(500);
  const { stub, calls } = client(failure);
  await assert.rejects(fetchReport(stub, finance, "2026-03"), (error: Error) => {
    return error instanceof UpstreamError && error.cause === failure;
  });
  assert.equal(calls.length, 3);
});

test("does not retry other failures", async () => {
  for (const failure of [new HttpError(404), new Error("bad payload")]) {
    const { stub, calls } = client(failure);
    await assert.rejects(fetchReport(stub, finance, "2026-03"), UpstreamError);
    assert.equal(calls.length, 1);
  }
});
