### Changed

- `.github/scripts/lib/decision_eval.py`, `.github/scripts/eval-decision-models.py`: the monthly
  decision-model drift check now flags only the model a consumer uses (`clef:clef`) and only `hi`
  moves above one 0.05 grid step. One-step moves and other models are listed as notes in the run
  summary and as workflow warnings (plan 0020 row N132, after `#1210`).
