### Fixed

- Pages deploy retries once, after a short wait, when `deploy-pages` finds no `github-pages` artifact right after the upload; 47 of the last 200 deploys had failed on that lookup (plan 0020 row N151).
