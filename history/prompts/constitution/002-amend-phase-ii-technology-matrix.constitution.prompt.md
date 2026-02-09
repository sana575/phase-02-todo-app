---
id: 002
title: Amend Phase II Technology Matrix
stage: constitution
date: 2026-02-07
surface: agent
model: claude-sonnet-4-5-20250929
feature: none
branch: main
user: Sana
command: /sp.constitution
labels: ["constitution", "phase-ii", "technology-matrix", "amendment", "full-stack-web"]
links:
  spec: null
  ticket: null
  adr: null
  pr: null
files:
  - .specify/memory/constitution.md
tests:
  - none
---

## Prompt

Amend the global constitution technology matrix to reflect Phase II requirements as follows:

Phase II:
- Backend: Python REST API
- Database: Neon Serverless PostgreSQL
- ORM/Data layer: SQLModel or equivalent
- Frontend: Next.js (React, TypeScript)
- Authentication: Better Auth (signup/signin)
- Architecture: Full-stack web application

Phase I remains:
- In-memory console application only

Phase III and later:
- Advanced cloud infrastructure, agents, AI, orchestration

Rules:
- Authentication is allowed starting Phase II
- Web frontend is allowed starting Phase II
- Neon PostgreSQL is allowed starting Phase II
- No AI or agent frameworks until later phases

This amendment must preserve phase isolation and act as the authoritative technology policy.

## Response snapshot

Constitution amended from v1.0.0 to v2.0.0 (MAJOR version bump).

**Key Changes:**
1. Restructured "Technology Stack Constraints" → "Phase-Specific Technology Matrix" with phase-gated technology allowances
2. Redefined phase boundaries:
   - Phase I: Console-only (no database, no web, no auth)
   - Phase II: Full-stack web (REST API, Neon PostgreSQL, Next.js, Better Auth)
   - Phase III: Collaboration + Intelligence (merged AI features, real-time)
   - Phase IV: Scale (Docker, Kubernetes)
   - Phase V: Distribution (Kafka, Dapr)

3. Added explicit technology gates with "Prohibited" sections for each phase
4. Updated Phase Governance principle to include technology gate enforcement
5. Completely rewrote Phase Scope Definition to align with new technology matrix

**Sync Impact:**
- Templates reviewed: spec-template.md, plan-template.md, tasks-template.md (all ✅)
- No unresolved placeholders
- All phase constraints now explicit and enforceable

## Outcome

- ✅ Impact: MAJOR constitutional amendment establishing phase-gated technology policy; Phase II now permits full-stack web development with authentication and PostgreSQL
- 🧪 Tests: N/A (constitutional amendments are policy documents)
- 📁 Files: 1 file modified (.specify/memory/constitution.md)
- 🔁 Next prompts: Ready for Phase II specification via `/sp.specify` using newly permitted technologies
- 🧠 Reflection: Amendment successfully preserves phase isolation while enabling full-stack web development in Phase II; clear technology gates prevent premature use of AI/orchestration features

## Evaluation notes (flywheel)

- Failure modes observed: None
- Graders run and results (PASS/FAIL): Manual review - PASS (all placeholders filled, version incremented correctly, phase boundaries clear)
- Prompt variant (if applicable): N/A
- Next experiment (smallest change to try): N/A
