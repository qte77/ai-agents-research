### Fixed

- Monitors: the plan-reconcile workflow now fails the job when the script exits with any code other than 0 or 1. Before, a crash after the report header printed was filed as plan drift with a green job (N527).
