# Recipe CRUD (2026-10-13): Validation

> How we know the feature is DONE. The agent runs every check and reports results.
> A feature is done only when every box is ticked AND every requirement ID in the
> coverage table has at least one passing check.
>
> Test-first: the tests below are written **before** the implementation (see `plan.md`, task group 2)
> and must fail first, then pass.

## Automated tests (`tests/test_recipes.py`)

Each test name starts with its check ID, e.g. `test_v01_create_returns_201`.

### Create
- [ ] **V01** (R1) `POST /recipes` with valid body → 201, body contains `id`, `created_at`, `updated_at`.
- [ ] **V02** (R2) Title is trimmed (`"  Soup  "` → `"Soup"`); a title of only spaces → 422.
- [ ] **V03** (R2) Missing `title` → 422.
- [ ] **V04** (R2) Empty `ingredients` list → 422; 101 ingredients → 422.
- [ ] **V05** (R2) `servings: 0` and `prep_minutes: -1` → 422.
- [ ] **V06** (C1) Two recipes with the same title can both be created.

### List
- [ ] **V07** (R3) Empty DB → 200, `{"items": [], "total": 0}`.
- [ ] **V08** (R3) Three recipes → returned newest first.
- [ ] **V09** (R4) `limit=2&offset=1` returns the correct slice; `total` is still 3.
- [ ] **V10** (R4) `limit=0`, `limit=101` and `offset=-1` → 422.

### Read
- [ ] **V11** (R5) Existing id → 200 with every field from the Data table.
- [ ] **V12** (R9) Unknown id → 404, `{"detail": "Recipe not found"}`.

### Update
- [ ] **V13** (R6) `PATCH` title only → title changes, other fields unchanged, `updated_at` increases.
- [ ] **V14** (R7) `PATCH` with `{}` → 200, `updated_at` unchanged.
- [ ] **V15** (R2) `PATCH` with invalid value (`title: ""`) → 422.
- [ ] **V16** (C2) `PATCH` with `"description": null` clears it.
- [ ] **V17** (R9) Unknown id → 404.

### Delete
- [ ] **V18** (R8) Existing id → 204 with empty body, then `GET` → 404.
- [ ] **V19** (R9) Unknown id → 404.

### Non-functional
- [ ] **V20** (NF1) Seed 1,000 recipes; `GET /recipes?limit=100` < 200 ms (marked `@pytest.mark.slow`).
- [ ] **V21** (NF3) Create/update/delete each emit one INFO log containing the id (use `caplog`).

## Coverage (every ID must appear at least once)

| Requirement | Checks |
|-------------|--------|
| R1 | V01 |
| R2 | V02, V03, V04, V05, V15 |
| R3 | V07, V08 |
| R4 | V09, V10 |
| R5 | V11 |
| R6 | V13 |
| R7 | V14 |
| R8 | V18 |
| R9 | V12, V17, V19 |
| NF1 | V20 |
| NF2 | A03 |
| NF3 | V21 |
| NF4 | M01 |
| NF5 | Command `alembic upgrade head` |
| C1 | V06 |
| C2 | V16 |

## Commands that must pass

```bash
uv run pytest -q                 # includes slow tests
uv run ruff check .
uv run ruff format --check .
rm -f test.db && DATABASE_URL=sqlite:///test.db uv run alembic upgrade head   # fresh DB, no errors
```

## Manual check

- [ ] **M01** (NF4) `uv run fastapi dev app/main.py`, open `/docs`: all five endpoints show schemas and examples; create a recipe and fetch it back.

## Architecture check (agent self-review against `specs/tech-stack.md`)

- [ ] **A01** No SQL or `Session` queries inside `app/routers/`.
- [ ] **A02** No FastAPI imports inside `app/services/`.
- [ ] **A03** (NF2) No SQL built with f-strings, `%` or `.format()` anywhere in `app/`.
- [ ] **A04** No table model returned directly from an endpoint.
- [ ] **A05** No new dependencies beyond `specs/tech-stack.md`.

## Report format

When done, reply with:
1. Every check ID above with ✅ / ❌ (and the reason for any ❌).
2. The coverage table, confirming each ID has at least one passing check.
3. Output summary of the four commands.
4. Anything that differed from `plan.md` and why.
