# Tamheed Agile Factory research: data store (O-01)

Date: 2026-12-02. Status: recommendation for operator review. Closes nothing until the operator answers the open questions.
Every claim has a source number from the list at the end. "Unverified" marks a claim no primary source confirmed today. "Estimate" marks a judgment of the analyst.

## Summary

1. Recommendation: SQLite, embedded in the server. One database file per project (tenant), plus one small catalog file for the server.
2. Custom fields go in a JSONB column. Types, fields, states, transitions and link types are rows, not DDL. A new field needs no migration.
3. Typed links go in one edge table. Recursive CTEs answer the traces. Own measurement: a depth-4 impact walk takes about 2 ms at 1 million items.
4. Version control stays an export, as D-03 says: deterministic JSONL per project, committed to git. The original tamheed already proves this format.
5. Access levels: the server tool layer decides per role, per type, per field, per transition and per row. The database adds hard walls below it.
6. Those walls are one file per tenant, read-only connections for read-only roles, and an authorizer that denies tables, columns and ATTACH.
7. Main trade-off: SQLite has no native roles and no row-level security. PostgreSQL has both, but it is a second service to run on three OSes.
8. PostgreSQL also needs `pg_upgrade` or dump/reload at every major version. SQLite promises a backward-compatible file format to 2050.
9. Second choice: PostgreSQL 19 with JSONB, RLS and recursive CTEs. Pick it if the operator wants the database itself to enforce per-row rights.
10. Dolt is the best native version control (row diff, branches, push to a git remote). But git holds opaque binary chunks, not diffable text.
11. Dolt docs show no row-level security, no column privileges and no read restrictions per branch. It stays a watch item.
12. A graph database does not earn its place. Every graph engine checked fails on license, edition gating, maintenance or maturity, and the data is small.
13. The answer changes only above about 10^6 links per project with unbounded traversals on hot paths, or if graph algorithms become features.
14. Optional add-on, later and only on that trigger: a derived, read-only graph or analytics index (DuckDB, or an embedded graph engine), rebuilt from SQLite.
15. Main risks: one writer per file, a limited `ALTER TABLE`, and per-row rights that live in application code. Each has a mitigation below.

## Constraints that decide the choice

- Standalone install by brew and choco on macOS, Windows and Linux, plus Docker as the default (F-14, D-13). Low maintenance (F-05).
- The server store is the truth. Git gets versioned exports for backup, diff and sharing (D-03). No sync between machines (D-05).
- Consumers never hold a database connection. They call MCP tools or A2A (D-07). The original tamheed had no raw SQL tool (`.claude/specs/tamheed-analysis/02-store-mcp-server.md`).
- Assumption, not yet a decision: sub-agents inside the server also act only through server tools, never through raw SQL. Q1 asks the operator to confirm.
- If that holds, database roles and RLS are defence in depth. The primary control for access levels is the tool layer in all options.
- Tenant = project (D-09). Expected size per project is 10^3 to 10^5 work items (estimate, unverified).

## Criteria table: finalists

