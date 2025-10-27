# Zencoder — Summary (v3)
*Generated:* 2025-10-26T22:27:07.970410Z

## Core Principles
- Short, non-persistent chats → persistent truth in `.zencoder/`.
- Agents own their phase; no pre-approval required (see Rule 3.3).
- CI + tests + registry = gatekeepers of quality.

## Key Components
- **Phase Registry:** `.zencoder/phase-registry/REGISTRY_INDEX.md`
- **Phase Truth Docs:** per-phase documents scaffolded from `PHASE_COMPLETION_TEMPLATE.md`
- **Handoff Capsules:** `.zencoder/handoffs/*.json` (one per agent session)

## Agent Lifecycle (per session)
1. Load context (registry + latest handoff)
2. Define smallest increment + ACs
3. Implement with tests
4. Update Truth Doc + Registry
5. Open PR with green CI

## Handoff Capsule (JSON)
Minimal required fields:
- `phase` (e.g., "B.3")
- `actions[]` (1+)
- `decisions[]` (0+)
- `next_phase`
- `next_actions[]` (1+)

Recommended extras: `artifacts[]`, `status`, `links.registry`, `links.truth_doc`.

## Input Requests (human-in-the-loop)
- Directory: `.zencoder/input-requests/`
- Each agent creates a small JSON when external data/decision is required.
- Fields: `phase`, `title`, `input_type`, `details`, `expected_path`, `status` (pending/provided/obsolete).
- Human updates `status` to `provided` and fills `provided_at`, `provided_by`, `notes`.
- Next agent reads pending/provided requests at startup.
