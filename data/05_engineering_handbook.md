# Zephyrine Labs: Engineering Handbook

Maintained by the Platform and Hardware Divisions. Last revised September 2026.

## Philosophy

Engineering at Zephyrine Labs is guided by the "Boring is beautiful" value. We choose well-understood technology, write less code, and prefer fixing existing systems to introducing new ones. Any new technology that is not already in the approved list requires an entry in the decision log with at least two alternatives considered and a named owner who commits to supporting it for two years.

## Technology stack

- **Firmware:** Written in Rust for the Aurora-7 (earlier products used C). The microcontroller is the nRF52840. We use an in-house real-time scheduler called "Tick."
- **Backend:** Python 3.12 and Go. The ingestion pipeline is written in Go, and the public API is written in Python with FastAPI.
- **Data store:** PostgreSQL with the TimescaleDB extension for time-series data. Hot data is kept for 90 days on fast storage and then moved to cheaper storage.
- **Messaging:** NATS JetStream is used between ingestion and processing services.
- **Frontend:** TypeScript and React. The mobile app is built with React Native.
- **Infrastructure:** Everything runs on Kubernetes in two European regions, Frankfurt and Stockholm, with infrastructure described in Terraform.
- **Observability:** Metrics are collected by Prometheus, logs by Loki, and traces by Tempo, all viewed in Grafana.

## Code review

Every change requires at least one approving review before merging. Changes that touch firmware, authentication or billing require **two** approving reviews, one of which must come from a designated code owner. The target for a first review response is **one working day**. Pull requests should be kept below **400 changed lines** wherever possible; larger changes should be split or must include a short design note.

Reviewers are encouraged to follow the "Kind" value. A recommended convention is to prefix comments with labels such as "nit:" for minor preferences, "question:" for requests for clarification and "blocking:" for issues that must be fixed before merging.

## Branching and releases

The team uses trunk-based development. Developers work on short-lived branches (ideally merged within 2 days) and merge into the main branch behind feature flags where needed.

- **Backend services** are deployed continuously. Merging to main triggers automated tests and a staged deployment to production, with a canary stage receiving 5 percent of traffic for 15 minutes.
- **Dashboard and app releases** happen every Tuesday and Thursday. The mobile apps follow a fortnightly release train.
- **Firmware** is released on a four-weekly cadence. Every firmware release candidate must complete a 72-hour soak test on a bench of 60 sensors in the climate chamber in Tallinn before it is signed and rolled out.

### Release freeze

There is a company-wide release freeze for customer-facing systems from **15 December to 5 January**, and during the first week of September, which is Field Week. Emergency fixes during a freeze require sign-off from the Platform Division Lead, Rahul Deshpande.

## Testing standards

- Backend services must maintain at least **80 percent** unit-test coverage on new code.
- Every bug fix must come with a regression test that fails without the fix.
- Firmware has a hardware-in-the-loop test suite that runs nightly on 12 real sensors connected to a test rig named "The Rack."
- Load tests are run before every major release against a simulated fleet of 250,000 sensors, five times the current deployed base.

## Decision log

Important technical decisions are recorded in the decision log, a folder of short Markdown files. Each entry has a title, a date, the status (proposed, accepted, superseded), context, the decision, and consequences. Entries are numbered, for example ADR-0042. New joiners are asked to read the ten most recent entries during their first week.

## Documentation

Docs live next to the code. The "Paper" value means that no feature is considered finished until it has a README, an operations runbook and an entry in the user documentation. Runbooks must include the commands for diagnosing the five most likely failures and the name of the owning team.

## Onboarding for new engineers

New engineers follow a four-week onboarding plan:

- **Week 1:** Set up laptop, read the decision log, ship a trivial fix to production on day 3 (the "Day Three Deploy" tradition), and shadow an on-call shift.
- **Week 2:** Complete a small feature under the guidance of a buddy. Visit the hardware lab for a tour of the climate chamber and The Rack.
- **Week 3:** Join the on-call rota as a shadow and participate in a post-incident review.
- **Week 4:** Present a 10-minute talk on something they learned. A 30-60-90 day plan is agreed with the manager.

Every new engineer is paired with a buddy for the first 8 weeks. The buddy is not the manager and is chosen from a different team to widen the new joiner's network.

## Internal tools

- **Hearth:** the people system for leave requests, payslips and the org chart.
- **Vaultkeeper:** the password manager.
- **Beacon:** the internal status page and incident tracker used during the Heron Protocol.
- **Ledgerline:** the expense tool. Expenses must be submitted within 30 days.
- **Compass:** the roadmap tool where each team publishes its quarterly goals.

## Quarterly planning

Each quarter has a two-week planning window. Teams draft goals in Compass, using the "three outcomes" rule: a team may commit to at most three outcomes per quarter, each phrased as a result rather than a task. The Leadership Circle reviews the goals in the final week of the window. Quarter-end reviews are held on the first Thursday after the quarter closes, and a team that misses an outcome is asked to describe what it learned rather than to justify the miss.
