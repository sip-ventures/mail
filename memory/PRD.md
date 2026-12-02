# Studio Mail — PRD

## Original problem statement
Multi-tenant SaaS "Studio Mail": AI-chat email tool for artists (describe → draft from template → edit/reorder/swap images → approve → send). Stack: React + FastAPI + Supabase (Postgres + Auth + Storage). No MongoDB. Tenant isolation by Postgres RLS. User-owned schema (18 tables, trigger on_auth_user_created → handle_new_user creates profile, workspace, owner membership, brand row). Never trust workspace_id from browser. Calm gallery UI, warm neutrals, one accent, serif headings, responsive, small typed files by feature, no dead code.

## Architecture
- Frontend: CRA + TypeScript (.tsx), supabase-js (implicit flow) for auth. Public anon key fetched from backend `/api/config` (no Supabase key in bundle).
- Backend: FastAPI, httpx → Supabase Auth `/auth/v1/user` (token check, requires email_confirmed_at) and PostgREST with the user's JWT + anon key (RLS enforced). Service-role key unused.
- Endpoints: GET /api/health, GET /api/config, GET /api/workspace (via workspace_members of signed-in user).

## Implemented (2026-12-02) — STEP 2
- Sign-up / login / forgot / reset password / check-inbox (resend with cooldown); unverified users blocked (frontend guard + backend 403)
- Reset password only allowed from a real recovery link
- App shell: desktop sidebar (8 items, workspace card, sign out); mobile bottom bar (4 + More sheet)
- Home: prompt box + 4 suggestions; saves text in browser localStorage per workspace (cleared on sign-out); "AI drafting arrives next" card
- Empty states for Campaigns, Templates, Contacts, Recipes, Reports, Brand, Settings

## Implemented (2026-12-02) — PROMPT 2 Email engine
- backend/email_engine: typed design_json schema (14 block types, safe URLs, unique ids), Theme (brand_profiles + KD Kaur defaults), deterministic HTML (table-based, 600px, stacking, preheader) + plain-text renderer; 17 unit tests (tests/test_renderer.py)
- 3 system templates filled into existing rows via scripts/seed_system_templates.py (service role); "Collector thank you" and "Welcome" rows left empty and hidden
- Wordmark PNGs (Great Vibes, 2x, on-dark gold / on-light dark) in workspace-assets/<ws>/brand/, regenerated on name/colour change; logo upload replaces it (logo_url stores storage path)
- Frontend: Templates gallery with live thumbnails, preview page (Desktop / Mobile 375 / Plain text), Brand page (name, accent, soft bg, logo)
- Param's workspace brand set to KD Kaur Gallery defaults

## Backlog
- P0: AI drafting from templates (prompt → campaign draft); store prompts server-side (needs a table/grant decision from user)
- P1: Editor (text, reorder sections, swap images via workspace-assets), contacts import, sending
- P2: Open findings from test iteration_1 (duplicate signup notice, 401 auto-redirect, fetch timeout, auth-outage 5xx mapping, resend double-click, suggestion overwrite confirm)
