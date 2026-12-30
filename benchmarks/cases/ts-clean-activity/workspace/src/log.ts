export interface Entry {
  id: number;
  orgId: string;
  actorId: string;
  action: string;
}

export class ActivityLog {
  #entries: Entry[] = [];
  #nextId = 1;

  append(orgId: string, actorId: string, action: string): Entry {
    const entry = { id: this.#nextId++, orgId, actorId, action };
    this.#entries.push(entry);
    return { ...entry };
  }

  page(orgId: string, limit: number, before = Number.MAX_SAFE_INTEGER): Entry[] {
    const result: Entry[] = [];
    for (let index = this.#entries.length - 1; index >= 0 && result.length < limit; index--) {
      const entry = this.#entries[index];
      if (entry.orgId === orgId && entry.id < before) {
        result.push({ ...entry });
      }
    }
    return result;
  }
}
