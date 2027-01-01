import { NotFoundError } from "./errors.ts";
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