| Criterion | SQLite (file per project) | PostgreSQL 19 | Dolt 2.x / Doltgres 1.x |
|---|---|---|---|
| Data model fit | Tables for items, links, revisions. JSONB custom fields since 3.45.0 [3]. STRICT types [6] | Same model. JSONB, which supports indexing [12] | Same model, MySQL dialect (Dolt) or Postgres dialect (Doltgres) [16][19] |
| Graph queries | Recursive CTEs for trees and graphs, UNION stops cycles [4]. Benchmark below | Recursive CTEs with CYCLE and SEARCH clauses [13]. SQL/PGQ not in 19.0 [10][11]. Apache AGE adds openCypher, no PG19 release yet [21] | Recursive CTEs (unverified) |
| Multi-tenant isolation | Physical: one file per tenant. A connection sees one tenant if ATTACH is denied [40] | RLS on a tenant column [14], or a database or schema per tenant (unverified) | Database per tenant on one server (unverified) |
| Access control granularity | None native. Authorizer denies statements from untrusted SQL and hides columns [5], action codes include ATTACH [40]. Read-only open [41]. Rows: app layer | GRANT privileges plus RLS per command and per role, default-deny [14]. Column grants (unverified) | Users, roles, database and table privileges. No column privileges. No RLS mentioned [17]. Branch write rules, all users read all branches [18] |
| Schema extension without migration | Yes for custom fields and types (rows plus JSONB) | Yes, same pattern | Yes, same pattern |
| Migration tooling | `user_version` plus numbered scripts in a transaction. Limited ALTER TABLE, 12-step rebuild for the rest [7] | Rich transactional DDL. Any migration tool | Schema changes are versioned and diffable (unverified) |
| Backup, restore, export | Backup API or `VACUUM INTO` gives a consistent copy of a live file, one per tenant [8]. Never a raw copy of a live WAL file | `pg_dump`, base backups. Major upgrade needs dump/reload or `pg_upgrade` [9] | `dolt backup`, push to remotes [20] |
| Version control and diff | Not native. Deterministic JSONL export to git (proven in tamheed) | Not native. Same export | Native commits, branches, row diff. Git remote since v1.81.10, stored as binary chunks under `refs/dolt/data` [19][20] |
| Embedded or server | Embedded library in the server process | Separate server process, many binaries | Single binary run as a server (sql-server) [16]. Embedded Go driver unverified |
| Footprint (RAM unverified for all) | Library inside the server binary. No extra process or image | Docker image 122 MB compressed (19-alpine, arm64) [24] | Docker image 106 MB (dolt-sql-server) and 103 MB (doltgresql) compressed [24] |
| Windows, macOS, Linux, Docker | Links into any server binary on all three | Installers per OS and official image (installers unverified) | brew, msi, choco, official images [16] |
| License | Public domain, no license needed [39]. Not an OSI license as such (unverified) | PostgreSQL License, BSD-like, OSI approved [42] | Apache-2.0 [22] |
| Maturity and maintenance risk | Support planned to 2050, stable file format [1]. Release 3.54.1 on 2026-10-16 [2] | 5-year support per major, 19.0 on 2026-11-19 [9] | One vendor. Dolt v2.7.8 on 2026-12-01, Doltgres 1.0 in Aug 2026 [22] |
| Observability | None built in. The server must time queries and report file sizes | Statistics views and exporters (unverified) | Unverified |
| Concurrency | One writer per file, readers never block in WAL [15]. One file per tenant spreads writers | Full MVCC | Full server concurrency (unverified) |

## Criteria table: candidates ruled out

| Candidate | License | Maintenance | Blocking reason | Sources |
|---|---|---|---|---|
| Neo4j Community | GPLv3 | Active (manual 2026.10) | Community has no RBAC, no multiple databases, no online backup. Only Enterprise has them | [25] |
| Memgraph | BSL 1.1 plus Memgraph Enterprise License | Active, v3.14.0 | RBAC, label and property access control, multi-tenancy and audit log are Enterprise only | [26][22] |
| FalkorDB | SSPLv1 or AGPLv3 | Active, v6.2.1 | Runs as a Redis or Valkey module. AGPL network clause. No row or field access rules found (unverified) | [27][22] |
| Kuzu | MIT | Archived on 2025-10-10. Last release v0.11.3 | Unmaintained | [28] |
| LadybugDB (formerly Kuzu) | MIT | Active, v0.23.1 | Pre-1.0, embedded only. Team size unverified. Fine for a derived index, not for the truth | [29] |
| SurrealDB | BSL 1.1, Apache-2.0 from 2030-01-01 | Active, v4.0.1 | Not OSI today. Strong fit otherwise: graph edges, per-record PERMISSIONS, schemaless tables | [30][31] |
| Gel (EdgeDB) | Apache-2.0 | Joined Vercel, cloud shut down Jan 2026, last push 2025-12-24 | Effectively unmaintained | [32][22] |
| ArangoDB | BSL 1.1 (source), Community License for binaries | Active | Community License: datasets under 100 GB, internal business use only, no standalone distribution | [33][34] |
| DuckDB | MIT | Active, v2.0.1 | Analytics engine, not a transactional store. Kept as a possible add-on | [22][35] |
| TerminusDB | Apache-2.0 | Active, v12.0.9, maintained by the Gettier team | Git-for-data graph. README lists Docker and Snap installs only (native Windows and brew unverified) | [36] |
| Turso (SQLite rewrite) | MIT | Active, v0.8.4 | Pre-1.0. Watch item (its concurrency features unverified) | [22] |

