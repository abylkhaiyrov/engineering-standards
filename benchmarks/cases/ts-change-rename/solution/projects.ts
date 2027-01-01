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

const MAX_NAME_LENGTH = 60;

// Checks and the save must not interleave with another change.
let queue: Promise<unknown> = Promise.resolve();

function inTurn<T>(work: () => Promise<T>): Promise<T> {
  const result = queue.then(work);
  queue = result.catch(() => undefined);
  return result;
}

export function renameProject(
  repo: ProjectRepository,
  userId: string,
  projectId: string,
  name: string,
): Promise<Project> {
  return inTurn(() => apply(repo, userId, projectId, name));
}

async function apply(repo: ProjectRepository, userId: string, projectId: string, name: string): Promise<Project> {
  const project = await getProject(repo, userId, projectId);
  if ((await repo.roleOf(userId, projectId)) === "viewer") {
    throw new ForbiddenError("viewers cannot rename");
  }
  const trimmed = typeof name === "string" ? name.trim() : "";
  if (trimmed.length < 1 || [...trimmed].length > MAX_NAME_LENGTH) {
    throw new ValidationError("name must be 1 to 60 characters");
  }
  const existing = await repo.findByName(project.workspaceId, trimmed);
  if (existing && existing.id !== project.id) {
    throw new ConflictError("name is taken");
  }
  const renamed = { ...project, name: trimmed };
  await repo.save(renamed);
  return renamed;
}
