import { ConflictError, ForbiddenError, NotFoundError, ValidationError } from "./errors.ts";
import type { AuditLog, Member, MemberStore } from "./store.ts";

export interface Deps {
  members: MemberStore;
  audit: AuditLog;
}

export async function listMembers(deps: Deps, actorId: string, orgId: string): Promise<Member[]> {
  if (!(await deps.members.find(orgId, actorId))) {
    throw new NotFoundError("not found");
  }
  return deps.members.list(orgId);
}

const ROLES = ["owner", "admin", "member"];

// Checks and the save must not interleave with another change.
let queue: Promise<unknown> = Promise.resolve();

function inTurn<T>(work: () => Promise<T>): Promise<T> {
  const result = queue.then(work);
  queue = result.catch(() => undefined);
  return result;
}

export function changeRole(deps: Deps, actorId: string, orgId: string, userId: string, role: string): Promise<Member> {
  return inTurn(() => apply(deps, actorId, orgId, userId, role));
}

async function apply(deps: Deps, actorId: string, orgId: string, userId: string, role: string): Promise<Member> {
  const actor = await deps.members.find(orgId, actorId);
  if (!actor) {
    throw new NotFoundError("not found");
  }
  if (actor.role === "member") {
    throw new ForbiddenError("owners and admins only");
  }
  if (!ROLES.includes(role)) {
    throw new ValidationError("unknown role");
  }
  const target = await deps.members.find(orgId, userId);
  if (!target) {
    throw new NotFoundError("not found");
  }
  if (actor.role !== "owner" && (role === "owner" || target.role === "owner")) {
    throw new ForbiddenError("only an owner can change ownership");
  }
  if (target.role === role) {
    return target;
  }
  if (target.role === "owner") {
    const owners = (await deps.members.list(orgId)).filter((member) => member.role === "owner");
    if (owners.length < 2) {
      throw new ConflictError("an organisation needs an owner");
    }
  }
  const updated = { ...target, role: role as Member["role"] };
  await deps.members.save(updated);
  await deps.audit.record(actorId, `role:${role}`, userId);
  return (await deps.members.find(orgId, userId))!;
}
