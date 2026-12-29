# engineering-standards

One skill with engineering standards for Claude Code and OpenAI Codex. It guides code changes (understand, plan, implement, verify, report) and code reviews, covering architecture, security and testing. Domain references load only when relevant.

## Install for Claude Code

```bash
git clone https://github.com/abylkhaiyrov/engineering-standards.git
cd engineering-standards
./install.sh claude
```

Installs to `~/.claude/skills/engineering-standards`, or under `$CLAUDE_CONFIG_DIR` if set.

## Install for Codex

```bash
git clone https://github.com/abylkhaiyrov/engineering-standards.git
cd engineering-standards
./install.sh codex
```

Installs to `~/.agents/skills/engineering-standards`.

`./install.sh` installs for both. To update, run `git pull` and rerun it. A different installed copy is replaced only after you confirm or pass `--force`, and it is backed up first.

## Usage

The agent can load the skill on its own. To invoke it explicitly:

- Claude Code: `/engineering-standards review the changes in src/`
- Codex: `$engineering-standards review the changes in src/`

To require it in a project, copy the block from [templates/agent-instructions.md](templates/agent-instructions.md) into the project's `CLAUDE.md` (Claude Code) or `AGENTS.md` (Codex).

## Structure

```
skills/engineering-standards/
  SKILL.md          core workflow and rules
  references/       architecture, security, testing, backend, frontend, ai-ml, devops
templates/          block for CLAUDE.md or AGENTS.md
install.sh          installer
```

## License

[MIT](LICENSE)
