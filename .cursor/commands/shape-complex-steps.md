# Shape Complex Steps (step 2 of 2)

Use this command **after shape-complex**: take a high-level overview document and turn each step into a separate, implementable plan document (same format as **shape-simple**).

## Your goal

- **Input:** The user gives you the **name of the high-level document** (e.g. `multi-tenant-overview` or the filename without `.md`). If not provided, ask for it.
- **Output:** One plan document per step, in `docs/shaping/`, with the same structure and level of detail as a **shape-simple** plan—so **implement** can run on any of them in TDD style.

## Flow

1. **Get the overview document name**
   - If the user provided it after the command (e.g. `/shape-complex-steps multi-tenant-overview`), use it.
   - Otherwise ask: "Which overview document should I expand? (e.g. multi-tenant-overview)"
   - Resolve to a file under `docs/shaping/` (e.g. `docs/shaping/multi-tenant-overview.md`). If the name has no `.md`, append it. If the file does not exist, say so and ask for the correct name.

2. **Read the overview**
   - Parse the steps from the document. Each step will become one plan document.

3. **For each step (in order)**
   - **Re-read codebase** for the areas that step touches (files, modules, tests).
   - **Draft the step plan** in the same format as **shape-simple**:
     - Summary (for this step only)
     - Decisions (for this step)
     - Where to change (files and what to do)
     - Tests (names/scenarios to add or update)
   - **Ask the user** for any clarifications specific to this step (edge cases, naming, API contract, etc.). Wait for answers before finalizing.
   - **Write the plan** to `docs/shaping/<overview-slug>-step-<N>.md` (e.g. `docs/shaping/multi-tenant-overview-step-1.md`). Use step numbers from the overview.
   - Repeat for the next step until all steps are done.

4. **Confirm**
   - List all created plan documents and remind the user they can run **implement** on any of them (e.g. `implement multi-tenant-overview-step-1`) to implement in TDD style.

## Rules

- Each step document must be **independently implementable** by **implement**: tests first, then code, using only that document.
- If a step depends on the result of a previous step (e.g. new model from step 1), the plan can refer to "as in step 1" or "using the Tenant model from overview" but must still list concrete files and test names for this step.
- Keep the same concise, scannable style as **shape-simple** (bullets, short sentences, no long prose).
