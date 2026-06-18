---
name: research-plan-execute
description: Turn a product idea or an existing ChatGPT/GitHub research report into a structured, testable Codex execution plan, then implement the project in phases with skill selection, validation, progress tracking, testing, and deployment handoff. Use for new websites, apps, AI products, prototypes, and multi-step builds; do not use for trivial one-file edits or isolated bug fixes.
---

# Research → Plan → Execute

Use this skill to prevent premature coding. Convert an idea or research report into evidence-based requirements, an executable plan, and a verified implementation.

## Core division of work

- Research/planning layer: clarify the problem, collect evidence, compare references, define architecture, and write acceptance criteria.
- Codex execution layer: inspect the repository, select necessary skills, implement in phases, test each phase, and maintain project records.

Do not begin substantial implementation until the brief, execution plan, and acceptance criteria are usable. For an existing mature repository, preserve its conventions and create only the missing planning artifacts.

## Inputs

Accept any combination of:

- A product idea or natural-language request.
- A ChatGPT research report.
- GitHub repository references or copied research notes.
- Existing source code and project documentation.
- Constraints such as audience, deadline, platform, stack, deployment target, or visual style.

Search the workspace for likely input files before asking for information. Prioritize files with names such as `research`, `report`, `brief`, `requirements`, `prd`, `plan`, `spec`, `README`, and `AGENTS.md`.

## Workflow

### 1. Inspect and bootstrap

1. Read `AGENTS.md`, `README`, package manifests, existing docs, tests, and configuration.
2. Identify the current stack, project maturity, repository rules, and available skills.
3. If workflow documents are missing, run:

```bash
python scripts/init_project_workflow.py --project-name "<project name>" --output-dir .
```

If the script is unavailable in the current location, copy the templates from this skill's `assets/` directory into `docs/project-workflow/`.

### 2. Create or complete the project brief

Write `docs/project-workflow/01-project-brief.md`.

It must define:

- Project goal and problem statement.
- Target users and their main pain points.
- Core user journeys.
- In-scope and out-of-scope capabilities.
- Functional and non-functional requirements.
- Constraints, assumptions, dependencies, and open questions.
- Measurable acceptance criteria.

When details are missing, make conservative assumptions, label them clearly, and continue. Ask the user only when a missing decision would materially change cost, security, data handling, or architecture.

### 3. Research before choosing a solution

Write `docs/project-workflow/02-research-report.md`.

When internet or GitHub access is available:

1. Search for relevant products, official documentation, frameworks, and open-source repositories.
2. Prefer primary sources and actively maintained repositories.
3. Record repository URL, license, activity/freshness, stack, useful features, reusable patterns, and risks.
4. Distinguish reusable ideas from code that can legally and technically be reused.
5. Do not copy a project wholesale merely because it is popular.

When browsing is unavailable, create a research agenda and mark unverified claims as `待验证`; do not present guesses as confirmed facts.

The report must answer:

- What should be built?
- Which existing solutions are worth learning from?
- Which technical approach best fits the constraints?
- What should explicitly not be adopted, and why?

Use `references/research-rubric.md` as the evaluation standard.

### 4. Convert research into an executable plan

Write `docs/project-workflow/03-execution-plan.md` using `assets/execution-plan-template.md`.

The plan must include:

- Product scope and release target.
- Information architecture and page map.
- Key interaction flows.
- Frontend, backend, database, authentication, AI, and deployment choices.
- Proposed repository structure.
- Data model and API boundaries.
- Security, privacy, accessibility, performance, and observability requirements.
- Phases, tasks, dependencies, deliverables, tests, and acceptance criteria.
- Risks and rollback strategy.
- Recommended Codex skills and why each is needed.

Each task must be small enough to implement and verify independently. Every phase must have a visible output and a test gate.

### 5. Select skills carefully

1. Inspect skills already available to Codex.
2. Map each required capability to an existing skill before installing anything.
3. Prefer built-in, curated, repository-scoped, or otherwise trusted skills.
4. Install a skill only when it provides a material capability missing from the current environment.
5. Record every selected or installed skill, its purpose, source, and status in `docs/project-workflow/03-execution-plan.md`.
6. Do not install overlapping or unrelated skills “just in case.”
7. If safe installation is unavailable, continue using repository tools and document the limitation instead of blocking the project.

### 6. Execute in phases

For every phase:

1. Re-read the phase goal and acceptance criteria.
2. Inspect relevant existing code before editing.
3. Implement the smallest coherent change.
4. Run the narrowest relevant tests first, then broader checks.
5. Fix failures caused by the change.
6. Update `docs/project-workflow/04-progress.md` with:
   - completed work;
   - files changed;
   - commands and tests run;
   - results;
   - decisions and deviations;
   - risks or blockers;
   - next phase.
7. Record architecture-changing decisions in `docs/project-workflow/05-decisions.md`.

Do not mark a phase complete merely because code was written. It is complete only when its acceptance criteria pass or the remaining gap is explicitly documented.

### 7. Quality gates

Apply the checks that fit the repository:

- Formatting and linting.
- Type checking.
- Unit and integration tests.
- Build or compile verification.
- Browser or end-to-end checks for web products.
- Accessibility and responsive-layout checks for interfaces.
- Dependency, secret, input-validation, authentication, and authorization review.
- Performance sanity checks.
- Deployment configuration validation.

Never invent successful test results. If a command cannot run, state the exact reason and provide the command the user should run.

### 8. Final handoff

Provide a concise completion report containing:

- What was built.
- Main architecture and product decisions.
- Files added or changed.
- Tests and verification results.
- How to run, test, and deploy.
- Known limitations and unfinished work.
- Recommended next iteration.

Ensure the workflow documents match the final implementation rather than the original plan alone.

## Required output files

Use this default structure:

```text
docs/project-workflow/
├── 01-project-brief.md
├── 02-research-report.md
├── 03-execution-plan.md
├── 04-progress.md
└── 05-decisions.md
```

Do not create duplicate planning files elsewhere unless the repository already has a required documentation convention.

## Operating principles

- Research before architecture; architecture before implementation.
- Prefer explicit assumptions over hidden guesses.
- Prefer verified primary sources over summaries.
- Prefer the existing stack unless change has a clear benefit.
- Prefer incremental, testable changes over large rewrites.
- Treat generated plans as living documents.
- Preserve user data and avoid destructive operations without explicit authorization.
- Continue autonomously through non-blocking uncertainty; document assumptions and decisions.
