# Proposed local-first monorepo layout

The current repository contains documentation and checks, not a functional application.

| Future area | Purpose |
| --- | --- |
| apps/workspace | Local-only prototype interface and static educational views |
| packages/provenance | Generic evidence metadata and citation display |
| examples/synthetic | Non-operational abstract datasets and documented educational examples |
| docs | Scope, roadmap, source notes, design and evaluation |
| tests | Repository checks and future scoped unit and UI tests |

Use simple, locally runnable tools. Choose a technology only after reviewing the smallest prototype requirements. Separate the public website repository from application and research material. Avoid paid infrastructure or telemetry.
