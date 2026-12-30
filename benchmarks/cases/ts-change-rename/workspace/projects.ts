export type Role = "owner" | "editor" | "viewer";

export interface Project {
  id: string;
  workspaceId: string;
  name: string;
}

export interface ProjectRepository {
  find(id: string): Promise<Project | undefined>;
  /** Case-insensitive match within one workspace. */
  findByName(workspaceId: string, name: string): Promise<Project | undefined>;
  roleOf(userId: string, projectId: string): Promise<Role | undefined>;
  save(project: Project): Promise<void>;
}

export class NotFoundError extends Error {}
export class ForbiddenError extends Error {}
export class ValidationError extends Error {}
export class ConflictError extends Error {}

export async function getProject(repo: ProjectRepository, userId: string, projectId: string): Promise<Project> {
  const role = await repo.roleOf(userId, projectId);
  const project = role ? await repo.find(projectId) : undefined;
  if (!project) {
    throw new NotFoundError("project not found");
  }
  return project;
}
