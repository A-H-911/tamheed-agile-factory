# Looked-up facts for the D-242 ruling batch

Read on 2026-12-05 from official documents, licence pages and the specifications. A research agent collected them. Each row gives its source. "Not settled by docs" marks a point that needs a hands-on test. Nothing here is a decision.

## A. Keycloak 26.8.2

| Question | Answer | Source |
|---|---|---|
| Licence and runtime | Apache-2.0, no fee. It needs OpenJDK 17, 21 or 25. Production databases: PostgreSQL, MariaDB, MySQL, MSSQL, Oracle | keycloak.org/server/supported-configurations, the LICENSE.txt of the Keycloak repository |
| Memory | About 1250 MB base for each instance | keycloak.org/high-availability/single-cluster/concepts-memory-and-cpu-sizing |
| Development database | The embedded development database is "not suitable for production" | keycloak.org/server/db |
| Modes | `start-dev`: HTTP is on and the host name is not checked. `start`: HTTP is off. It needs TLS and `--hostname`, or `--hostname-strict=false` | keycloak.org/server/configuration |
| HTTP in production mode | `--http-enabled=true` opens HTTP. It is meant for a proxy that ends TLS | keycloak.org/server/enabletls |
| HTTP per realm | "Require SSL: External requests" allows HTTP from loopback and from private addresses (10.x, 192.168.x, 172.16.x) | Server administration guide, SSL modes |
| Device authorization grant (RFC 8628) | Supported and on by default. Each client has a switch "Device Authorization Grant" | Server administration guide, capability config |
| Passkeys | Supported and on by default, not a preview. A realm switch "Enable Passkeys" | keycloak.org/server/features |
| TOTP and recovery codes | TOTP and HOTP are supported. Recovery codes are supported and on by default | Server administration guide, recovery codes |
| Brute-force detection | Off by default. Permanent or temporary lockout. Default 30 failures | Server administration guide |
| Fresh authentication | `prompt=login` or `max_age`, or an ACR step-up (`acr_values`). The claim `auth_time` proves the time of authentication. Lightweight access tokens do not carry it | Server administration guide, step-up flow; OpenID Connect Core |
| Service accounts | The switch "Service account roles" enables the client credentials grant. No refresh token by default | Server administration guide |
| Access token lifetime | The realm default is 300 seconds (source constant; the guide is silent) | Keycloak source, Constants.java |
| Token validation | Offline: verify the signature with the keys of `/protocol/openid-connect/certs`. Online: `/protocol/openid-connect/token/introspect` | keycloak.org/securing-apps/oidc-layers |
| Revocation | `/protocol/openid-connect/revoke`. A token that is validated offline lives until it expires ("must expire naturally"). A not-before push reaches only Keycloak adapters. The delay with introspection: not settled by docs | Server administration guide |
| Offline tokens | `scope=offline_access`. It survives a logout. It must be used every 30 days. An optional maximum of 60 days | Server administration guide, offline access |
| Roles and Authorization Services | Realm roles are global. Client roles are per client. Authorization Services adds resources, scopes, policies, permissions and UMA. It is an optional switch per client | Authorization services guide |
| Configuration | The Admin REST API matches the Admin Console. Server options (TLS, host name, database, features) are set by CLI, environment or `keycloak.conf`, not in the console | Server developer guide; keycloak.org/server/configuration |
| Import and export | `start --import-realm` reads `data/import/*.json` and skips a realm that exists. The containers guide says this "only make sense to do in Dev mode". Only CLI exports suit a backup | keycloak.org/server/importExport; keycloak.org/server/containers |
| Backup | The database, plus configuration and themes. A full restore list: not settled by docs | Upgrading guide |
| Install with no Docker | Install OpenJDK, unzip, run `bin/kc.sh start` (`kc.bat` on Windows) | keycloak.org/getting-started/getting-started-zip |

## B. MCP authorization (specification revision 2026-07-28)

