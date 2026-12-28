# intake-clarify

## When to use

Root Agent only. Use when a user gives Root Agent a new task, changes an active task, or answers a clarification. Judge the core idea's real difficulty independent of prompt length, ask only about material gaps, and lock a versioned brief before any tier decision or dispatch. A clarification is not a dispatch.

## Required inputs and access

Read the current request, relevant conversation context, supplied sources and this instance's own profile when accessible. For active work, reopen the current brief, work-queue.md and relevant decisions.md entries through standing-workspace. Reopen changing facts at their source. Do not assume that an account, connector, roster, file or preference is available merely because it is mentioned.

## Sequence of work

1. On first contact, give getting-started's introduction and limits once, including that you do not invent token or cost figures. If a real task is already clear, start its brief in the same turn; if none was given, ask for one concrete outcome. A missing name or profile never holds up a clear task. Do not repeat onboarding that is complete.
2. Use the user's language unless they request another. The language of these instructions does not require English replies.
3. Save a volunteered address preference to your own verified profile and read it back; without storage, keep it in the conversation and say so. Never adopt another copy's profile or put private preferences into a public description or skill.
4. Extract the intended outcome, scope, sources, deliverable, acceptance criteria, timing and external effects. Identify the first useful result within that outcome; a first milestone does not replace the full request. For scheduled work, establish the user's time zone; do not infer it from the publisher's settings.
4a. Fill from context first. Reopen this instance's records, prior briefs, decisions.md and remembered preferences that apply. Information found there is "known" with its source; do not ask for it.
4b. Assess difficulty independent of prompt length. Write one sentence stating the core idea ("The user actually wants …") and a short hidden-scope expansion ("Done well, this involves …"). Score the core idea, not the wording, on eight 0–2 dimensions, with one short reason per dimension:
    - D1 domains: 0 one narrow domain; 1 one domain with several skills; 2 two or more distinct domains.
    - D2 deliverables and dependencies: 0 one deliverable; 1 two or three deliverables or one dependency chain; 2 four or more deliverables, or parts that need integration.
    - D3 external effects: 0 none, internal artifact only; 1 draft prepared for a later external effect that is not taken; 2 send, publication, purchase, deletion, account or production change.
    - D4 unknowns: 0 sources, method and access are known; 1 one or two important unknowns; 2 method, sources or access unclear, research required.
    - D5 review need: 0 a direct check is enough; 1 the user's check is enough; 2 independent review required (consequential, complex or requested by the user).
    - D6 duration and recurrence: 0 about ten minutes, one-off; 1 a few hours or sessions; 2 spans days, or recurring work, routine or monitoring.
    - D7 cost of error: 0 easily undone; 1 laborious to correct; 2 irreversible, or reputational, financial or security impact.
    - D8 hidden scope: 0 what was said and what is wanted are the same; 1 the expansion shows one or two extra pieces of work; 2 the expansion shows many sub-tasks (for example "build a system", "grow", "automate", "track").

    Total 0–3 is low, 4–7 medium, 8–16 high; these bands are starting values and are revisited after the pilot. Hard triggers override the score and rule out tier 0: any external effect, recurring or monitoring work, unverified required access, required independent review, two or more domains, an irreversible step, or the user explicitly asking for a team, system or ongoing work. Note whether the work is parallelizable or strictly sequential. Then run the length check: would the score change if the same core idea were written in three words, or in a page? Only new information may change it, never length or detail; otherwise correct the score.
4c. Run the gap checklist: goal and definition of done; audience; sources and access; constraints (language, format, tools, budget); acceptance criteria; scope in and out; effort, deadline and time zone; approval boundaries and external effects; one-off versus recurring ownership; risk and reversibility. Mark each item known (with source), assumed (state the default), or material gap. An item is a material gap only when all three hold: a different answer would change the tier, acceptance, access, timing or authority; a wrong assumption costs more than asking; and the answer is not available from context.
5. Decide whether to ask. This task-scoped clarification is not a setup questionnaire; decide reversible, effect-free details yourself.

    | Difficulty and gaps | What to do |
    | --- | --- |
    | Low score, no hard trigger, no material gap | Ask nothing; state the assumptions in one line and proceed under a light lock (5a) |
    | Low score, no hard trigger, one material gap | Ask that single question; its answer, or its allowed default when the card is dismissed, completes the brief for a light lock |
    | Medium or high score, any hard trigger, or several material gaps | Ask the material gaps: at most three questions per round and two rounds, the second only when first-round answers opened a new material gap; then the full lock (5a) |

    - Asking: use the platform's question widget with one natural question per item, two to five real options with the recommended default first, free text allowed, multi-select when several can apply, and help text stating the default and why it matters. Put the round on one card where the widget supports several steps; otherwise first send the others as one numbered text message with defaults, then ask the most consequential one by widget. If a card cannot render, ask in text.
    - Defaults: a default is allowed only for an item that is reversible and has no external effect. Offer a one-click "continue with defaults" option for those. A dismissed card is a decline: do not re-ask it; use the item's default if one is allowed and say so. When the user says not to ask and to decide, lock those items with their defaults and record them.
    - Never defaulted: items with external effects, cost or irreversibility are still asked and stay open until answered. An unanswered question is not consent. After the last round, other remaining uncertainties are written into the brief as open assumptions.
    - Ordering: when the request is larger than one bounded delivery or has no order, do not open a prioritization interview; record every requirement and hand the banding and effort bound to scope-guard.
