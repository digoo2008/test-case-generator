# AGENTS.md — test-case-generator

## This is a skill repo, not a code project

No build, no tests, no `package.json`. All content is markdown skill files that instruct AI agents how to generate test cases. The only executable is `scripts/generate_excel.py`.

## Architecture: Hook + Skill-First routing

`hooks/session-start.md` injects entry meta-rules at session start (session start hook), ensuring the agent always completes scene assessment and rule checks before any action.

`SKILL.md` is the **entry meta-rule layer** — it does no business logic, only rule enforcement + assessment + routing:

```
SessionStart Hook → inject meta-rules (priority, scene assessment, forbidden behaviors)
  → User trigger → scene assessment → load project memory →
  → route to skills/process/{analyze-codebase|design-test-cases}.md →
  → mandatory quality gate skills/quality/verify-coverage.md →
  → verification-before-completion (fresh evidence check) →
  → output → update project memory
```

Sub-skills are nested under:
- `skills/process/` — analyze-codebase.md, design-test-cases.md
- `skills/quality/` — verify-coverage.md (quality gate + verification-before-completion, **must not be skipped**)

Supporting structure:
- `hooks/` — SessionStart Hook configuration (`session-start.md` + `hooks.json`)
- `agents/` — test-reviewer.md (isolated context review agent)

## Skill file conventions

- All skill files use YAML frontmatter with at minimum `description:` (required for agent routing). Command files also use `trigger:`.
- The `name:` field in `SKILL.md` frontmatter is the canonical skill name used by editors (opencode/Cursor/Claude Code).

## Output conventions (important for portability)

- Generated artifacts go to `software-testing/output/YYYYMMDD_HHMMSS/`, **not** inside this skill directory.
- Project memory lives at `software-testing/memory/测试用例_项目记忆.md`.
- These paths are relative to the **user's project root**, not the skill install path.

## Excel generation

`scripts/generate_excel.py` takes a **JSON** file (not markdown) as input:
```
python generate_excel.py <input_json> <output_xlsx>
```
Requires `openpyxl`. Auto-detects CJK fonts per OS platform.

## Evals

`evals/evals.json` contains two eval prompts used to benchmark the skill's output quality. Eval files referenced use paths like `eval-files/login_prd.md` relative to the evals directory, not absolute.

## Installation target

This directory should be installed under the editor's skills path:
- opencode / Claude Code: `~/.claude/skills/test-case-generator/`
- Cursor: `.cursor/skills/test-case-generator/`
