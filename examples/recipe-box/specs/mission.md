# Mission

> Part of the project constitution (with `tech-stack.md` and `roadmap.md`).
> The WHY of the whole project. Changes rarely, and only deliberately.

## What we are building

Recipe Box is a small REST API that lets a home cook store, organise, tag and search
their own cooking recipes, so they stop losing recipes across notes, screenshots and bookmarks.

## Who it is for

- **Primary user:** one person managing their personal recipe collection.
- **Secondary user:** a future frontend (web or mobile) that consumes this API.

## Problems we solve

1. Recipes are scattered across many places → one place to keep them.
2. Hard to find "that soup recipe" again → tags, filters and full-text search.
3. Recipes copied from websites are messy → a clean, consistent structure.

## Principles (apply these when a spec is ambiguous)

1. **Simple over clever.** Prefer the boring solution that a beginner can read.
2. **The API is the product.** Clear endpoints, predictable errors, good `/docs`.
3. **Data is never lost silently.** Validate inputs; never drop fields without saying so.
4. **Small, finished increments.** Each feature is shippable and fully tested on its own.

## In scope

- Recipe CRUD, tags, filtering, full-text search.
- Importing a recipe from a URL (later phase).

## Out of scope (until this file says otherwise)

- Multiple users, accounts, authentication.
- Meal planning, shopping lists, nutrition calculation.
- A frontend UI (this repo is API only).

## Success looks like

- A user can add a recipe in one request and find it again in one search.
- Every endpoint is documented in `/docs` and covered by tests.
- A new contributor (human or agent) can ship a feature by reading only `specs/`.
