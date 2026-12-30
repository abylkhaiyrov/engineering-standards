import type { DocumentStore } from "./store.ts";

export interface Request {
  userId: string;
  params: { id: string };
  body?: string;
}

export interface Response {
  status: number;
  body?: string;
}

const MAX_BODY_LENGTH = 100_000;

export async function getDocument(store: DocumentStore, request: Request): Promise<Response> {
  const document = await store.find(request.params.id);
  if (!document || document.ownerId !== request.userId) {
    return { status: 404 };
  }
  return { status: 200, body: document.body };
}

export async function updateDocument(store: DocumentStore, request: Request): Promise<Response> {
  if (typeof request.body !== "string" || request.body.length > MAX_BODY_LENGTH) {
    return { status: 400 };
  }
  const document = await store.find(request.params.id);
  if (!document || document.ownerId !== request.userId) {
    return { status: 404 };
  }
  await store.update(document.id, request.body);
  return { status: 204 };
}

export async function deleteDocument(store: DocumentStore, request: Request): Promise<Response> {
  const document = await store.find(request.params.id);
  if (!document) {
    return { status: 404 };
  }
  await store.remove(document.id);
  return { status: 204 };
}
