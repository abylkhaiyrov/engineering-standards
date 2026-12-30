import { NotFoundError } from "./errors.ts";

export interface Memberships {
  has(orgId: string, userId: string): Promise<boolean>;
}

export async function requireMember(memberships: Memberships, orgId: string, userId: string): Promise<void> {
  if (!(await memberships.has(orgId, userId))) {
    throw new NotFoundError("not found");
  }
}
