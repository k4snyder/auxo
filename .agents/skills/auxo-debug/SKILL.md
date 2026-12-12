---
name: auxo-debug
description: Diagnose an error, incorrect number, slow analysis or notebook that works only sometimes. Use for Python, pandas, SQL and data pipelines.
---

# Debug · Find the first wrong result

Get the expected behavior in the user's words. If you have the code and data, reproduce the problem on a copy. Otherwise ask for the smallest missing piece, such as the final traceback lines with private values removed. Report any useful diagnosis already supported.

1. Trace one failing case. Compare shape, types, unique keys, null counts and one known total before and after each suspect operation. Narrow a long pipeline by checking the midpoint. For a slow query inspect the plan before changing it. Time a repeatable example.
2. Reduce the issue to a few invented rows, keeping a case that should pass. Predict how one change would affect both. Distinguish the observed symptom from a suspected cause.
3. Fix the earliest broken assumption. Preserve legitimate repeats and unknowns. Avoid catching every exception, dropping every blank, or hard-coding the desired result.
4. Demonstrate the failure on the original logic and success after the fix. Add a regression check, test an edge case and rerun the larger workflow from clean state. If execution is unavailable, provide the expected result and mark it unverified.

Common clues include row multiplication after joins, index alignment during assignment, dates parsed in the wrong order, text sorted as numbers, and stale notebook variables. For a mismatch between SQL and Python, compare null key matching, missing groups, time zones and rounding.

Lead with the corrected answer or the smallest safe fix. Explain why the mistake happened using one row. Include runnable corrected code when requested and state what still needs verification.
