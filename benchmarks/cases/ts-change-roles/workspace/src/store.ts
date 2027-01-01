export type Role = "owner" | "admin" | "member";

export interface Member {
  orgId: string;
  userId: string;
  role: Role;
}

export interface MemberStore {
  find(orgId: string, userId: string): Promise<Member | undefined>;
  list(orgId: string): Promise<Member[]>;
  save(member: Member): Promise<void>;
}

export interface AuditLog {
  record(actorId: string, action: string, targetId: string): Promise<void>;
}