| Question | Answer | Source |
|---|---|---|
| Authorization server | MUST: OAuth 2.1, RFC 8414 or OIDC Discovery, HTTPS endpoints. SHOULD: Client ID Metadata Documents. MAY: RFC 7591 dynamic client registration (deprecated) | modelcontextprotocol.io/specification/2026-07-28/basic/authorization |
| MCP server and client | The server MUST publish RFC 9728 metadata and check the token audience. The client MUST send the RFC 8707 `resource` parameter and use PKCE S256 | Same specification, security considerations |
| Keycloak as the authorization server | Documented. Revision 2025-03-26 is "Supported". Later revisions are "Experimental": RFC 8707 needs `--features=resource-indicators`, and Client ID Metadata Documents need `--features=cimd`. Alternative: audience mappers on client scopes. Anonymous dynamic registration needs the Trusted Hosts and Allowed Client Scopes policies | keycloak.org/securing-apps/mcp-authz-server |
| Claude Code | OAuth for HTTP servers: dynamic registration, Client ID Metadata Documents, or a pre-registered `--client-id`, `--client-secret`, `--callback-port`. Alternatives: a static `--header`, or a `headersHelper` command. The token endpoint must be HTTPS or loopback | code.claude.com/docs/en/mcp |
| OpenCode | OAuth by default for remote servers. Order: pre-registered `oauth.client_id`, Client ID Metadata Documents, dynamic registration. Static: `oauth: false` plus `headers`. No helper command is documented | opencode.ai/docs/mcp-servers |

## C. Free or paid

| Item | Answer | Source |
|---|---|---|
| GitHub Container Registry | Public images: free, anonymous pull, a GitHub account to publish. Private on the Free plan: 500 MB storage and 1 GB transfer each month, and container images are "currently free" | docs.github.com, product billing for GitHub Packages |
| GitHub Packages for npm | Free for public packages. Even an install needs a GitHub token | docs.github.com, npm registry |
| Homebrew tap | Any Git repository. Free. Homebrew is BSD-2-Clause | docs.brew.sh |
| Chocolatey | Community repository: free. Publishing needs an account API key. Downloads are rate-limited (20 per minute per IP address). A private feed is a folder share (unsupported) or the free ProGet. The CLI is Apache-2.0 | docs.chocolatey.org |
| Docker Desktop | Free for personal use, education, non-commercial open source, and businesses under 250 employees and 10 million dollars revenue. Otherwise it "requires a paid subscription" | docs.docker.com/subscription-billing/desktop-license |
| Other container runtimes | Colima: MIT. Podman Desktop, Rancher Desktop and Docker Engine: Apache-2.0 | Each project's LICENSE |
| Tailscale | Personal plan: 0 dollars, up to 6 users, non-commercial. It needs an account at a third-party identity provider. Headscale: BSD-3-Clause. WireGuard kernel code: GPLv2 | tailscale.com/pricing |
| ntfy | Apache-2.0 or GPLv2. Instant delivery on iOS needs `upstream-base-url` (ntfy.sh), which receives only the message id and a hash of the topic URL. Limits of that upstream with no account: not settled by docs. Android reaches a self-hosted server directly, with no Firebase | docs.ntfy.sh |
| Google ADK for Python, A2A Python SDK | Both Apache-2.0 | Each project's LICENSE |

## D. TLS and passkeys on a private network

| Question | Answer | Source |
|---|---|---|
| Secure context | HTTPS, or loopback (`localhost`, 127.0.0.0/8, ::1). `http://192.168.x.y` does not qualify | W3C Secure Contexts |
| Passkeys and IP addresses | WebAuthn refuses a host that is an IP address, so `https://192.168.x.y` also fails. A DNS name is required | W3C WebAuthn |
| Local certificate authority | Caddy's internal CA, step-ca (Apache-2.0) and mkcert (BSD-3-Clause) are free. Each device must install the root certificate. iOS: install the profile, then enable full trust. Android apps that target API 24 or later ignore user CAs by default | caddyserver.com/docs/automatic-https; support.apple.com; developer.android.com |
| Tailscale HTTPS | `tailscale cert` gets Let's Encrypt certificates for `*.ts.net` names. It needs the Tailscale service. Plan limits: not settled by docs | tailscale.com/docs |
| Let's Encrypt | Free. It validates a public DNS name. It gives no certificate for `localhost`. DNS-01 covers hosts that are not on the internet. A domain name has its own cost | letsencrypt.org/docs |

## Needs a hands-on test

- Keycloak over HTTP from a phone on the LAN, and VPN addresses (100.64.0.0/10) under "Require SSL".
- Passkeys on iOS Safari and Android Chrome under a local CA.
- The delay of introspection after a revoke, a logout or a not-before push.
- Claude Code and OpenCode sign-in against Keycloak: dynamic registration, a pre-registered client, the `resource` parameter, HTTPS from a local CA.
- The ntfy.sh upstream limits with no account.
- Keycloak idle memory, and a Keycloak restore drill.
- Docker Compose on Colima, Podman Desktop, Rancher Desktop and Docker Engine in WSL2.

