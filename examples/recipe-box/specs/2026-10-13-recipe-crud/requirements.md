# Recipe CRUD (2026-10-13): Requirements

> The WHAT and WHY. No implementation details here.
> Owned by the human. The agent must not edit this file unless asked
> (exception: it may add items under "Clarifications" when running the `clarify-spec` skill).
>
> Every requirement has an ID. Every ID must be covered by at least one check in `validation.md`.

**Status:** draft → clarified → approved  ← _current: draft_

## Goal

A user can create, list, view, update and delete recipes through the API.
This is the foundation every later feature (tags, search) builds on.

## User stories

- **US1** As a user, I can add a recipe with a title, ingredients and steps, so I don't lose it.
- **US2** As a user, I can list my recipes, newest first, so I can browse them.
- **US3** As a user, I can open one recipe to read it in full.
- **US4** As a user, I can edit a recipe when I change it.
- **US5** As a user, I can delete a recipe I no longer want.

## Data: Recipe

| Field          | Type            | Rules                                              |
|----------------|-----------------|----------------------------------------------------|
| `id`           | integer         | Server-generated, read-only                        |
| `title`        | string          | Required, 1–120 chars after trimming whitespace    |
| `description`  | string \| null  | Optional, max 1000 chars                           |
| `ingredients`  | list of strings | Required, 1–100 items, each 1–200 chars            |
| `steps`        | list of strings | Required, 1–50 items, each 1–2000 chars            |
| `servings`     | integer \| null | Optional, 1–100                                    |
| `prep_minutes` | integer \| null | Optional, 0–1440                                   |
| `created_at`   | datetime        | Server-set on create, ISO 8601 UTC, read-only      |
| `updated_at`   | datetime        | Server-set on create and every update, read-only   |

## Functional requirements

| ID  | Story | Requirement |
|-----|-------|-------------|
| R1  | US1 | `POST /recipes` creates a recipe from a valid body and returns it with **201**, including `id`, `created_at`, `updated_at`. |
| R2  | US1 | Inputs are validated against the Data table; invalid input returns **422** with FastAPI's standard validation body. `title` is trimmed before validation. |
| R3  | US2 | `GET /recipes` returns `{ "items": [...], "total": n }`, sorted by `created_at` descending. |
| R4  | US2 | Pagination: `?limit=` 1–100 (default 20), `?offset=` ≥ 0 (default 0). Out-of-range values return **422**. `total` is the count of all recipes, not of the page. |
| R5  | US3 | `GET /recipes/{id}` returns the full recipe with **200**. |
| R6  | US4 | `PATCH /recipes/{id}` updates only the fields provided and bumps `updated_at`; returns **200**. |
| R7  | US4 | `PATCH` with an empty body `{}` returns **200** with the recipe unchanged; `updated_at` is **not** bumped. |
| R8  | US5 | `DELETE /recipes/{id}` removes the recipe and returns **204** with no body. |
| R9  | US3–5 | Any endpoint with an unknown `id` returns **404** with `{ "detail": "Recipe not found" }`. |

## Non-functional requirements

| ID   | Category       | Requirement |
|------|----------------|-------------|
| NF1  | Performance    | `GET /recipes` with 1,000 stored recipes and `limit=100` responds in under 200 ms on a developer laptop. |
| NF2  | Security       | All database access uses SQLModel/SQLAlchemy parameterised queries; no SQL built with string formatting. |
| NF3  | Observability  | Each create, update and delete is logged at INFO level with the recipe `id` (never the full body). |
| NF4  | API docs       | All five endpoints appear in `/docs` with request and response schemas and example bodies. |
| NF5  | Data integrity | Schema changes are delivered as an Alembic migration that runs cleanly on an empty database. |

## Out of scope (do NOT build)

- Tags, categories, search (later roadmap phases).
- Images or file uploads.
- Authentication / multiple users.
- Soft delete or undo.

## Clarifications

> Questions found during the `clarify-spec` pass, with the human's answers.
> A spec can only move to **approved** when no question is left unanswered.

| # | Question | Answer |
|---|----------|--------|
| C1 | Should duplicate titles be allowed? | Yes — duplicates are allowed; no uniqueness check. |
| C2 | Can `PATCH` set an optional field back to `null`? | Yes — sending `"description": null` clears it. Omitting the field leaves it unchanged. |
