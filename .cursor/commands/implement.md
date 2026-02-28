# Implement (TDD)

Use this command to implement a feature from a **plan document** produced by **shape-simple** or **shape-complex-steps**. Work in strict TDD order: tests first, see them fail, then implementation, then see them pass.

## Your goal

- **Input:** The user gives you the **plan document name** (e.g. `items-pagination` or `multi-tenant-overview-step-1`). If not provided, ask for it.
- **Output:** Code and test changes that match the plan; all listed tests added/updated and passing.

## Flow

1. **Resolve the plan document**
   - If the user provided a name after the command (e.g. `/implement items-pagination`), use it.
   - Otherwise ask: "Which plan document should I implement? (e.g. items-pagination or multi-tenant-overview-step-1)"
   - Resolve to a file under `docs/shaping/` (e.g. `docs/shaping/items-pagination.md` or `docs/shaping/multi-tenant-overview-step-1.md`). Add `.md` if missing. If the file does not exist, say so and stop.

2. **Read the plan**
   - Parse Summary, Decisions, Where to change, and Tests. You will implement exactly this—no extra features, no skipping tests.

3. **TDD cycle**

   **Phase A: Tests**
   - Add or update tests as specified in the plan (test names and scenarios from the document).
   - Run the test suite (e.g. `uv run pytest` with the right path/args). **Expect failures** (red)—we have not implemented the behavior yet.
   - If tests pass already, the plan may be satisfied by existing code, or the tests are wrong; re-read the plan and fix tests so they fail for the right reason.

   **Phase B: Implementation**
   - Change or add code exactly where the plan says (files and actions listed under "Where to change").
   - Follow the stated Decisions. Do not introduce new patterns or options not in the plan.
   - Run the test suite again. **Expect all relevant tests to pass** (green).
   - If any test fails, fix the implementation (or the test if the plan was ambiguous) until the suite passes.

4. **Confirm**
   - Summarize what was added/changed (files and test names).
   - Re-run the test command once more and report that tests pass.

## Rules

- **Tests before code.** Do not implement behavior before the tests that assert it exist and fail.
- **One plan document per run.** If the plan has multiple logical parts, implement them in the order that makes tests pass (usually the order in the document).
- **Stick to the plan.** Do not add features or tests not listed in the document. If something is unclear, ask the user or propose a small clarification to the plan.
- Use project conventions (Django, Pydantic, pytest, uv) as in the rest of the codebase.