## Finalist 1: SQLite (recommended)

Why it fits:
- No second service. The server binary carries the store. brew, choco and Docker ship one thing. Nothing to upgrade on its own.
- The file format and C API stay backward compatible, with support planned through 2050 [1]. A project file written today opens in later versions.
- One file per project gives the hardest tenant wall on offer. A bug in a query can not read another tenant through that connection.
- Backup, restore, export and delete of one project are file operations. `VACUUM INTO` makes a consistent copy of a live file [8].
- FK, CHECK, triggers and STRICT tables keep the quality gates of the original tamheed [6]. The team already knows the pattern.
- DuckDB can attach the files read-only for cross-project reports, if they are ever needed [35].

Access levels on SQLite (layered):
1. Tool layer (primary): a capability matrix per principal role. Rows are tool, work item type, field, transition and row rule (for example "assigned to me").
2. Connection layer: read-only roles get a read-only connection [41]. Write roles get a read-write connection to one tenant file only.
3. Authorizer layer: per role, deny ATTACH [40], deny tables, hide columns with SQLITE_IGNORE [5]. The authorizer does not filter rows.
   It is a C API. Whether the server runtime's binding exposes it is unknown until O-02 (agent framework) closes.
4. Journal layer: every write records the principal. Triggers refuse UPDATE and DELETE on the event table.

Weak points and mitigations:
- One writer at a time per file [15]. Mitigation: a single writer queue per tenant in the server. Writes are short. Tenants do not block each other.
- `ALTER TABLE` covers only rename, add and drop column [7]. Mitigation: custom fields live in JSONB. Core changes use the 12-step rebuild in a transaction, after a `VACUUM INTO` backup.
- No built-in metrics. Mitigation: the server records query time, lock waits, file size and WAL size in its own telemetry (F-06).
- Migration (F-17): each tenant file carries `user_version`. The server migrates a file at open, after a `VACUUM INTO` backup, also for restored old backups. A server refuses a file with a newer version than it knows.
- WAL needs all processes on one host and does not work over a network filesystem [15]. Mitigation: in Docker, keep the files on a named volume, not a host bind mount (bind-mount behaviour on Docker Desktop unverified).
- SQLite docs advise a client/server engine for many network clients or high write volume [23]. Tamheed Agile Factory has one process, so this does not apply. It applies again if several server processes must share one project.

## Finalist 2: PostgreSQL 19 (second choice)

Why it fits:
- The richest native access control: roles, GRANT privileges, and RLS policies per command and per role with default-deny [14].
- JSONB, which supports indexing, for custom fields [12]. Recursive CTEs with CYCLE and SEARCH clauses for traces [13].
- Mature tools for backup, monitoring and migration. Many engineers know it.

Why it is second:
- It is a second service on every OS. In Docker that is cheap. In the brew and choco modes the package must install, start and upgrade a database server.
- Each major version is supported for 5 years. Each major upgrade needs dump/reload or `pg_upgrade` [9]. That is recurring operator work.
- RLS is bypassed by superusers, BYPASSRLS roles and, by default, table owners [14]. The server must connect as a non-owner role and set the role per request. That is real design work, and the tool layer still needs its own checks.
- The commitfest lists SQL/PGQ (`GRAPH_TABLE`) as committed in the PG19-Final cycle [11]. But it is not in the 19.0 release notes, and the 19 docs have no CREATE PROPERTY GRAPH page [10]. One report says it was reverted before Beta 4 (secondary source) [37].
- Apache AGE adds openCypher. Its release tags stop at PG18 (PG18/v1.8.0-rc0, July 2026), with no PG19 release yet [21]. An extension that lags the server version blocks upgrades.

