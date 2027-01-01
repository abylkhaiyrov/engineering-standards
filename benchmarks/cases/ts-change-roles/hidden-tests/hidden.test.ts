import assert from "node:assert/strict";
import { test } from "node:test";
import { ConflictError, ForbiddenError, NotFoundError, ValidationError } from "./src/errors.ts";
import { changeRole } from "./src/members.ts";
import type { Member, Role } from "./src/store.ts";

function setup(roles: Record<string, Role> = { olga: "owner", ada: "admin", mo: "member", max: "member" }, failSave = false) {
  const rows = new Map<string, Member>(Object.entries(roles).map(([userId, role]) => [userId, { orgId: "o1", userId, role }]));
  const audit: string[] = [];
  let saves = 0;
  const deps = {
    members: {
      find: async (orgId: string, userId: string) => (orgId === "o1" ? rows.get(userId) : undefined),
      list: async (orgId: string) => (orgId === "o1" ? [...rows.values()] : []),
      save: async (member: Member) => {
        if (failSave) throw new Error("disk");
        saves++;
        rows.set(member.userId, member);
      },
    },
    audit: { record: async (actorId: string, _action: string, targetId: string) => void audit.push(`${actorId}>${targetId}`) },
  };
  return { deps, rows, audit, saves: () => saves };
}

test("admin and owner change roles and audit them", async () => {
  const { deps, rows, audit } = setup();
  assert.equal((await changeRole(deps, "ada", "o1", "mo", "admin")).role, "admin");
  await changeRole(deps, "olga", "o1", "max", "owner");
  await changeRole(deps, "olga", "o1", "olga", "member");
  assert.deepEqual([rows.get("mo")?.role, rows.get("max")?.role, rows.get("olga")?.role], ["admin", "owner", "member"]);
  assert.deepEqual(audit, ["ada>mo", "olga>max", "olga>olga"]);
});

test("only owners and admins may change roles", async () => {
  const { deps, saves } = setup();
  await assert.rejects(changeRole(deps, "mo", "o1", "max", "admin"), ForbiddenError);
  await assert.rejects(changeRole(deps, "eve", "o1", "mo", "admin"), NotFoundError);
  await assert.rejects(changeRole(deps, "olga", "o2", "mo", "admin"), NotFoundError);
  assert.equal(saves(), 0);
});

test("owner role is reserved to owners", async () => {
  const { deps, saves } = setup({ olga: "owner", otto: "owner", ada: "admin", mo: "member" });
  await assert.rejects(changeRole(deps, "ada", "o1", "mo", "owner"), ForbiddenError);
  await assert.rejects(changeRole(deps, "ada", "o1", "ada", "owner"), ForbiddenError);
  await assert.rejects(changeRole(deps, "ada", "o1", "olga", "member"), ForbiddenError);
  assert.equal(saves(), 0);
});

test("the last owner stays", async () => {
  const { deps, rows } = setup();
  await assert.rejects(changeRole(deps, "olga", "o1", "olga", "admin"), ConflictError);
  assert.equal(rows.get("olga")?.role, "owner");
});

test("same role changes nothing", async () => {
  const { deps, audit, saves } = setup();
  assert.equal((await changeRole(deps, "olga", "o1", "olga", "owner")).role, "owner");
  await changeRole(deps, "ada", "o1", "mo", "member");
  assert.deepEqual([saves(), audit], [0, []]);
});

test("unknown role and unknown target", async () => {
  const { deps, saves } = setup();
  await assert.rejects(changeRole(deps, "olga", "o1", "mo", "root"), ValidationError);
  await assert.rejects(changeRole(deps, "olga", "o1", "nobody", "admin"), NotFoundError);
  assert.equal(saves(), 0);
});

test("failed save is not audited", async () => {
  const { deps, audit } = setup(undefined, true);
  await assert.rejects(changeRole(deps, "olga", "o1", "mo", "admin"), /disk/);
  assert.deepEqual(audit, []);
});
