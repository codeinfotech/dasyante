# How to deploy

Current production setup. For local development see `how-to-start.md`.

---

## Where it runs

| | |
|---|---|
| **Public URL** | `https://deep.taile0f78b.ts.net` (Tailscale Funnel, stable) |
| **Server** | `ssh tyrone`, user `deep` — 112-core box on Tailscale |
| **Stack location** | `~/findingframe/` on the server |
| **Compose file** | `setup/docker-compose.server.yml` |
| **Reverse proxy** | Caddy on :8080 |
| **Backup route** | cloudflared quick tunnel (ephemeral) |

**Demo login:** `demo@findingframe.dev` / `demo1234`

> ⚠️ **Screen-share only.** The public URL serves MIMIC-derived report text for patient
> `10000935`. The PhysioNet data use agreement does not permit handing raw MIMIC text to
> non-credentialed people via a circulating link. A live demo *you* drive is fine; sending
> someone the link is not. This lifts once that text is swapped for synthetic — see
> `../6-next/plan.md`.

## The shape of it

```
Browser ─ HTTPS (Tailscale Funnel) ─ Caddy :8080 ─┬─ website :3000  (Next.js, same-origin /api)
                                                  └─ api     :8000  (FastAPI)
                                                       │
                                                       ├─► Supabase Postgres (schema ff, IPv4 pooler)
                                                       ├─► engine adapter ──► vendored engine
                                                       └─► worker (Postgres job queue) ──► OpenRouter
```

Single origin through Caddy, so there is no CORS to configure. The API connects as the
least-privilege `ff_app` role, never as superuser.

**Stack:** Supabase (Postgres 17 + Auth) · FastAPI · Next.js 14 · Docker + Caddy · OpenRouter
(DeepSeek-V4-Pro by default for cost; GPT-5.5 available).

## Commands

**Restart everything:**
```bash
ssh tyrone 'cd ~/findingframe && docker compose --env-file website/.env.local \
  -f setup/docker-compose.server.yml restart'
```

**Rebuild just the website:**
```bash
docker compose --env-file website/.env.local -f setup/docker-compose.server.yml build website
docker compose --env-file website/.env.local -f setup/docker-compose.server.yml up -d --no-deps website
```

**Turn the public URL on / off:**
```bash
tailscale funnel --bg 8080          # on
tailscale funnel --https=443 off    # off
```

**Apply database migrations:**
```bash
./2-product/setup/scripts/migrate.sh
```

**Re-vendor the engine** (only when the research engine moves):
```bash
FF_ENGINE_SRC=/path/to/engine/checkout ./2-product/setup/scripts/vendor_engine.sh
```
This refuses to vendor from an untraceable or dirty checkout, and pins the source commit
into `2-product/engine/VENDOR_SHA`.

## Secrets

Live only in `2-product/api/.env` and `2-product/website/.env.local`. Both gitignored, both
absent from this repo. Never commit them.

If you need the values, they are on the server and in the deploy snapshot referenced in
`../2-product/status.md` §7 — which is itself gitignored and must stay that way.

## Health check

```bash
curl -fsS https://deep.taile0f78b.ts.net/api/health
```
Should report `db:ok` plus the resolved engine SHA. The engine SHA in the response comes
from the vendored code itself (git checkout, else `VENDOR_SHA`), **not** from a hand-set
environment variable — so it always reflects what is actually running.

## Paths changed in this repo

If you are comparing against the original layout, the deploy paths moved:

| Was | Now |
|---|---|
| `infra/docker-compose.tyrone.yml` | `2-product/setup/docker-compose.server.yml` |
| `infra/docker/Dockerfile.backend` | `2-product/setup/docker/api.Dockerfile` |
| `infra/docker/Dockerfile.worker` | `2-product/setup/docker/worker.Dockerfile` |
| `infra/docker/Dockerfile.web` | `2-product/setup/docker/website.Dockerfile` |
| `backend/.env` | `2-product/api/.env` |
| `web/.env.local` | `2-product/website/.env.local` |

The compose build context is `2-product/`. **The server still has the old layout** — update
it on the next deploy, or keep deploying from the original repo until you cut over.