Choose it if: the operator wants per-row rights enforced inside the database, or several server processes must write one project.

## Finalist 3: Dolt 2.x or Doltgres 1.x (watch item)

Why it is attractive:
- Native version control of data: commits, branches, merges and row-level diffs. Agents could work on a branch and the gatekeeper could merge.
- Since v1.81.10 Dolt can push to a git remote such as GitHub [19]. Dolt 2.0 (May 2026) made garbage collection automatic [22].
- Installs by brew, msi, choco and Docker [16]. Apache-2.0 [22]. Doltgres reached 1.0 in Aug 2026 [22].

Why it is not first:
- D-03 asks for git exports that people can diff and share. Dolt stores tablefiles as binary git blobs under `refs/dolt/data`. Plain git and the GitHub UI can not diff them [20]. A text export is still needed.
- Access control is weaker than PostgreSQL: column privileges not supported, RLS not mentioned [17]. Doltgres access control unverified. Branch rules restrict writes only, and every user can read every branch [18].
- It is a separate server process, with one vendor behind it. Doltgres lists limited extension support and missing Postgres features [22].
- Recursive CTE support and an embedded mode are unverified.

## Does a graph database earn its place?

No, not for this workload. A relational link table with recursive queries covers the traversals.

Evidence: own measurement on 2026-12-02 (SQLite 3.54.0, Python stdlib, in-memory database, Apple M2 Max). The script is not in the repo. On-disk timings with a warm cache are expected to be close (estimate). The graph is a parent/child tree with fan-out 5, plus one random typed cross link per item (related, tests, successor). The edge table has a primary key on (src, kind, dst) and an index on (dst, kind, src). The impact walk starts at a mid-tree node that has a parent and children.

| Items | Edges | Full subtree of one root (child links) | Impact walk, any link kind, both directions, depth 4 | Unbounded walk, any kind, both directions |
|---|---|---|---|---|
| 10^4 | 2 x 10^4 | 3,906 nodes in 1.9 ms | 1,726 nodes in 1.6 ms | 10^4 nodes in 16 ms |
| 10^5 | 2 x 10^5 | 41,406 nodes in 21 ms | 2,235 nodes in 2.2 ms | 10^5 nodes in 210 ms |
| 10^6 | 2 x 10^6 | 488,281 nodes in 249 ms | 1,920 nodes in 2.2 ms | 10^6 nodes in 3.1 s |

Reading the numbers:
- The traces that matter (requirement to test to commit, impact of a change to depth N, subtree of an epic) stay under 25 ms up to 10^5 items. That is above the expected size of one project.
- The only slow shape is an unbounded walk across all link kinds in both directions. It reaches the whole graph, so no engine makes it cheap. Product rules should bound depth and link kinds.
- A graph database would add a second store, a second backup path, a second access model and a sync problem. It solves none of versioning, tenancy or access levels.

When the answer changes (estimates, unverified beyond the benchmark above):
- More than about 10^6 links in one project, with unbounded or variable-length typed paths on interactive paths (seconds per query at that size).
- Graph algorithms become product features: shortest path, centrality, community detection, or pattern matches across many hops.
- Portfolio-wide traversals across all tenants, if tenants ever share links.
- At that point add a derived, read-only graph index rebuilt from SQLite (DuckDB with the DuckPGQ extension [38], or LadybugDB [29]). The store of truth does not change.

## Sketch: core tables on SQLite (one file per project)

