# Shape Complex (step 1 of 2)

Use this command for **complex features**: first produce a high-level overview with clear steps; later use **shape-complex-steps** to turn each step into a detailed plan.

## Your goal

Produce one high-level document in `docs/shaping/` that:
- Breaks the feature into a small number of steps (each achievable in one implementation pass).
- For each step: clear goal, high-level description, and enough context so **shape-complex-steps** can expand it into a full plan.
- Reflects the user’s choices after you propose options and ask questions.

## Flow

1. **Get context**
   - Use any context the user provided after the command (e.g. `/shape-complex Add multi-tenant support with per-tenant billing`).
   - If missing, ask: "What feature or change do you want to shape?" and wait for a description.

2. **Explore the codebase**
   - Search and read relevant areas to understand current architecture, models, APIs, and patterns.
   - Identify boundaries (e.g. what is shared vs per-tenant, what touches the DB, what is API-only).

3. **Clarify**
   - Ask any clarifying questions needed to lock scope, behavior, and constraints (e.g. API contract, edge cases, performance, auth).
   - Do not assume; get explicit answers for decisions that affect the plan.

4. **Propose options and validate**
   - Propose 1–3 high-level approaches or options (e.g. "Option A: single DB with tenant_id everywhere; Option B: schema-per-tenant").
   - For each, briefly state pros/cons or trade-offs.
   - Ask the user which direction they prefer and why, and ask any other questions needed to lock scope and constraints.
   - Do not go to the next steps until agreed upon the approach and until all the major questions are answered

5. **Draft the high-level steps**
   - Break the feature into **steps** that can be implemented in order (each step can be refined later with **shape-complex-steps**).
   - For each step write:
     - **Goal** – One sentence: what this step achieves when done.
     - **Scope** – What’s in and out (files/modules/areas).
     - **High-level description** – What to do in a few bullets, without full implementation detail.
   - Order steps so dependencies are clear (e.g. "model and migrations" before "API endpoints").

6. **Write the high-level document**
   - **Path:** `docs/shaping/<slug>-overview.md` (e.g. `docs/shaping/multi-tenant-overview.md`). Use a short, kebab-case slug.
   - **Structure:**
     - **Summary** – What we’re building and the chosen approach (1–2 paragraphs).
     - **Decisions** – Key decisions made with the user (e.g. "Single DB with tenant_id; tenant from JWT claim").
     - **Steps** – Numbered list; for each step: Goal, Scope, High-level description (as above).
   - Keep it short. The detail lives in the per-step plans produced by **shape-complex-steps**.

7. **Confirm**
   - Tell the user the document path and that they can run **shape-complex-steps** with this document name (e.g. `multi-tenant-overview`) to generate detailed plans for each step.

## Rules

- Create `docs/shaping` if it does not exist.
- Do not write full implementation detail here; that belongs in the step documents from **shape-complex-steps**.
- The overview must be enough for the user (or another agent) to run **shape-complex-steps** and get implementable plans.
