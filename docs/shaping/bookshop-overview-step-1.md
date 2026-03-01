# Book shop – Step 1: Bookshop app and Book model

## Summary

Create the `bookshop` Django app and the `Book` model with title, author, price, and description. Register the app and apply migrations. No API or admin in this step.

## Decisions

- **Price:** `DecimalField(max_digits=10, decimal_places=2)`.
- **Strings:** `title` and `author` — `CharField(max_length=255)`; `description` — `TextField(blank=True)`.
- **Timestamps:** `created_at`, `updated_at` (auto_now_add / auto_now), same as `Item`.
- **Ordering:** `Meta.ordering = ["-created_at"]`; `__str__` returns `title`.

## Where to change

- **New app:** Create Django app `bookshop` (directory `bookshop/` with `__init__.py`, `apps.py`, `models.py`, `admin.py`; can use `python manage.py startapp bookshop` or equivalent).
- **`config/settings.py`:** Add `"bookshop"` to `INSTALLED_APPS` (after `"items"`).
- **`bookshop/models.py`:** Define `Book` with fields above and `Meta.ordering`; implement `__str__`.
- **Migrations:** Create and apply initial migration for `bookshop` (`bookshop/migrations/0001_initial.py`).

## Tests

Add `bookshop/tests/` (or `bookshop/tests/test_models.py`) with pytest-django:

- **`test_book_create`** — Create a `Book` with title, author, price, description; assert id, all fields, `created_at`/`updated_at` present and set.
- **`test_book_description_optional`** — Create a `Book` with description omitted or empty string; assert it saves.
- **`test_book_str`** — Create a `Book` with a given title; assert `str(book)` equals that title.

Run with: `uv run pytest bookshop/tests/ -v`.
