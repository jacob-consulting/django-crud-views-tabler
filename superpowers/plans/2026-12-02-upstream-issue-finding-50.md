# Upstream issue for finding 50 Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** File the upstream issue for finding 50 (nested indent moved onto the items) with a complete GSD handover,
and correct finding 50 and the status file here.

**Architecture:** No product code. Task 1 proves option A in a browser (upstream CSS patched by request
interception, never in the read-only checkout), then files the issue with that evidence. Task 2 updates the trackers
and pushes to PR #10.

**Tech Stack:** `gh` CLI, Playwright (Python via `uvx --with playwright`, `PLAYWRIGHT_NODEJS_PATH=$(which node)`),
the demo on a free port.

**Spec:** `superpowers/specs/2026-12-02-upstream-issue-finding-50-design.md`

## Global Constraints

- `../django-crud-views` is read-only: no edits there; patched CSS lives in the scratchpad and is served by
  interception.
- Issue repo `jacob-consulting/django-crud-views`, labels `enhancement`, `theming`; title exactly "Keep the
  experimental tree's nested indent when a framework's list utility resets margins (Tabler finding 50)".
- No phase number in the issue.
- Links pin commits: upstream stylesheet at `6a0fe2ab`, finding 50 at the Tabler commit that contains it.
- Commit to `feature/experimental-navigation`, push to PR #10.

## Review Focus

1. The issue's claim "stock Bootstrap tree unchanged by small text" — backed by the arithmetic (1rem × .875em =
   .875rem) and Bootstrap 5.3's `.small` rule, quoted in the issue.
2. Option A's narrow-screen limit: the patched rule must still zero the indent at the fourth nested level only —
   Task 1 Step 1 measures levels 1–4 at 375 px if the demo tree is deep enough, otherwise the issue says it was not
   exercised here.
3. Option A must not indent root items — Task 1 Step 1 measures a root `li`'s margin (0).
4. The theme override example (`.x-item .x-item`) must not hit root items — same measurement with the example rule
   injected.
5. Wrong numbers in the issue are expensive (upstream plans from them): every px value in the issue comes from
   Task 1's measurements.

---

### Task 1: Prove option A, file the issue

**Files:**
- Create (scratchpad only): patched copy of upstream `navigation.css`, a measurement script, the issue body

**Interfaces:**
- Produces: the issue number `#N` and URL, used by Task 2.

- [ ] **Step 1: Measure.** Copy upstream's `navigation.css` (6a0fe2ab) to the scratchpad; in the copy move
  `margin-inline-start: 1rem` from the `:where(... [data-cv-experimental-panel])` rule to
  `:where(... [data-cv-experimental-panel] > li)`, and the media rule's selector to `... ul[data-cv-experimental-panel] > li`.
  With the demo running, serve the copy for `**/navigation/navigation.css` and the theme CSS without its
  `.cv-tabler-tree-list .cv-tabler-tree-list` rule; on lot 7's cupping detail (1280 px) record: x-offset of a nested
  link vs. a root link, root `li` margin, nested `li` margin. Expected: nested offset 16px larger than root (as with
  the current theme rule), root margin 0. Repeat with an injected `.cv-tabler-tree-item .cv-tabler-tree-item {
  margin-inline-start: .75rem }`: nested offset 12px, root 0. Repeat without the patch: nested offset equals root
  (the bug).
- [ ] **Step 2: Write the issue body** in the shape of upstream #430: **Problem** (Tabler's `.list-unstyled {
  margin-inline-start: 0 }` vs. the `:where()` panel indent; Bootstrap's `.list-unstyled` is padding-only; the
  theme-reference claim about `mb-0`; Step 1's numbers; links), **Small text, for context** (why the stock tree is
  unaffected; Tabler keeps its own rule; not requested), **GSD handover** (Outcome; Decisions 1–5 from the spec,
  with the CSS before/after; Out of scope), **Acceptance criteria** (checkboxes, from the spec),
  **Downstream follow-up** (Tabler drops its rule and class after release).
- [ ] **Step 3: File it:** `gh issue create --repo jacob-consulting/django-crud-views --title "<exact title>" --label
  enhancement --label theming --body-file <body>`. Expected: an issue URL. Open it with `gh issue view N` and check
  the rendering of code blocks and links.

### Task 2: Trackers, commit, push

**Files:**
- Modify: `dev/crud_views_upstream_findings_roastery.md` (finding 50)
- Modify: `dev/crud_views_upstream_status.md` (2026-12-02 section)
- Add: the spec and this plan

**Interfaces:**
- Consumes: issue `#N` from Task 1.

- [ ] **Step 1: Finding 50:** replace the Bootstrap sentence with the corrected one (stock 1rem tree: `.875em` =
  `.875rem`, so stock small text is unchanged; the indent loss is Tabler's because Bootstrap's `.list-unstyled`
  does not touch margins); "Suggested upstream change" becomes "Filed as #N: move the indent onto the panel's
  items (`[data-cv-experimental-panel] > li`), keep it in `:where()`; after release, drop
  `.cv-tabler-tree-list .cv-tabler-tree-list` and the class. The small-text rule stays (Tabler's choice)."
- [ ] **Step 2: Status file:** in the 2026-12-02 section's #430 bullet, after "(new finding 50)", add "; the indent
  part filed upstream as #N".
- [ ] **Step 3: Verify** `uvx nox -s docs` → successful (unchanged published docs, sanity only).
- [ ] **Step 4: Commit** `docs: file finding 50 upstream (#N), correct its Bootstrap claim` with the spec and this
  plan; push to `origin feature/experimental-navigation`.