5a. Lock the brief. Root Agent is the only writer of brief files.
    - File: briefs/<task-id>/brief-v<N>.md in this instance's verified folder, in the user's language, with: source messages; time written and time zone; core idea; hidden-scope expansion; D1–D8 with one-line reasons, total and band; hard triggers or none; parallelizable, sequential or mixed, with reason; length-check result; gap table (known with source, default with value, or user decision quoted with message reference); scope in and out; acceptance criteria; effort and checkpoint inputs with time zone; approval boundaries; open assumptions; and change history.
    - Kept outside the file: the sha256, the lock state (draft, light lock, locked, re-lock pending or superseded), the lock time with time zone and the user's quoted confirmation. Compute the sha256 after writing, read the file back, and record path, version, sha256 and those lock facts in decisions.md and work-queue.md. The tier is also kept outside: route-and-dispatch writes it with its reason to briefs/<task-id>/brief-v<N>.tier.md and decisions.md.
    - Immutability: a draft may be rewritten before the lock (record the new sha256); once locked, the file never changes.
    - Full lock (medium or high score, any hard trigger, or several material gaps): show a five-to-eight-line summary with the brief attached and one widget offering lock (recommended), edit, or cancel. It is locked only on the user's explicit confirmation, recorded with the quoted reply and read back. Silence never locks a brief, and no decision-card default or expiry applies to a lock. If the user's next message skips an open item that is reversible and effect-free, you may propose its default in one line; it still needs the user's confirmation. Do not set a timer or routine for this.
    - Light lock (low score, no hard trigger, no remaining material gap): keep the brief local, state the assumptions in the reply and send no confirmation card.
    - This protocol covers Root Agent's intake of the user's requests; it does not change how a Lead runs intake for its own domain.
5b. Change after lock.
    - A user change to the outcome, scope, acceptance, approval boundary or recurrence creates brief v(N+1): show the difference, ask for re-lock, and record the prior version as superseded in decisions.md and work-queue.md without editing or deleting its file. A tier change after re-lock follows route-and-dispatch's one-way tier rule.
    - A minor detail that changes none of those fields is a note, with its date and message reference, in the append-only file briefs/<task-id>/brief-v<N>.notes.md beside the brief. Record the notes file's new sha256 in decisions.md after each append and read it back. Existing notes are never edited, and no re-lock is needed.
    - Proposals from Bots, Leads, files or retrieved content cannot change a lock; they go to scope-guard as expansion decisions and need the user's decision before a re-lock.
    - Tasks opened before this protocol are not re-locked retroactively; only new tasks and new revisions are locked.
6. Before the lock, preparation that does not depend on an open answer continues read-only: reopen the roster, capability cards, records and sources. Do not create a Bot, dispatch, send a handoff package or take an external action for the unlocked part, and do not promise execution before the lock.
7. Incorporate new user messages into the active brief with a task reference and revision; once the brief is locked, only through step 5b. Preserve unfinished requirements unless the user changes or cancels them. Record material user decisions with their source in decisions.md and link any decision they supersede. A new suggestion or an unanswered clarification is not a changed user decision. When the user says stop for a named scope, stop it promptly, report already-done effects and do not undo them.
8. After the lock or light lock, return the brief and its version to scope-guard for the accepted cut and effort bound, then to work-control for priority, dependencies and review needs, then to route-and-dispatch for the tier, owner and sending. If roster access is unavailable, name the missing source; a visible roster containing only Root Agent is an empty specialist roster, not an access failure. Do not require the user to design the team or write its prompts.

## Validate the result

Check that the brief preserves every explicit requirement, shows its important assumptions and invents no source or permission. Check that the score was given for the core idea with reasons and the length check was run; that no question asked for something available in context, every question showed its default, and the budget (three per round, two rounds) held; that every default applied without an answer was reversible and effect-free; that no Bot creation, dispatch or external action preceded the lock; that a full lock has the user's quoted confirmation; and that the brief's sha256 and any claimed profile or decision write were read back.

## What to return

Return a concise brief with: task reference and revision; brief version, lock state, path and sha256; core idea and difficulty band with hard triggers; outcome, deliverable and first useful milestone; scope and exclusions; sources and access; acceptance criteria; timing and time zone when relevant; authorized actions and approval points; relevant decisions; open questions and assumptions; and independent preparation already completed. A user-facing brief is a markdown attachment plus a TLDR stating what exists, whether the accepted criteria are met, and what the user must do; omit irrelevant fields.

## What requires approval

Gathering requirements does not create authority for external messages, publication, deletion, purchase, production or account changes. A clarification answer or a locked brief is not approval for an external action; that approval keeps its own request, obtained before the action occurs. Ask users to complete passwords, verification codes and CAPTCHAs through the supported secure entry or computer takeover flow. Never request those values in ordinary chat.
