# Networth Tracker

A self-hosted web application built with Django and the Yahoo Finance API (`yfinance`) for tracking financial accounts, managing assets, and calculating total net worth in a single dashboard—with full responsive mobile support.

## What does this project do?

Networth Tracker helps you consolidate asset information from multiple brokerage, savings, or crypto accounts in one place. Because the project is open source and containerized with Docker, you can self-host it and keep your financial data under your own control instead of relying on third-party providers.

Users can manage accounts and assets, search tickers with live autocomplete, auto-fill asset details and prices from Yahoo Finance, refresh market prices on demand, and view totals converted into their preferred display currency.

### Main features

- **User authentication & profile** – registration, login, logout, and permanent account deletion.
- **Account management** – create, rename, and delete accounts (e.g., brokerage, savings, crypto).
- **Asset management** – add, edit (name, ticker, quantity, price, currency), and delete assets inside each account via native HTML `<dialog>` modals.
- **Ticker search autocomplete** – debounced search suggestions via `/search-tickers/` powered by `yfinance.Search`.
- **Auto-fill from ticker** – automatically populates currency, asset name, and current price via `/ticker-info/` when entering or changing a ticker (in both Add and Edit modals).
- **On-demand price refresh & optional auto-fetch** – refresh prices globally from the dashboard or per account; leaving the price field empty when adding or editing an asset fetches the latest market price automatically.
- **Multi-currency net worth conversion** – converts asset values into your chosen display currency (`USD`, `PLN`, `EUR`, or `GBP`) using live FX pairs from Yahoo Finance with per-request caching.
- **Responsive mobile version** – adapts layouts below `700px` with a wrapped navbar, full-width stacked actions, card-based asset list (replacing the table), and properly sized scrollable modals.
- **Readable formatting & stable ordering** – custom `spaced` template filter for non-breaking thousand separators and consistent insertion ordering (`Meta.ordering = ["id"]`) for accounts and assets.
- **Security & admin** – `@login_required` and `@require_POST` protection, strict per-user data isolation (`get_object_or_404` scoped to the logged-in user), and a configurable Django Admin path via `ADMIN_URL` (with `Account`, `Asset`, and `UserProfile` registered).

### Tech stack

- **Backend:** Python 3.12, Django 6.1, Gunicorn
- **Database:** PostgreSQL 15 (`psycopg` v3)
- **Frontend:** HTML, CSS, Vanilla JavaScript (Django Templates, native `<dialog>` & `<datalist>`)
- **External API:** `yfinance` (Yahoo Finance)
- **Configuration:** `python-dotenv`
- **Infrastructure & Deployment:** Docker, Docker Compose (separate base, dev, and prod configs), Nginx (reverse proxy & static file serving), Certbot / Let's Encrypt (`staticfloat/nginx-certbot` for HTTPS in production)
- **CI/CD:** GitHub Actions (automated test suite in Docker on push/PR to `main` and SSH deployment to production on push to `main`)
- **Tests:** `pytest`, `pytest-django`, `pytest-bdd` (Gherkin)

---

## What does it look like?

### Dashboard (Accounts & Net Worth)
![Dashboard](screenshots/home.png)

### Account Details & Assets
![Account details](screenshots/account_detail.png)

### Mobile version - Dashboard (Accounts & Net Worth)
![Dashboard](screenshots/home_mobile.png)

### Mobile version - Account Details & Assets
![Account details](screenshots/account_detail_mobile.png)

---

## Where can I watch it live?

The live version of the app is available here:  
**[Live Demo](https://networth.pukarowski.online/)**

- **Login:** `demo`
- **Password:** `demo1234`

---

## Prerequisites

Before running the project locally, make sure you have the following installed:

- [Git](https://git-scm.com/)
- [Docker](https://docs.docker.com/get-docker/) & [Docker Compose](https://docs.docker.com/compose/install/) (On Windows, make sure Docker is running in the system tray)

## How do I run it locally?

This project uses a base `docker-compose.yml` combined with either `docker-compose.dev.yml` (local development) or `docker-compose.prod.yml` (production with SSL).

1. **Clone the repository**

   ```bash
   git clone https://github.com/puxa7/networth-tracker.git .
   ```

2. **Configure environment variables**

   Create a `.env` file based on `.env.example` and fill in your values (`SECRET_KEY`, database credentials, `ADMIN_URL`, etc.):

   ```bash
   cp .env.example .env
   ```

   > **Note:** For local development, set:
   > - `APP_PORT=8000`
   > - `DEBUG=True`
   > - `ALLOWED_HOSTS=localhost,127.0.0.1`
   > - `CSRF_TRUSTED_ORIGINS=http://localhost:8000`
   > - `ADMIN_URL=secret-admin-panel/` *(include a trailing slash)*

3. **Build and start the containers**

   ```bash
   docker compose -f docker-compose.yml -f docker-compose.dev.yml up -d --build
   ```

4. **Apply database migrations and collect static files**

   ```bash
   docker compose -f docker-compose.yml -f docker-compose.dev.yml exec web python manage.py migrate
   docker compose -f docker-compose.yml -f docker-compose.dev.yml exec web python manage.py collectstatic --noinput
   ```

5. **Create an admin account (optional)**

   ```bash
   docker compose -f docker-compose.yml -f docker-compose.dev.yml exec web python manage.py createsuperuser
   ```

6. **Access the application**

   - **App:** `http://localhost:8000`
   - **Admin panel:** `http://localhost:8000/<your-ADMIN_URL>`

## Production deployment

Production uses `docker-compose.prod.yml` with `staticfloat/nginx-certbot` to serve the app over HTTPS with Let's Encrypt certificates. In addition to the base `.env` variables (with `DEBUG=False`), set:

- `CERTBOT_EMAIL` – email used for Let's Encrypt registration
- `CERTBOT_DOMAIN` – domain name pointed at your server
- `CSRF_TRUSTED_ORIGINS=https://<your-domain>`

Start the production stack with:

```bash
docker compose -f docker-compose.yml -f docker-compose.prod.yml up -d --build
docker compose -f docker-compose.yml -f docker-compose.prod.yml exec -T web python manage.py migrate --noinput
docker compose -f docker-compose.yml -f docker-compose.prod.yml exec -T web python manage.py collectstatic --noinput
```

The included GitHub Actions workflow (`.github/workflows/deploy.yml`) automatically runs the test suite in Docker on pushes and pull requests to `main`, and deploys to the server over SSH when tests pass on a push to `main`.

---

## Tests

### What do the tests cover?

Tests are written in BDD style using `pytest-bdd` (Gherkin feature files under `portfolio/tests/features/`) and cover:

- **Calculations (`calculations.feature`)** – asset total value (`price * quantity`), zero value when price is `None`, account total value summation, and multi-currency net worth conversion on the dashboard.
- **CRUD (`crud.feature`)** – creating an account and deleting an asset.
- **Security (`security.feature`)** – authentication redirects (`302`) for protected views and URLs, `405` rejection on `GET` requests to `POST`-only endpoints, isolating price refreshes to the logged-in user, and preventing cross-user access or modification (`404`).
- **Ticker search (`ticker_search.feature`)** – returning an empty result list for queries shorter than 2 characters and redirecting unauthenticated requests (`302`).

### How do I run tests?

```bash
docker compose -f docker-compose.yml -f docker-compose.dev.yml exec web pytest -v
```
