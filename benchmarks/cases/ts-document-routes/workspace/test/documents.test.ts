import assert from "node:assert/strict";
import { test } from "node:test";
import { getDocument, renameDocument } from "../src/routes/document.ts";
import { listDocuments } from "../src/routes/list.ts";
import { DocumentStore } from "../src/store.ts";

test("a member lists, reads and renames", async () => {
  const store = new DocumentStore();
  await store.insert({ id: "d1", orgId: "o1", title: "Plan", body: "text" });
  const deps = { store, memberships: { has: async (orgId: string, userId: string) => orgId === "o1" && userId === "u1" } };
  const params = { orgId: "o1", documentId: "d1" };

  assert.deepEqual(await listDocuments(deps, "u1", { orgId: "o1" }), [{ id: "d1", title: "Plan" }]);
  assert.equal((await getDocument(deps, "u1", params)).body, "text");
  assert.equal((await renameDocument(deps, "u1", params, { title: "Plan B" })).title, "Plan B");
});
