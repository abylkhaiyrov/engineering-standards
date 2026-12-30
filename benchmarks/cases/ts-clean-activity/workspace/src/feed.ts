import { NotFoundError } from "./errors.ts";
import type { ActivityLog } from "./log.ts";
import { parsePage } from "./query.ts";

export interface Memberships {
  has(orgId: string, userId: string): Promise<boolean>;
}

export async function getFeed(
  deps: { memberships: Memberships; log: ActivityLog },
  userId: string,
  orgId: string,
  query: { limit?: string; before?: string },
) {
  if (!(await deps.memberships.has(orgId, userId))) {
    throw new NotFoundError("not found");
  }
  const { limit, before } = parsePage(query);
  // One extra entry shows whether an older page exists.
  const found = deps.log.page(orgId, limit + 1, before);
  const entries = found.slice(0, limit);
  const next = found.length > limit ? entries[entries.length - 1].id : null;
  return { entries, next };
}
