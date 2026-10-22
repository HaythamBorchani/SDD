# Recipe CRUD (2026-10-13): Validation

> How we know the feature is DONE. The agent runs every check and reports results.
> A feature is done only when every box is ticked AND every requirement ID in the
> coverage table has at least one passing check.
>
> Test-first: the tests below are written **before** the implementation (see `plan.md`, task group 2)
> and must fail first, then pass.

## Automated tests (`tests/test_recipes.py`)

Test names describe the behaviour and never contain the check ID. Each check names its test;
the names are written here in task group 2 of `plan.md`, when the tests are written.

### Create
- [ ] **V01** (R1) `POST /recipes` with valid body → 201, body contains `id`, `created_at`, `updated_at`. Test: `test_create_returns_201_with_id_and_timestamps`
- [ ] **V02** (R2) Title is trimmed (`"  Soup  "` → `"Soup"`); a title of only spaces → 422. Test: `test_create_trims_title_and_rejects_blank_title`
- [ ] **V03** (R2) Missing `title` → 422. Test: `test_create_without_title_returns_422`
- [ ] **V04** (R2) Empty `ingredients` list → 422; 101 ingredients → 422. Test: `test_create_rejects_empty_or_oversized_ingredient_list`
- [ ] **V05** (R2) `servings: 0` and `prep_minutes: -1` → 422. Test: `test_create_rejects_zero_servings_and_negative_prep_time`
- [ ] **V06** (C1) Two recipes with the same title can both be created. Test: `test_create_allows_duplicate_titles`

### List
- [ ] **V07** (R3) Empty DB → 200, `{"items": [], "total": 0}`. Test: `test_list_on_empty_db_returns_no_items`
- [ ] **V08** (R3) Three recipes → returned newest first. Test: `test_list_returns_newest_first`
- [ ] **V09** (R4) `limit=2&offset=1` returns the correct slice; `total` is still 3. Test: `test_list_paginates_with_limit_and_offset`
- [ ] **V10** (R4) `limit=0`, `limit=101` and `offset=-1` → 422. Test: `test_list_rejects_out_of_range_pagination`

### Read
- [ ] **V11** (R5) Existing id → 200 with every field from the Data table. Test: `test_get_returns_every_field`
- [ ] **V12** (R9) Unknown id → 404, `{"detail": "Recipe not found"}`. Test: `test_get_unknown_id_returns_404`

### Update
- [ ] **V13** (R6) `PATCH` title only → title changes, other fields unchanged, `updated_at` increases. Test: `test_patch_title_only_leaves_other_fields_unchanged`
- [ ] **V14** (R7) `PATCH` with `{}` → 200, `updated_at` unchanged. Test: `test_patch_empty_body_keeps_updated_at`
- [ ] **V15** (R2) `PATCH` with invalid value (`title: ""`) → 422. Test: `test_patch_invalid_value_returns_422`
- [ ] **V16** (C2) `PATCH` with `"description": null` clears it. Test: `test_patch_null_description_clears_it`
- [ ] **V17** (R9) Unknown id → 404. Test: `test_patch_unknown_id_returns_404`

### Delete
- [ ] **V18** (R8) Existing id → 204 with empty body, then `GET` → 404. Test: `test_delete_returns_204_and_recipe_is_gone`
- [ ] **V19** (R9) Unknown id → 404. Test: `test_delete_unknown_id_returns_404`

### Non-functional
- [ ] **V20** (NF1) Seed 1,000 recipes; `GET /recipes?limit=100` < 200 ms (marked `@pytest.mark.slow`). Test: `test_list_100_of_1000_recipes_under_200ms`
- [ ] **V21** (NF3) Create/update/delete each emit one INFO log containing the id (use `caplog`). Test: `test_create_update_delete_each_log_one_info_line_with_id`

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