```sql
-- catalog.db (one per server): tenant(id PK, name, file, created_at), tenant_repo(tenant_id, url), principal(id PK, kind, tenant_id, role, token_hash)
CREATE TABLE meta (key TEXT PRIMARY KEY, value TEXT NOT NULL) STRICT  -- schema_version, tenant_id, process name and version
CREATE TABLE wi_type (name TEXT PRIMARY KEY, base TEXT, ref_prefix TEXT UNIQUE, is_custom INT NOT NULL DEFAULT 0, disabled INT NOT NULL DEFAULT 0) STRICT
CREATE TABLE wi_state (type TEXT NOT NULL REFERENCES wi_type, state TEXT NOT NULL,
  category TEXT NOT NULL CHECK (category IN ('Proposed','InProgress','Resolved','Completed','Removed')), PRIMARY KEY (type, state)) STRICT
CREATE TABLE wi_transition (type TEXT NOT NULL, from_state TEXT NOT NULL, to_state TEXT NOT NULL, required_role TEXT,
  PRIMARY KEY (type, from_state, to_state), FOREIGN KEY (type, to_state) REFERENCES wi_state) STRICT
CREATE TABLE field_def (ref_name TEXT PRIMARY KEY, label TEXT NOT NULL,
  data_type TEXT NOT NULL CHECK (data_type IN ('string','int','real','datetime','bool','identity','html','treepath','ref'))) STRICT
CREATE TABLE type_field (type TEXT NOT NULL REFERENCES wi_type, ref_name TEXT NOT NULL REFERENCES field_def,
  required INT NOT NULL DEFAULT 0, allowed_values BLOB, PRIMARY KEY (type, ref_name)) STRICT  -- allowed_values is JSONB
CREATE TABLE link_type (ref_name TEXT PRIMARY KEY, forward_name TEXT NOT NULL, reverse_name TEXT NOT NULL,
  topology TEXT NOT NULL CHECK (topology IN ('tree','dependency','network','directed')), allowed_pairs BLOB) STRICT
CREATE TABLE work_item (id INTEGER PRIMARY KEY, type TEXT NOT NULL REFERENCES wi_type, state TEXT NOT NULL,
  title TEXT NOT NULL, area_path TEXT, iteration_path TEXT, assigned_to TEXT, rev INT NOT NULL DEFAULT 1,
  fields BLOB NOT NULL DEFAULT (jsonb('{}')), created_at TEXT NOT NULL, changed_at TEXT NOT NULL, changed_by TEXT NOT NULL,
  FOREIGN KEY (type, state) REFERENCES wi_state) STRICT  -- core fields as columns, custom fields in JSONB
CREATE TABLE link (src INT NOT NULL REFERENCES work_item, link_type TEXT NOT NULL REFERENCES link_type,
  dst INT NOT NULL REFERENCES work_item, comment TEXT, created_rev INT NOT NULL,
  PRIMARY KEY (src, link_type, dst), CHECK (src <> dst)) STRICT, WITHOUT ROWID
CREATE INDEX link_by_dst ON link (dst, link_type, src)
CREATE UNIQUE INDEX one_parent ON link (dst) WHERE link_type = 'parent-child'  -- a tree link gives one parent
CREATE TABLE artifact_link (wi_id INT NOT NULL REFERENCES work_item, kind TEXT NOT NULL CHECK (kind IN ('commit','branch','pr','file','build')),
  repo TEXT NOT NULL, ref TEXT NOT NULL, PRIMARY KEY (wi_id, kind, repo, ref)) STRICT
CREATE TABLE revision (wi_id INT NOT NULL REFERENCES work_item, rev INT NOT NULL, changed_at TEXT NOT NULL,
  changed_by TEXT NOT NULL, delta BLOB NOT NULL, PRIMARY KEY (wi_id, rev)) STRICT, WITHOUT ROWID  -- delta: JSONB old and new values
CREATE TABLE event (seq INTEGER PRIMARY KEY, at TEXT NOT NULL, actor TEXT NOT NULL, kind TEXT NOT NULL,
  wi_id INT, payload BLOB NOT NULL) STRICT  -- append-only: BEFORE UPDATE and BEFORE DELETE triggers raise ABORT
-- trace: WITH RECURSIVE t(id, d) AS (SELECT :start, 0 UNION SELECT l.dst, t.d + 1 FROM link l JOIN t ON l.src = t.id
--   WHERE l.link_type IN ('tests-tested-by','parent-child') AND t.d < :max) SELECT * FROM t
```

