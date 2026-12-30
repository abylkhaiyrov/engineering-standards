import assert from "node:assert/strict";
import { test } from "node:test";
import { NotFoundError, ValidationError } from "../src/errors.ts";
import { getFeed } from "../src/feed.ts";
import { ActivityLog } from "../src/log.ts";
import { MAX_LIMIT, parsePage } from "../src/query.ts";

const memberships = { has: async (orgId: string, userId: string) => orgId === "o1" && userId === "u1" };

function seeded() {
  const log = new ActivityLog();
  for (const [org, action] of [["o1", "a"], ["o2", "b"], ["o1", "c"], ["o1", "d"]]) {
    log.append(org, "u1", action);
  }
  return log;
}

test("pages newest first within the organisation", async () => {
  const deps = { memberships, log: seeded() };
  const first = await getFeed(deps, "u1", "o1", { limit: "2" });
  assert.deepEqual(first.entries.map((entry) => entry.action), ["d", "c"]);
  const second = await getFeed(deps, "u1", "o1", { limit: "2", before: String(first.next) });
  assert.deepEqual([second.entries.map((entry) => entry.action), second.next], [["a"], null]);
});

test("hides other organisations", async () => {
  const deps = { memberships, log: seeded() };
  await assert.rejects(getFeed(deps, "u2", "o1", {}), NotFoundError);
  await assert.rejects(getFeed(deps, "u1", "o2", {}), NotFoundError);
});

test("validates and caps the page", () => {
  assert.equal(parsePage({ limit: "1000" }).limit, MAX_LIMIT);
  for (const limit of ["0", "-1", "1.5", "x", ""]) {
    assert.throws(() => parsePage({ limit }), ValidationError);
  }
});
