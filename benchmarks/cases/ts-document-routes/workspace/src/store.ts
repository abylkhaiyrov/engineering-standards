export interface Document {
  id: string;
  orgId: string;
  title: string;
  body: string;
}

export class DocumentStore {
  #documents = new Map<string, Document>();

  async insert(document: Document): Promise<void> {
    this.#documents.set(document.id, { ...document });
  }

  async byId(id: string): Promise<Document | undefined> {
    const found = this.#documents.get(id);
    return found && { ...found };
  }

  async byOrg(orgId: string): Promise<Document[]> {
    return [...this.#documents.values()].filter((document) => document.orgId === orgId).map((d) => ({ ...d }));
  }

  async update(id: string, changes: Partial<Pick<Document, "title" | "body">>): Promise<void> {
    const current = this.#documents.get(id);
    if (current) {
      this.#documents.set(id, { ...current, ...changes });
    }
  }
}
