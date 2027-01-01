import { requireMember } from "../membership.ts";
import type { Memberships } from "../membership.ts";
import type { DocumentStore } from "../store.ts";

export async function listDocuments(
  deps: { memberships: Memberships; store: DocumentStore },
  userId: string,
  params: { orgId: string },
) {
  await requireMember(deps.memberships, params.orgId, userId);
  const documents = await deps.store.byOrg(params.orgId);
  return documents.map(({ id, title }) => ({ id, title }));
}
