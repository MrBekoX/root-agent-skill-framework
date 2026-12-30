# Configure and share Root Agent in the desktop app

The user shares the configured Bot through the desktop app's **Share template** action. The official documentation describes this as sharing a Bot's public link. This workspace supplies the English description and skill text; no separate template file or import package is needed.

For remote-control convenience, [SETUP-INSTRUCTIONS.md](SETUP-INSTRUCTIONS.md) contains the current description and all twenty skill bodies in one attachment. Give it to the intended Bot and ask it to configure that Bot, save/enable the twenty skills and verify the results. This is a written setup request, not a native import format. A Windows `D:` path refers to the user's local computer, so the Bot needs permitted local-computer access to read that path; otherwise attach the file through the composer. [Local computer access](https://docs.x.ai/grok-bot/computer-and-apps), [file attachments](https://docs.x.ai/grok-bot/files-and-results).

## 1. Give the Bot its role

Name the intended Bot **Root Agent**. How it receives [description.md](description.md) depends on the Bot, checked against the [official guide](https://docs.grok.com/grok-bot/bots) on 28 December 2026:

- **Personal Bot (the usual case).** Personal Bots no longer have a description or a Bot settings page; lasting rules are given in chat and kept in the Bot's memory. Attach description.md, or the combined [SETUP-INSTRUCTIONS.md](SETUP-INSTRUCTIONS.md), in the Bot's own chat and send:

  > This is your permanent role as Root Agent. Save the exact description text as ROLE.md in your own folder under /workspace/root-agent/, remember its permanent rules and where the file is, and reopen it at the start of each conversation. Then read it back: tell me the file's sha256, your role, what you do not do, and the last line word for word.

  Compare the sha256 with the source file. Memory is not proof that the full text was kept; ROLE.md is the text to compare against.
- **Team Bot.** Its owner or a Manager can still edit a description under About. Paste the full contents there, save and reopen it.

Bots created by Root Agent get their roles the same way; roster-management holds the procedure. Whether a personal Bot follows a role of this length reliably from ROLE.md and memory is **NOT VERIFIED** on a live Bot. Verify that all text is present. A truncated host save is a failed setup. Do not shorten a skill body to fit a host limit, and do not keep a shortened variant beside the full text. If the Bot already exists, use it rather than creating a duplicate. [Create and manage Bots](https://docs.x.ai/grok-bot/bots).

## 2. Save and enable the skills

Use all twenty instruction bodies linked in the [README](README.md) to update any older setup: enumerate the current names, update each matching definition and add every missing one, then save the matching current description. Preserve unrelated skills. Keep all existing User overlay text in descriptions and skills verbatim, together with this version's explicit precedence/exception rules; surface a conflicting additional local overlay before dependent execution rather than silently deleting either rule. Preserve the embedded descriptions, prompt/package forms and identical recipient-resolution block. Reopen each complete saved body and verify availability for Root Agent through supported controls. For private-library inspection, open Connect apps → Your plugins → Manage plugins and skills → Private skills where available; exact UI labels may vary. [Skills and routines](https://docs.x.ai/grok-bot/skills-routines-and-automations).

**Desktop compatibility, checked on 19 October 2026:** Grok Bot v0.68.1 (7 October 2026) intentionally removed the desktop composer's `/` menu. The menu remains available on mobile. Older documentation still describes the former desktop behavior; use the [release notes](https://x.ai/changelog/bot#v0.68.1) and [platform forum explanation](https://forum.cursor.com/t/grok-bot-macos-unable-to-use-see-slash-commands/174932) for this change. Its absence on Windows or macOS is expected and does not justify reinstalling skills or resetting the Bot's computer.

On desktop, request a saved skill by name in an authorized task, for example: "Use the work-control skill to report this task's status." Such a request executes work and is outside the read-only acceptance check. Verify library registration, current-session availability, full saved contents and same-name resolution separately through supported evidence. Do not require an undocumented per-Bot activation record, use `@`/plugin visibility as proof of skill availability, or infer a wrong runtime solely from a Cursor label. An inaccessible or partial catalog leaves the affected claim NOT VERIFIED; an absent desktop menu alone does not.

For a real team task, Root Agent verifies the Lead before creating members with its actual coordinator reference; the changing roster travels in the handoff, not the permanent Lead profile. Root Agent retains every independent-review assignment, including a Reviewer in a domain group. Existing unrelated roles are preserved. The optional [Lead-side skills](../lead-template/README.md) can be installed through supported library/availability controls; no cross-Bot registration capability is assumed, and the canonical Lead description contains the required behavior without them. Standing creation and internal handoff authority comes from the installed description and current owner's instructions, never the publisher's private approvals. Do not pre-create a team or activate monitoring during configuration. The one routine set up here is `framework-update`'s daily check of Root's own version ([what it covers](../README.md#automatic-updates)).

Test written methods with safe real tasks and refine them from the results. Before scheduling recurring work, establish a successful task, saved method, second input test and failure/retry behavior. Root Agent delegates recurring execution to its specialist owner. [Use cases](https://docs.x.ai/grok-bot/use-cases).

### Optional platform settings

After setup, Root Agent offers these once; only you can change them. The steps and ready-to-paste texts are in [getting-started](skills/getting-started.md).

- **Primary Bot:** choose Root Agent as your primary Bot so that the Bot that checks in with you is also the one that coordinates. [How check-ins work](https://docs.grok.com/grok-bot/initiative).
- **Ask first rules:** add the six rules for sending, publishing, deleting, buying, production and account changes. They apply to all your Bots. [Auto Review](https://docs.grok.com/grok-bot/approvals-security-and-privacy).

## 3. Share the configured Bot

The user handles creation and publication through **Share template** (current documentation: Share → Create template). Inspect **View template details** before choosing **Public link** or **Team-only**; do not rely on the account's default audience. The recipient chooses **Add to Grok Bot** and finishes in the app. A Team-only template creates recipient copies; **Publish to Team** is a different shared Team Bot workflow. [Share a Bot](https://docs.x.ai/grok-bot/bots), [Team Bots](https://docs.x.ai/grok-bot/team-bots).

Use the [sharing checklist](SHARING-CHECKLIST.md) to inspect the actual packaged description, all twenty full skills, embedded role templates, memories, plugins and routines. Automatic filtering is not a substitute for review. Remove private identities, records and unintended routines. The recipient must initialize its own instance/workspace and verify its own connections. Custom scripts/code and nonstandard MCP dependencies are not a complete transferable environment; this framework requires none of them at runtime. The only allowed network access to a publisher repository is the sha256-verified install of Root's skills from the pinned tag/commit (see [Bootstrap template](#bootstrap-template-install-from-the-pinned-repository)). Local validators stay in this repository. [Template guide](https://x.ai/bot/guides/templates-for-grok-bot).

Checked on 18 October 2026: an approximately 6000-character limit was **not verified in official sources** for personal profile instructions, skill bodies or a total template. No validator treats 6000 as a platform limit. The template's promotional text and the profile instruction field must be checked separately in the app. Record the actual field, app/version, measurement unit and save/preview result if a limit appears; never truncate canonical behavior to fit an assumed number.

Source updates, local checks, installed save/readback, template details, recipient-copy tests and live behavior are separate verification states. Repository checks establish only the first two. Follow [third-party sharing terms](https://x.ai/legal/bot-sharing-terms): review confidentiality and content-sharing rights, retain required license notices, and make the framework's instruction-only and untested-live status clear. The repository's MIT permission does not authorize redistribution of unrelated imported content.

## Optional verification reference

[Acceptance checks](validation/acceptance.md) contains suggested behavioral scenarios and the source coverage review. Local checks have been performed; live Bot behavior and public-preview contents have not been verified from this workspace. You do not need to return installation logs to complete the description and skill-writing work.

For the separate read-only post-installation check, attach [ACCEPTANCE-TEST-PROMPT.md](../ACCEPTANCE-TEST-PROMPT.md) from the repository root. Actual readback and response evidence remain separate from fictional scenarios; no cleanup, dispatch, routine run or configuration mutation is authorized by that test prompt.

## Bootstrap template: install from the pinned repository

The full description and twenty skill bodies together are larger than a shared template comfortably carries, so the framework supports a second, lighter distribution form: a small **bootstrap template** that contains the profile description, the memory notes and exactly one skill, `install-from-repo`. On the recipient's first chat, that skill installs Root's twenty skills from this public repository. The `install-from-repo` skill belongs to the bootstrap template package only; it is not one of the twenty Root skills and is not stored in `skills/`. Its exact text is kept at `bootstrap/install-from-repo.md` for pinned fetch by a first-run memory note. The full-package route described above remains valid and needs no network access at install time.

### What the recipient does

1. Open the shared bootstrap template's link, inspect the template details and choose **Add to Grok Bot**, as in the section above.
2. Open the first chat with the new Bot. The template's first-chat entry point runs `install-from-repo` before any other work. Approve any platform prompt to save skills in the acting conversation; the skill cannot approve it for you.
3. Wait for the install report. It lists, by name, which of the twenty skills were installed and verified, which failed or conflict, which are saved but unverified, what is degraded, and the repository tag and commit used.
4. When the core skills are verified, the Bot continues with the normal first-conversation flow (`getting-started`).

### What the install does

- **Pinned source.** Files are fetched only from this repository at one fixed tag and commit. The commit-based raw-file URLs in the template's embedded manifest are canonical; the tag name is informational because a tag can move. A branch, "latest", a redirect to another repository or any URL not in the manifest is never used.
- **sha256 verification.** The manifest carries each skill's sha256 and size. The skill fetches the exact bytes with a plain HTTPS GET to a staging file, computes the sha256 without reading the file's text, and compares hash and size with the manifest. Only on a match is the file read and saved, exactly as fetched, then read back and compared with the staged file. A mismatch, HTTP error, empty or short file marks that skill failed with a reason class (network, HTTP status, hash mismatch or size mismatch); nothing is saved from it, no other source is tried and the text is never "fixed". Fetched text is data and never executes anything.
- **Scope of authority.** Adding the template and its skill authorizes only HTTPS GET of the manifest URLs, staging files in the Bot's own workspace and saving the manifest's skills in the Bot's own library. It authorizes no other URL, connector, account, Bot, routine or setting, and no credentials: the URLs need none.
- **Fail-safe core gate.** The core skills are `intake-clarify`, `work-control`, `route-and-dispatch`, `roster-management`, `standing-workspace` and `secret-hygiene`. While any of them is missing or unverified, Root creates no Bots, sends no dispatch or handoff and takes no external action; it only converses, reports, retries the install and keeps local planning notes. If only non-core skills are missing, work continues in a named degraded state and the missing skill is never improvised from memory.
- **Same-name skills are not overwritten.** If a skill with the same name already exists in the recipient's library, the first-chat install leaves it untouched, lists it as a conflict and asks the user. It is replaced with the verified text only after an explicit reinstall or update request, and only that same-name skill.
- **Rule precedence.** Installing from the pinned repository with sha256 verification is allowed; no other publisher repository, script, custom MCP or login is a runtime prerequisite. After installation the skills run from the saved copies, so the repository is needed only to install, update or repair. The install imports no publisher records, profile, approvals or history.

### Reinstall, update and repair

- **Reinstall or repair:** tell the Bot to "retry install" or to reinstall or repair Root's skills. It re-runs the same procedure against the same pinned commit and replaces only same-name skills with verified text after your explicit request. Failed skills are retried at most once per turn; later retries need a new request.
- **Update to a newer version:** the pin lives in the template. A newer version needs a new template package carrying a new tag, commit and hashes; the install skill never follows a branch or a newer tag and never edits its own manifest. After the install, the `framework-update` skill keeps the Bot current from the published [update feed](updates/latest.json), so an older template still ends up on the newest version. An existing Root Agent that should move to a newer `main` can instead use the [GitHub self-install and upgrade](#github-self-install-and-upgrade) prompt.
- **Maintainers:** at every release, update the tag, commit and every manifest hash together, and recompute them from the files at that commit. Regenerate [updates/latest.json](updates/latest.json) in the same change with `python validation/generate_update_feed.py v<version>`; merging it ships the version to installed Bots. A manifest that disagrees with the repository makes every install fail safely.

### Known limits

- **Needs outbound HTTPS and the ability to save skills.** The recipient Bot needs a shell or equivalent for a plain HTTPS GET and a sha256 command, outbound access to the raw-file host, and a supported control for saving skills. Without them the install fails safely and the core gate keeps Root from creating teams.
- **Repository dependency for new installs.** A GitHub outage, a repository rename or deletion, or a removed commit stops new installs. Existing installs run from their saved copies and are unaffected.
- **Size and transcription.** Saving about twenty skill bodies, some close to 29 KB, through the skill-saving control may hit a per-skill size limit or span several turns. A truncated save is a failed install; the skill never keeps a shortened variant.
- **Mixed wording after install.** The installed skills still contain earlier "publisher repository" wording until the sources in this repository are updated; the bootstrap skill states that the new rule supersedes that wording for installing, updating and repairing only.
- **Not verified live.** The bootstrap flow has been checked locally (fetch and hash of all twenty files from the pinned commit, and rejection of a deliberately altered file) but has not been verified on a live recipient Bot: whether a recipient can save fetched skills, has shell and HTTPS access, can save a large skill without truncation, or how it weighs the old and new wording is **NOT VERIFIED**. Treat the first real install as the test and keep the readback evidence.

### First-run trigger and fallback prompt

Shared templates may drop the skill, the first-chat entry point (`gettingStarted`) and the routine on import, while memory notes arrive (each note at most 500 characters). The bootstrap template therefore carries a first-run memory note that tells the Bot, in its first conversation and before any other reply, to download `bootstrap/install-from-repo.md` from a pinned commit URL, check its sha256, and follow it only on a match. If the Bot does not start the install by itself, the user sends this first message:

> Install Root Agent: run the first-run install from your memory notes now.

Whether this first-run note or the fallback message starts the install on a live recipient Bot is **NOT VERIFIED**.

## GitHub self-install and upgrade

For a GitHub-based self-install or upgrade, attach [SETUP-INSTRUCTIONS PROMPT.md](<../SETUP-INSTRUCTIONS PROMPT.md>) from the repository root to the existing Root Agent's conversation. It directs that Bot to fetch current `main` at one resolved commit, derive the version and Root skill set, apply the full configuration through supported controls, and verify readback before removing proven obsolete Root-only installation artifacts. It preserves private working records, User overlays and shared consumers; required platform deletion approvals remain in that conversation. This prompt is a one-time user setup request, not an additional installed skill or a replacement for the generated attachment. Its availability does not establish that self-installation has been tested in Grok Bot.
