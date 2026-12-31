# Frozen copies of old code

Verbatim copies of commons modules at a named commit, kept so a test can run the **old** function
beside the **new** one in the same process and ask for bit equality. This is how "the default path
is unchanged" is tested when an opt-in argument is added to a solver or an optimizer
(`synthesis/lessons-ledger.md#default-path-unchanged-is-tested-against-old-code`, from `01`).

Do not edit these files and do not import them from non-test code.

| File | Copy of | Used by |
|---|---|---|
| `mechanical_solver_at_143ee73.py` | `commons/mechanical_solver.py` @ `143ee73` (before `settle(floor_tol=)`) | `test_mechanical_solver.py` |
| `baselines_at_143ee73.py` | `commons/baselines.py` @ `143ee73` (before `representability_ceiling(scale_free=, confirm_tol=)`) | `test_baselines.py` |
