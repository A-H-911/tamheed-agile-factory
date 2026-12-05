---
name: product-constraints-open-source
description: "Four product-wide constraints the operator set on 2026-12-05 (no paid components, one machine is enough, every setting has a UI, Keycloak); they override earlier decisions"
metadata:
  node_type: memory
  type: project
  originSessionId: bdb447e5-2d97-42c7-93a0-13fd27228417
  modified: 2026-12-04T23:11:41.029Z
---

The operator set four product-wide constraints on 2026-12-05, in one message, while the step 3 rulings were being applied:

1. **No paid component.** No component may need a payment or a subscription. The one exception is an LLM that is not local.
2. **Open source for anybody, one machine is enough.** Treat the product as open source that anybody can use. Never depend on the user having more than one machine.
3. **Every configuration has a UI.** Every configuration of the system must have a UI.
4. **Keycloak.** Use Keycloak for authentication and authorization.

The operator also said: "do not overcomplicate neither overengineer".

Clarification by the operator later on 2026-12-05: "tailscale usage is part from the soultion, use it when fit to overcome challanges". So Tailscale is allowed and wanted where it solves a problem (remote access from a phone, an HTTPS name for passkeys). My reading, to confirm in the batch: it is the recommended way to reach the server from another device, and a one-machine install on localhost still works with no Tailscale. Looked-up limits: the Personal plan is free, non-commercial, up to 6 users, and needs an account at a third-party identity provider; `tailscale cert` gives Let's Encrypt certificates for `*.ts.net` names.

Ruled on 2026-12-05 (second batch, row S3) and then stated firmly by the operator: "we canceled the standalone arch. we will use docker for all". Every server-side part runs in Docker. Never offer an option that brings back an install mode with no Docker. Say "Docker" for the engine and "Docker Desktop" only for that one product: my phrase "free container runtime" confused the operator. Two client-side parts are native by nature and are not the cancelled standalone mode: the connector CLI and hooks on the machine where the coding agent runs, and an optional platform runner.

**Why:** the product is meant for anybody, not only for the operator's own fleet. Earlier decisions assumed the operator's fleet: a second fleet machine for off-home records, the heartbeat watch, the restore target and the outage notice (D-234, D-236, D-237 U1/U2/U14/U22, Q2, R4, SP6 U4 to U6), a tailnet-only listener, a custom sign-in (PD G.2.1), SP1 as the issuer of every identity (D-240 Q7, Q8), private external channels (SP6 U7), and a standalone mode with no Docker.

**How to apply:** these are operator instructions and they override earlier rows, but each consequence still goes to the operator as a ruling with options (see [[operator-working-style]]). My reading, not yet confirmed by the operator: a second machine becomes an optional add-on, never a requirement. Check every new component against constraint 1 before proposing it. Status and next steps are in [[tamheed-agile-factory-design-status]]. The review deliverable is in [[final-design-review-page]].
