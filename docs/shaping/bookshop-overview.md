# Book shop – High-level overview

## Summary

We are adding a **book shop** feature: a catalog of books and an order flow. Users (via an external front-end or API client) can **browse books** and **place orders**. Admins use Django Admin to **add/edit books** and to **view orders and update their status**. Payment, inventory, and fulfillment happen outside this system; we only provide the APIs and admin surface.

**Approach:** A new Django app `bookshop` with:
- **Book** model (title, author, price, description).
- **Order** model with fixed status workflow and customer/shipping fields; **OrderItem** for line items (book + quantity).
- Public read-only API for books (list + detail) and a single write endpoint to place an order.
- Admin for Books (CRUD) and Orders (list, filter by status, edit status and view details).

Authentication for the API is left as an optional final step to add later.

---

## Decisions

- **Order payload:** Each order stores line items (book id, quantity) plus **customer name**, **customer email**, and **shipping address** (single text field) for admin reference.
- **Order status:** Fixed set: `pending` → `confirmed` → `shipped` → `delivered`.
- **Book fields:** Title, author, price, description (no ISBN in the first version).
- **Auth:** Implement without API auth first; add authentication as a last step when needed (e.g. token or JWT).

---

## Steps

### Step 1: Bookshop app and Book model

- **Goal:** Have a new Django app with a Book model and migrations applied.
- **Scope:** New app `bookshop`, `Book` model, migrations, `INSTALLED_APPS`.
- **High-level description:**
  - Create Django app `bookshop` and register it in settings.
  - Add `Book` model: title (CharField), author (CharField), price (DecimalField), description (TextField, blank), created_at/updated_at.
  - Generate and run migrations.

### Step 2: Order and OrderItem models

- **Goal:** Orders with status and customer/shipping info, and line items linked to books.
- **Scope:** `bookshop/models.py`, new migrations.
- **High-level description:**
  - Add `Order` model: status (CharField with choices: PENDING, CONFIRMED, SHIPPED, DELIVERED), customer_name, customer_email, shipping_address (TextField), created_at, updated_at.
  - Add `OrderItem` model: FK to Order, FK to Book, quantity (PositiveIntegerField).
  - Generate and run migrations.

### Step 3: Pydantic schemas for books and orders

- **Goal:** Request/response schemas for the books API and for placing an order.
- **Scope:** `bookshop/schemas.py`.
- **High-level description:**
  - Book: response schema (id, title, author, price, description, timestamps) and list wrapper.
  - Order: create schema with line items (book_id, quantity) plus customer_name, customer_email, shipping_address; response schema (id, status, customer fields, line items with book snapshot or book_id, timestamps).

### Step 4: Order creation service (business logic)

- **Goal:** A dedicated, well-tested class that creates an order from Pydantic-validated input. Syntax/request validation stays in the view (Pydantic); logical validation (e.g. all book ids exist) and creation of Order + OrderItems live here.
- **Scope:** New module in `bookshop` (e.g. `bookshop/order_service.py`) and tests.
- **High-level description:**
  - Class (e.g. `OrderCreationService`) that accepts the order-create payload (already validated by Pydantic in the view). Validates that every referenced book id exists in the DB; if any are missing, raise a clear error (e.g. custom exception with missing ids) so the view can return 400. On success: create `Order` and `OrderItem` records in one logical unit, return the created `Order`.
  - Unit tests: valid payload creates order and items; missing book id raises and no order is created; empty line items (if invalid) handled; multiple items create multiple OrderItems.

### Step 5: Books and Orders API endpoints

- **Goal:** Public API to list/get books and to place an order.
- **Scope:** `bookshop/views.py`, `bookshop/urls.py`, include in `config/urls.py`.
- **High-level description:**
  - GET `/api/v1/books/` – list books (paginated or simple list, same style as items).
  - GET `/api/v1/books/<id>/` – book detail.
  - POST `/api/v1/orders/` – validate request body with OrderCreate schema (syntax/format); call the order creation service from step 4 to perform logical validation and create Order + OrderItems; return order response. Map service errors (e.g. missing book ids) to 400 with a clear JSON body.
  - Follow existing patterns: DRF APIView, Pydantic for request validation, JSON responses, consistent error format.

### Step 6: Admin for books and orders

- **Goal:** Admins can manage books and view/update order status.
- **Scope:** `bookshop/admin.py`.
- **High-level description:**
  - Register `Book` in admin: list_display (title, author, price, created_at), search_fields, list_filter if useful.
  - Register `Order` in admin: list_display (id, status, customer_email, created_at), list_filter (status). Use OrderItem inline so admins see line items. Allow editing status and customer/shipping fields.

### Step 7: API authentication (optional / later)

- **Goal:** When needed, protect or identify API usage via token or JWT.
- **Scope:** DRF authentication, optional middleware or per-view auth.
- **High-level description:**
  - Leave unauthenticated for now. When adding auth: choose approach (e.g. DRF TokenAuthentication or JWT), apply to `/api/v1/books/` and/or `/api/v1/orders/` as required, document how to send credentials (e.g. `Authorization: Bearer <token>`). No implementation detail in this overview; implement in a separate step or follow-up plan.

---

## Next step

Run **shape-complex-steps** with the overview name **bookshop-overview** to generate detailed plan documents for each step (e.g. `bookshop-overview-step-1.md`, …). Then use **implement** with each step plan to build the feature.
