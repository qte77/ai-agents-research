### Added

- Reassess ledger (N317): `.github/state/reassess-ledger.jsonl` lists claims parked for a later
  re-check (states hold, follow-up, resubmission, representment, each with a due date). `make
  reassess` lists the due entries, and the weekly `reassess-ledger-reminder` workflow keeps one
  `reassess-due` issue up to date, closing it once nothing is due. Seeded with three re-checks that
  the docs already flag.
