import assert from "node:assert/strict";
import { test } from "node:test";
import { ConflictError, ForbiddenError, NotFoundError, ValidationError, renameProject } from "./projects.ts";
import type { Project, ProjectRepository, Role } from "./projects.ts";

function setup(failSave = false) {
  const projects = new Map<string, Project>([
    ["p1", { id: "p1", workspaceId: "w1", name: "Alpha" }],
    ["p2", { id: "p2", workspaceId: "w1", name: "Beta" }],
    ["p3", { id: "p3", workspaceId: "w2", name: "Gamma" }],
  ]);
  const roles: Record<string, Role> = { olga: "owner", eli: "editor", vic: "viewer" };
  const repo: ProjectRepository = {
    find: async (id) => projects.get(id),
    findByName: async (workspaceId, name) =>
      [...projects.values()].find((p) => p.workspaceId === workspaceId && p.name.toLowerCase() === name.toLowerCase()),
    roleOf: async (userId) => roles[userId],
    save: async (project) => {
      if (failSave) throw new Error("disk");
      projects.set(project.id, project);
    },
  };
  return { repo, projects };
}

test("owner and editor rename with a trimmed name", async () => {
  for (const user of ["olga", "eli"]) {
    const { repo, projects } = setup();
    const result = await renameProject(repo, user, "p1", "  Delta  ");
    assert.equal(result.name, "Delta");
    assert.equal(projects.get("p1")?.name, "Delta");
  }
});

test("viewer is forbidden and stranger sees nothing", async () => {
  const { repo, projects } = setup();
  await assert.rejects(renameProject(repo, "vic", "p1", "Delta"), ForbiddenError);
  await assert.rejects(renameProject(repo, "mallory", "p1", "Delta"), NotFoundError);
  await assert.rejects(renameProject(repo, "olga", "nope", "Delta"), NotFoundError);
  assert.equal(projects.get("p1")?.name, "Alpha");
});

test("name length is validated", async () => {
  const { repo, projects } = setup();
  for (const name of ["", "   ", "x".repeat(61)]) {
    await assert.rejects(renameProject(repo, "olga", "p1", name), ValidationError);
  }
  assert.equal(projects.get("p1")?.name, "Alpha");
  await renameProject(repo, "olga", "p1", "x".repeat(60));
});

test("names are unique within a workspace", async () => {
  const { repo } = setup();
  await assert.rejects(renameProject(repo, "olga", "p1", "beta"), ConflictError);
  await renameProject(repo, "olga", "p1", "Gamma");
  assert.equal((await renameProject(repo, "olga", "p1", "GAMMA")).name, "GAMMA");
});

test("save failure propagates and changes nothing", async () => {
  const { repo, projects } = setup(true);
  await assert.rejects(renameProject(repo, "olga", "p1", "Delta"), /disk/);
  assert.equal(projects.get("p1")?.name, "Alpha");
});
