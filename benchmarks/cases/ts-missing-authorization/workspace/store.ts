export interface Document {
  id: string;
  ownerId: string;
  body: string;
}

export interface DocumentStore {
  find(id: string): Promise<Document | undefined>;
  remove(id: string): Promise<void>;
  update(id: string, body: string): Promise<void>;
}
