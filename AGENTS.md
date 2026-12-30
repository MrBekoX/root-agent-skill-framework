# Contributor and agent guide

Rules for people and AI agents changing this repository. `AGENTS.md` and `CLAUDE.md` carry the same text.

## What this repository is

Source texts for **Root Agent**, a coordinator Bot for Grok Bot: its profile description, twenty skills, canonical Lead and Specialist descriptions, and three maintenance scripts. This is a prompt and skill engineering project, not an application. The texts are pasted into Grok Bot or given to a Bot as a setup attachment. Nothing in this repository runs a live Bot.

## The model the texts must preserve

- Root Agent is the single entry point. It clarifies the request, bands the scope, sizes the structure, creates the Bots the work needs and delegates. It does not execute research, code, content or analysis, except tier 0 work: no external effects, one deliverable, roughly ten minutes.
- Tiers: **0** Root Agent itself; **1** one Specialist managed by Root Agent; **2** one Lead plus as many Specialists as the work's difficulty and complexity need, managed by the Lead; **3** one Lead per domain.
- In a Lead-managed domain the Lead writes and sends its members' task prompts. Root Agent keeps roster creation, reviewer selection and accountability for the whole request.
- A domain team is one Lead plus Specialists sized flexibly to the work, with no fixed headcount, subject to the actual group limit and with no nested teams; a team that would exceed the limit is split into separate Lead-managed teams. Use the platform's current capacity; do not reintroduce a fixed Bot budget.
- Recurring team or domain work binds to the Bot that executes it, never to Root Agent; Root owns only routines that concern itself.
- Do not propose changes that make Root Agent execute work, own team routines, or answer another Bot's approval request.

## Repository layout

```text
root-agent-template/     Everything that goes to Grok Bot (canonical source)
  description.md         Root Agent profile description
  skills/                Twenty skill bodies
  templates/             Canonical Lead and Specialist descriptions
  SETUP-INSTRUCTIONS.md  Generated; never edit by hand
  validation/            structural_check.py, generate_setup.py, generate_update_feed.py, acceptance.md
  updates/latest.json    Generated; the feed installed Bots read daily
lead-template/           Optional skills for Lead Bots, installed by hand
descriptions/            Paste-ready copies of Bot descriptions
```

## Skill files

- One skill per file in `root-agent-template/skills/`, named with a kebab-case English slug. A new skill is added to the `SKILLS` list in `structural_check.py`, the skill-list sentence in `description.md` (and its copy in `descriptions/root-agent.md`), both README skill tables, and the skill count everywhere it is stated; the check fails otherwise.
- Exactly six sections: `When to use`, `Required inputs and access`, `Sequence of work`, `Validate the result`, `What to return`, `What requires approval`.
- Instruction text is English. Bots reply in the user's language.
- A saved skill must be self-contained: it cannot rely on reading this repository. Refer to other skills by name only.
- The recipient-resolution block must stay byte-identical in `route-and-dispatch.md` and `lead-handoff.md`.

## Descriptions

1. A description holds permanent rules only: role, ownership, sources, style, approval boundary and exclusions. Task text belongs in messages, never in a description.
2. Write operationally: own this, pull from there, produce that, do not do X without approval. No motivational filler.
3. Every description ends with exactly this line:
   > Sending messages, publishing, deleting, purchasing, and production or account changes always require approval.
4. No generic helper Bots. Each Bot has one narrow ownership that fits in one sentence.
5. One owner per piece of work. Check existing roles for overlap before writing a new one.
6. Bot memory is not a source of truth. Steps with consequences reopen current data.
7. A Bot with durable work names its state folder under `/workspace/<slug>/`.
8. The templates in `templates/` must match their embedded copies in `skills/roster-management.md`.

## Routines

- The order never changes: run once and verify, save the method as a skill, then bind a routine.
- Every routine defines: behavior on missing or stale data; where partial completion is reported; whether a retry is idempotent; and the re-test condition when the source format changes.
- The owning Bot reports each run to Root Agent in 5–10 lines with evidence.

## Public payload hygiene

Texts that go to a Bot (`description.md`, `skills/`, `templates/`) must not contain credentials, API keys, tokens, verification codes, personal names, email addresses, absolute local paths, internal URLs, customer data or real task history. The one absolute URL allowed is the public update source in `framework-update.md`. `structural_check.py` enforces part of this; reviewers check the rest.

## Validation

```bash
cd root-agent-template
python validation/generate_setup.py     # regenerate SETUP-INSTRUCTIONS.md
python validation/structural_check.py   # must report 0 FAIL
```

## Versions

- `VERSION` holds the current version. Every release adds a matching dated entry at the top of `CHANGELOG.md`, newest first; `structural_check.py` fails when they differ. The entry starts with a one-paragraph summary; installed Bots show it to their users.
- **Shipping is a separate step.** Installed Root Agents update themselves from `root-agent-template/updates/latest.json` on `main`. After the release commit is merged and tagged, try it on one Bot, then run `python validation/generate_update_feed.py v<version>` and merge the result together with the new pins. That merge reaches every installed Bot within a day. A pull request may carry the release commit and the feed that names it; merge that one with a merge commit, never squash or rebase, or the named commit leaves `main`. Add `--ask-first` when a version changes approval boundaries or needs a user decision.
- To withdraw a bad version, publish a fixed higher version. Bots never downgrade.

## Changing behavior

- Never change a skill's behavior silently. List every behavior change as `old line → new line` in the pull request description.
- Do not claim live behavior was tested unless it ran in Grok Bot and the evidence can be shown. Acceptance scenarios otherwise stay NOT RUN.

## Working style

- Be concise and direct. If a design choice is weak, say so and give the alternative.
- When the output, scope, or one-off versus recurring nature of a change is unclear, ask all questions in one message before changing texts.
- Keep the technical terms skill, routine, description, handoff and dispatch as they are.
- Reply in the language the contributor uses.
