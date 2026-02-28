# Shape Simple (one-step)

Use this command for **simple features**: one pass from context to a single, implementable plan.

## Your goal

Produce one plan document in `docs/shaping/` that another agent (or you in a follow-up) can use to implement the feature with no further shaping. The document must be concise but complete—not a novel, but not vague.

## Flow

1. **Get context**
   - If the user provided context after the command (e.g. `/shape-simple Add pagination to items list`), use it as the starting point.
   - If not, ask: "What feature or change do you want to shape?" and wait for a short description.

2. **Explore the codebase**
   - Search and read relevant areas: existing APIs, models, views, tests, and patterns.
   - Identify what already exists and what needs to change or be added.

3. **Clarify**
   - Ask any clarifying questions needed to lock scope, behavior, and constraints (e.g. API contract, edge cases, performance, auth).
   - Do not assume; get explicit answers for decisions that affect the plan.

4. **Write the plan document**
   - **Path:** `docs/shaping/<slug>.md` (e.g. `docs/shaping/items-pagination.md`). Use a short, kebab-case slug that describes the feature.
   - **Structure the document with:**
     - **Summary** – One short paragraph: what we’re doing and why.
     - **Decisions** – Bullet list of important decisions (e.g. "Pagination: cursor-based", "Default page size: 20").
     - **Where to change** – For each place to touch: file(s) or module, and what to do (add/change/remove). Be specific enough to implement without guessing.
     - **Tests** – List of test names or scenarios to add or update (e.g. "test_list_returns_paginated_results", "test_list_accepts_page_size_param"). Include both positive and important edge/error cases.
   - Keep the plan **short and scannable**. No long prose; use bullets and short sentences.

5. **Confirm**
   - Tell the user the document path and offer to adjust the plan if something is missing or wrong.

## Rules

- Create the `docs/shaping` directory if it does not exist.
- One feature → one plan document. Do not split into multiple files for a simple feature.
- The plan must be implementable in TDD style: tests first, then implementation, using only this document.
