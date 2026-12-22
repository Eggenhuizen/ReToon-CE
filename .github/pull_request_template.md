## What changes for a ReToon CE user?

Link the CE issue if applicable. Describe the behaviour before and after the change.

## Compatibility with official ReToon

How does this affect future upstream merges, existing dashboards and installed apps?
Which parts could be adopted independently if the projects reunite? Describe any
divergence, migration and recovery steps, or explain why there is no impact.

## Test evidence

Before opening a functional PR, confirm testing on at least one physical Toon 1
or Toon 2. Prefer both generations. Use the affected model for generation-specific
changes, a working boiler for heating control and a browser connected to a physical
Toon for web admin. PRs that change only documentation are exempt from hardware tests.

- [ ] Physical Toon 1 tested
- [ ] Physical Toon 2 tested
- [ ] Documentation only

| Model | CE version | Base firmware | Tested commit | Steps | Expected | Actual |
| --- | --- | --- | --- | --- | --- | --- |
| | | | | | | |

- Automated checks and results (reported separately from hardware tests)
- Known regressions and untested cases, or none observed
- Sanitised screenshots for visual changes, with camera feeds fully masked

## Owner review

Request review from @Eggenhuizen after completing the evidence above.
Every PR requires the owner's explicit approval on the current revision before
merge. Request fresh approval after new commits. Passing checks alone cannot
authorise a merge.

<!-- ReToon CE, 2026-12-22. Added compatibility, hardware evidence and owner review. -->
