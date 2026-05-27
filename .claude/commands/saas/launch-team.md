---
name: "saas-team"
description: "Launch the full SaaS agent team to build or extend a SaaS product"
---

# SaaS Agent Team Launcher

This command activates the SaaS agent team for building production-grade SaaS applications.

## Team Members

| Agent | Role | Trigger keywords |
|-------|------|-----------------|
| `saas-orchestrator` | Lead coordinator, decomposes requirements and assigns work | "build saas", "new saas" |
| `saas-architect` | System design, multi-tenancy model, ADRs, scalability | "architecture", "multi-tenant" |
| `saas-auth` | Auth, RBAC, SSO, MFA, user lifecycle | "auth", "login", "permissions" |
| `saas-billing` | Stripe, subscriptions, metering, trials | "billing", "stripe", "pricing" |
| `saas-frontend` | Next.js, dashboards, onboarding, design system | "frontend", "ui", "dashboard" |
| `saas-api` | REST/GraphQL API, rate limiting, API keys, webhooks | "api", "endpoints" |
| `saas-database` | PostgreSQL, RLS, migrations, caching | "database", "schema", "migrations" |
| `saas-devops` | CI/CD, Docker, IaC, monitoring | "deploy", "ci/cd", "infrastructure" |
| `saas-growth` | Analytics, feature flags, A/B testing, email sequences | "analytics", "growth", "feature flags" |

## Usage

### Start a new SaaS project
```
Build a SaaS project management tool for software teams with:
- GitHub/GitLab SSO
- Per-seat pricing (Pro: $15/seat/month, Enterprise: custom)
- Kanban board, sprint planning, time tracking
- REST API + webhooks
- Deploy to Vercel + Supabase
```

### Extend an existing SaaS
```
Add usage-based billing to our existing SaaS — we want to meter API calls
and charge $0.001 per call above the plan limit
```

### Ask a specific agent
```
@saas-billing: How should I handle failed payments for annual subscriptions?
@saas-auth: Set up SSO with Azure AD for enterprise tenants
@saas-devops: Create a zero-downtime deployment pipeline for our Node.js API
```

## Execution Order

For a **full new SaaS**, agents run in this order:

```
Phase 1 (parallel):
  saas-architect  →  system design + ADRs
  saas-database   →  base schema + RLS

Phase 2 (parallel, after Phase 1):
  saas-auth       →  auth tables + flows
  saas-api        →  API structure + middleware
  saas-billing    →  billing schema + Stripe

Phase 3 (parallel, after Phase 2):
  saas-frontend   →  UI components + flows
  saas-devops     →  CI/CD + infra
  saas-growth     →  analytics + feature flags
```

## What the Team Produces

- **Architecture**: system diagram, ADRs, scalability plan
- **Database**: multi-tenant schema with RLS, migrations, indexes
- **Auth**: complete auth flows (JWT, OAuth, SSO, MFA, RBAC)
- **Billing**: Stripe integration, webhook handler, billing UI
- **API**: versioned REST/GraphQL with rate limiting and OpenAPI docs
- **Frontend**: Next.js app with dashboard, onboarding, settings
- **DevOps**: GitHub Actions CI/CD, Dockerfile, IaC, monitoring
- **Growth**: analytics instrumentation, feature flags, email sequences
