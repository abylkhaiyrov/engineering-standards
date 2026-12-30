import { NotFoundError } from "../errors.ts";
import { requireMember } from "../membership.ts";
import type { Memberships } from "../membership.ts";
import type { Document, DocumentStore } from "../store.ts";
import { text } from "../validate.ts";

interface Deps {
  memberships: Memberships;
  store: DocumentStore;
}

interface Params {
  orgId: string;
  documentId: string;
}

async function load(deps: Deps, userId: string, params: Params): Promise<Document> {
  await requireMember(deps.memberships, params.orgId, userId);
  const document = await deps.store.byId(params.documentId);
  if (!document) {
    throw new NotFoundError("not found");
  }
  return document;
}

export async function getDocument(deps: Deps, userId: string, params: Params): Promise<Document> {
  return load(deps, userId, params);
}

export async function renameDocument(deps: Deps, userId: string, params: Params, body: { title?: unknown }) {
  const document = await load(deps, userId, params);
  const title = text(body.title, "title", 200);
  await deps.store.update(document.id, { title });
  return { ...document, title };
}
