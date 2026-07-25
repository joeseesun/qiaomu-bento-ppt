# Trust report

## Trust boundary

- Skill source: local package.
- Format authority: pinned MIT-licensed bento v1.0.9 shell and official
  documentation snapshots bundled in this skill.
- Remote inline execution: forbidden.
- Secrets: none required. Signing keys, tokens, cookies and account credentials
  are outside scope.
- File writes: plan, JSON, report and new `.bento.html` outputs only by default.
- Subprocesses: Python and browser launch; an upstream project shell gate is
  optional compatibility evidence, not a runtime dependency.

## rollback boundary

The default build refuses an existing output path. Editing an existing deck
produces a sibling output and leaves the source untouched. `--overwrite` is an
explicit user-authorized escape hatch; it is not used by the fixture eval.

## Evidence

- `file-backed fixture`: `evals/fixtures/minimal-deck.json`.
- `input_files`: fixture JSON plus the bundled pinned bento shell.
- `output contract`: one parseable `.bento.html`, stable/minted identity report,
  structural validation and shell gates.
- `reports/output-eval.json` records a standalone fixture build with no bento
  checkout when executed.

## missing evidence

- Cross-platform browser review has not been run.
- No human-reviewed real-world deck quality benchmark exists yet.
- No provider-backed telemetry exists; none is claimed.