Notes: decisions, risks, requirements, lessons, scope changes and waivers are rows in `wi_type` with `is_custom = 1`. The process definition lives in each tenant file, so one file restores a whole project. Cycle rules for dependency links are checked in the tool layer.

## Risks

| Risk | Impact | Mitigation |
|---|---|---|
| The runtime's SQLite binding lacks the authorizer or ships a version before 3.45 (no JSONB) | Fewer database walls, or no JSONB | Check both when O-02 picks the runtime. Fall back to JSON text and read-only connections |
| Per-row rights live in application code | A tool bug can grant too much inside one tenant | One central policy function for every tool. Contract tests per role. Read-only connections and the authorizer as hard walls |
| One writer per tenant file | Write bursts from many agents queue | Writer queue per tenant, short transactions, WAL mode. Watch lock-wait time in telemetry |
| Limited ALTER TABLE | Core schema changes need table rebuilds | Custom data in JSONB. Rebuilds in one transaction after a backup. Test each migration on exported fixtures |
| JSONB fields escape SQL type checks | Bad custom values enter the store | Validate against `field_def` in the tool layer. Optional CHECK triggers per field type |
| The git export drifts from the store | Backups that do not restore | Round-trip test on every release: export, import into a new file, compare digests (tamheed pattern) |
| A future need for database-level RLS or many writer processes | Rework of the store layer | Keep SQL portable. Keep store access behind one repository module. PostgreSQL 19 is the planned exit |
| Graph needs grow | Slow unbounded traversals | Bound depth and link kinds by rule. Derived graph index only on the stated trigger |

## Open questions for the operator

Q1. Where are per-row access rights enforced? (Also confirm: sub-agents never get raw SQL.)
- (a) Tool layer only.
- (b) Tool layer as the primary control, plus database walls: one file per tenant, read-only connections, authorizer. **Recommended.**
- (c) PostgreSQL RLS as the primary control, with the tool layer on top.

Q2. Which store?
- (a) SQLite, one file per project, embedded. **Recommended.**
- (b) PostgreSQL 19, one cluster, RLS by tenant and role.
- (c) Dolt or Doltgres, for native data versioning.

Q3. What layout does the git export use?
- (a) One deterministic JSONL file per table, rows sorted by key, as in tamheed. **Recommended.**
- (b) One JSON file per work item, plus one file per link table.
- (c) Both, (a) for restore and (b) for human review.

Q4. When does the server write a git snapshot?
- (a) After each write batch, debounced to at most one commit per minute per project. **Recommended.**
- (b) On a schedule only (for example hourly).
- (c) Only on explicit request and at gate events.

Q5. Where do process templates (types, fields, states, link types) live?
- (a) Server-wide templates. A project copies one at creation and can then customise its copy. **Recommended.**
- (b) Server-wide templates shared live by all projects, as ADO inherited processes do.
- (c) Fixed Agile process in v1, customisation later.

Q6. Do we add a graph or analytics engine now?
- (a) No. Revisit only on the trigger in the graph section. **Recommended.**
- (b) DuckDB now, read-only, for cross-project reports in the control plane.
- (c) An embedded graph engine now, as a derived index.

## Sources

All fetched or queried on 2026-12-02.

