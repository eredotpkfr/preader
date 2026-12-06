# Measured and rejected decisions (conventions)

If this reference contradicts the code, the code wins.

## pydocstyle convention was rejected

Setting `[tool.ruff.lint.pydocstyle] convention = "pep257"` removes the need for the `D203` and
`D213` ignores. It was rejected because the convention silently disables `D212`, `D214`, `D215`,
`D404`, `D405`-`D411`, `D413`, `D415` and `D417`. Trading fifteen rules for two ignore lines works
against `select = ["ALL"]`

## Test annotations are mandatory

Unannotated test parameters are `Any` to mypy, and pytest's fixture injection is invisible - so an
unannotated test taking a fixture gets zero type errors even with `check_untyped_defs`. With
annotations, the same body catches missing attributes and invalid keywords. `conftest.py` carries the
fixture contracts; test files copy parameter types from it

A bulk-annotation pass that defaulted every return to `None` triggered `func-returns-value` on
helpers that return values, and surfaced tautological `assert state.verify() is None` assertions

## Assert grouping order

Asserts are grouped by macro in a fixed order: `assert!` then `assert_eq!` then `assert_ne!` then
`assert_matches!` then `assert_err_eq!` then `assert_err_is!`. One blank line between groups, none
inside one. The order gives way when it would change behavior (an assert reads from the iterator, or
an action sits between two asserts)

## COM812 was enabled then disabled

Enabling `COM812` (missing-trailing-comma) expanded signatures from compact continuation form into
one parameter per line because of the magic trailing comma: a trailing comma tells the formatter to
keep the construct expanded forever. `skip-magic-trailing-comma = true` and
`split-on-trailing-comma = false` enforce layout from line length alone

## `auto_load_state` defaults to off

Making `auto_load_state` default to `True` was proposed and rejected. Explicit identity resumes
(a name or an object), implicit identity does not. This matches Kafka's `group.id` and Spark's
`checkpointLocation` patterns. Do not re-propose

## `read-cursor percent` was rejected

A `progress()` method showing the read cursor position (including the held item) was proposed and
rejected. Two percents confuse users. `percent()` always equals what a save right now would resume
from
