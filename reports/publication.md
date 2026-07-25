# Publication evidence

Date: 2026-07-26

## GitHub

- Repository: https://github.com/joeseesun/qiaomu-bento-ppt
- Visibility: public
- Default branch: `main`
- Initial release commit: `01da128b3631c4d6e102480e687753b203a6fea2`
- Bundled shell present remotely: 598,314 bytes

## npx skills discovery

Command:

```bash
npx skills add joeseesun/qiaomu-bento-ppt --list
```

Evidence:

- Repository cloned successfully.
- `Found 1 skill`.
- `qiaomu-bento-ppt` appeared in the available skill list.

## Clean remote install

Command:

```bash
npx skills add joeseesun/qiaomu-bento-ppt \
  --skill qiaomu-bento-ppt -y --agent universal
```

Evidence:

- Installation completed into a fresh temporary universal-agent directory.
- Installed copy reported `"standalone": true`.
- Installed copy contained the pinned shell and all three upstream references.
- Installed copy ran `evals/output/run_fixture.py` without `BENTO_REPO` or
  `BENTO_SHELL`.
- All new-document, edit, identity, rollback, structure and internal shell-gate
  checks passed.

## Remaining missing evidence

- Cross-platform browser visual review.
- Human-reviewed real-world deck quality benchmark.