## E. Exposing a home endpoint, and self-hosted forges (read 2026-12-05)

| Item | Answer | Source |
|---|---|---|
| Tailscale Funnel | It opens a local service to the public internet, and the caller needs nothing. It is on all plans (beta). It gives TLS on `<host>.<tailnet>.ts.net` only, on ports 443, 8443 and 10000, with bandwidth limits that cannot be set. The Personal plan is for non-commercial use | tailscale.com/docs/features/tailscale-funnel, tailscale.com/pricing |
| Tailscale node sharing and Serve | Sharing gives a user of another tailnet access to one machine. The recipient needs a Tailscale account. Serve is an HTTPS proxy inside the tailnet, and share recipients can reach it | tailscale.com/docs/features/sharing, tailscale-serve |
| ngrok free plan | It needs an account. Each month: 1 GB out, 20,000 HTTP requests, 3 endpoints, 1 user. One assigned stable domain. A warning page shows on browser requests. The agent runs under a revocable terms-of-service licence. Its commercial-use terms: not settled by docs | ngrok.com/docs/pricing-limits/free-plan-limits, ngrok.com/tos |
| Cloudflare Tunnel | A named tunnel needs an account and a domain on Cloudflare. A quick tunnel needs neither, but its host name changes at each start and it has no uptime promise | developers.cloudflare.com/tunnel |
| frp | Apache-2.0. It needs a second server with a public address | github.com/fatedier/frp |
| Forgejo v17 | GPL-3.0-or-later, free. It runs on SQLite. Official image | forgejo.org |
| Gitea v28.4 | MIT, free. It runs on SQLite. Official image | docs.gitea.com |
| Both forges: pull requests | `head.sha`, `merged`, `merged_at`, `merge_commit_sha`, and review states | Each API specification |
| Both forges: webhooks | push, pull request, release and review events. The review event names differ from GitHub's. Forgejo also sends `X-GitHub-Event` | forgejo.org/docs, Gitea source |
| Both forges: deploy keys, labels, releases | Read-only deploy keys per repository. Setting a label needs write permission. Releases, tags and branch protection have API paths | Each API specification |
| Both forges: tokens | Scopes `read:repository`, `read:issue`, `write:issue`. Forgejo also limits a token to chosen repositories. Gitea's specification has no such field | forgejo.org/docs/latest/user/authentication/token-scope |
| Both forges: private vulnerability reporting | Neither API has a security, advisory or vulnerability path | Each API specification |
| Both forges: API | Their own REST API under `/api/v1`. Field names resemble GitHub's. Forgejo may break its API at a major version | forgejo.org/docs/latest/user/api/usage |
| GitLab CE | MIT. PostgreSQL only. 8 GB memory minimum | docs.gitlab.com/install/requirements |

Needs a hands-on test: Funnel from inside a Compose service and its real bandwidth cap; webhook payloads against GitHub's; a non-maintainer setting labels; the memory use of each forge on SQLite; ngrok when its monthly quota is used up.

## F. Encryption format for security reports (read 2026-12-05, for SP7 U10)

| Fact | Value | Source |
|---|---|---|
| age reference implementation | Go, BSD-3-Clause, active. Latest release v1.4.0 on 2026-12-01 | github.com/FiloSottile/age |
| age in Rust and Python | rage (Rust, MIT or Apache-2.0: the repo holds both LICENSE-MIT and LICENSE-APACHE; the GitHub API shows only Apache-2.0). pyrage (Python bindings of rage, MIT), a small project | github.com/str4d/rage, github.com/woodruffw/pyrage |
| age keys | One small public key per recipient. A file can have several recipients. No signatures, no key expiry, no revocation: a key is replaced, never revoked | age(1) manual; GitGuardian age key page |
| OpenPGP libraries | Sequoia (Rust, LGPL-2.0 or later), with Python bindings pysequoia. GnuPG (GPL-3.0 or later) | sequoia-pgp.org |
| Cost | All of them are free and open source. None needs a service | the sources above |

Needs a hands-on test: none for the format choice. The library choice follows the server language (technology batch, D-245 L2).
