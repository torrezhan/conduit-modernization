# Modernization of the Conduit (RealWorld) Flask API

Course project SFT7303 - Software Development Management and Reengineering.
Topic: **Dependency modernization and upgrade management** (topic 14).
Upstream: https://github.com/gothinkster/flask-realworld-example-app (last upstream commit: 2019-09-01).

## Quick start (Python 3.11+)

```bash
python -m venv .venv && source .venv/bin/activate
pip install -r requirements/dev.txt
pytest --cov=conduit            # 46 tests, ~86% coverage
flake8 conduit tests            # 0 violations
pip-audit -r requirements/prod.lock --no-deps   # 0 known vulnerabilities
export FLASK_APP=autoapp.py FLASK_DEBUG=1
flask run                       # dev mode, SQLite file dev.db
```

Production needs `CONDUIT_SECRET` (random, >= 32 chars) and `DATABASE_URL`; the app refuses to
start in prod mode with a missing/weak secret.

```bash
docker build -t conduit . && docker run -e CONDUIT_SECRET=$(openssl rand -hex 32) \
  -e DATABASE_URL=postgresql://... -p 5000:5000 conduit
```

## Reproduce the BASELINE ("before") measurements

```bash
git checkout v0-baseline
uv venv --python 3.8 .v38 && source .v38/bin/activate
# exact 2019 lockfile versions, with 3 binary-wheel overrides: docs/evidence/before/baseline_pins.txt
uv pip install -r docs/evidence/before/baseline_pins.txt pytest==3.6.3 pytest-cov==2.7.1
pytest --cov=conduit            # 31 passed, 1 failed, 83% coverage
pip-audit -r docs/evidence/before/baseline_pins.txt --no-deps   # 102 vulnerabilities in 14 packages
```

On Python 3.12 the 2019 lockfile does not even import (`SQLAlchemy 1.1/1.2` uses `collections.MutableMapping`).

## Rollback

| Level | Action |
|---|---|
| Code | `git revert <merge-commit>` or redeploy tag `v0-baseline` (Python 3.8 image) |
| Database | No schema change: DDL is identical (see `docs/evidence/*/schema_ddl.sql`; only the column order of `users` differs). No data migration to undo. |
| Sessions | Tokens issued before the upgrade are rejected (HTTP 422, `docs/evidence/after/old_token_check.txt`). Users re-login. Rolling back accepts the old tokens again; tokens issued after the upgrade carry a string `sub` and must be re-issued on rollback. |
| Config | Prod now requires `CONDUIT_SECRET`; keep the previous value (>= 32 chars) when rolling forward so that nothing is signed with a new key unexpectedly. |

## Evidence index

- `docs/evidence/before|after/pytest_coverage.txt` - test results and coverage
- `docs/evidence/before|after/pip_audit.json` - vulnerability audit
- `docs/evidence/before|after/static_metrics.txt` - radon (complexity, maintainability), LOC, flake8
- `docs/evidence/before|after/schema_ddl.sql` - generated DDL for SQLite and PostgreSQL
- `.github/workflows/ci.yml` - lint, tests with coverage gate (>= 80%), pip-audit, Docker build
- `git log --oneline v0-baseline..HEAD` - traceable change history
