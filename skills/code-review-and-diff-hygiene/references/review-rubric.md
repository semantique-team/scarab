# Code Review Severity Rubric

| Severity | Meaning | Merge gate |
| --- | --- | --- |
| `CRITICAL` | Correctness bug, data loss/corruption, security vulnerability, deadlock, or panic in a reachable production path. | Must fix before merge. |
| `MAJOR` | Missing resource bound, broken contract, missing regression test for a bug fix, design-doc drift, or significant coupling. | Fix or record explicit waiver with reason. |
| `MINOR` | Local readability issue, moderate duplication, unclear error message, or suboptimal but safe approach. | Optional in this PR; encouraged if small. |
| `NIT` | Pure preference, minor wording, or formatting already not enforced by lints. | Non-blocking; keep to a minimum. |

## What a good finding includes
1. Exact `file:line` reference.
2. Concrete failure mode or maintenance cost (not "I prefer X").
3. Smallest viable fix or code sketch.
