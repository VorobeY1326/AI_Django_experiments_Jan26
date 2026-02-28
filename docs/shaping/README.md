# Shaping documents

This folder holds **plan documents** produced by the shaping workflow. They are used to implement features in a structured way (often via the **implement** command in TDD style).

## Commands

- **shape-simple** – One-step: describe the feature → get one plan doc (for simple features).
- **shape-complex** – Step 1: describe the feature → get one high-level overview with steps.
- **shape-complex-steps** – Step 2: give the overview doc name → get one plan doc per step (same format as shape-simple).
- **implement** – Give a plan doc name → implement it (tests first, then code).

## Naming

- Simple / overview: `docs/shaping/<slug>.md` or `docs/shaping/<slug>-overview.md`
- Step plans (after shape-complex-steps): `docs/shaping/<overview-slug>-step-<N>.md`

Example: `items-pagination.md`, `multi-tenant-overview.md`, `multi-tenant-overview-step-1.md`.