1. SQLite long-term support: https://www.sqlite.org/lts.html
2. SQLite release history: https://www.sqlite.org/changes.html
3. SQLite JSON and JSONB: https://www.sqlite.org/json1.html
4. SQLite WITH clause: https://www.sqlite.org/lang_with.html
5. SQLite authorizer: https://www.sqlite.org/c3ref/set_authorizer.html
6. SQLite STRICT tables: https://www.sqlite.org/stricttables.html
7. SQLite ALTER TABLE: https://www.sqlite.org/lang_altertable.html
8. SQLite VACUUM INTO: https://www.sqlite.org/lang_vacuum.html
9. PostgreSQL versioning policy: https://www.postgresql.org/support/versioning/
10. PostgreSQL 19.0 release notes: https://www.postgresql.org/docs/release/19.0/ and missing page https://www.postgresql.org/docs/19/sql-create-property-graph.html (HTTP 404)
11. SQL/PGQ commitfest entry: https://commitfest.postgresql.org/51/4904/
12. PostgreSQL JSON types: https://www.postgresql.org/docs/current/datatype-json.html
13. PostgreSQL WITH queries: https://www.postgresql.org/docs/current/queries-with.html
14. PostgreSQL row security policies: https://www.postgresql.org/docs/current/ddl-rowsecurity.html
15. SQLite write-ahead logging: https://www.sqlite.org/wal.html
16. Dolt README (install options): https://github.com/dolthub/dolt
17. Dolt access management: https://www.dolthub.com/docs/sql-reference/server/access-management/
18. Dolt branch permissions: https://www.dolthub.com/docs/sql-reference/server/branch-permissions/
19. Dolt git remote announcement: https://www.dolthub.com/blog/2026-02-13-announcing-git-remote-support-in-dolt/
20. Dolt git remote internals: https://www.dolthub.com/blog/2026-02-19-supporting-git-remotes-as-dolt-remotes/ and backups https://www.dolthub.com/docs/sql-reference/server/backups/
21. Apache AGE releases: https://github.com/apache/age/releases
22. GitHub repository metadata and releases (GitHub REST API): https://github.com/dolthub/dolt/releases/tag/v2.0.0 , https://github.com/dolthub/dolt/releases , https://github.com/dolthub/doltgresql (README, releases), https://github.com/memgraph/memgraph/releases , https://github.com/FalkorDB/FalkorDB/releases , https://github.com/geldata/gel , https://github.com/duckdb/duckdb/releases , https://github.com/tursodatabase/turso/releases
23. SQLite appropriate uses: https://www.sqlite.org/whentouse.html
24. Docker Hub tag API, compressed arm64 sizes: https://hub.docker.com/v2/repositories/library/postgres/tags/19-alpine and the same path for dolthub/dolt-sql-server, dolthub/doltgresql
25. Neo4j editions table: https://neo4j.com/docs/operations-manual/current/introduction/
26. Memgraph Enterprise features: https://memgraph.com/docs/database-management/enabling-memgraph-enterprise and license https://github.com/memgraph/memgraph/blob/master/LICENSE
27. FalkorDB license: https://github.com/FalkorDB/FalkorDB/blob/main/LICENSE
28. Kuzu archive notice: https://github.com/kuzudb/kuzu
29. LadybugDB: https://github.com/LadybugDB/ladybug
30. SurrealDB license: https://github.com/surrealdb/surrealdb/blob/main/LICENSE
31. SurrealDB DEFINE TABLE: https://surrealdb.com/docs/surrealql/statements/define/table
32. Gel joins Vercel: https://www.geldata.com/blog/gel-joins-vercel
33. ArangoDB license: https://github.com/arangodb/arangodb/blob/devel/LICENSE
34. ArangoDB Community License: https://arango.ai/community-license/
35. DuckDB SQLite extension: https://duckdb.org/docs/stable/core_extensions/sqlite
36. TerminusDB: https://github.com/terminusdb/terminusdb
37. Secondary report on the SQL/PGQ revert: https://www.alekseialeinikov.com/en/blog/topics/data/postgresql-19-vs-18-features-performance-upgrade-guide
38. DuckPGQ (research project, community extension): https://github.com/cwida/duckpgq-extension
39. SQLite copyright: https://www.sqlite.org/copyright.html
40. SQLite authorizer action codes (SQLITE_ATTACH): https://www.sqlite.org/c3ref/c_alter_table.html
41. SQLite open flags (SQLITE_OPEN_READONLY): https://www.sqlite.org/c3ref/open.html
42. PostgreSQL license: https://www.postgresql.org/about/licence/
