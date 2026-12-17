#!/bin/sh
# Enable the repository's git hooks (clean-room scan + DCO sign-off check).
set -e
git config core.hooksPath .githooks
echo "git hooks enabled: .githooks/pre-commit (clean-room wall), .githooks/commit-msg (DCO)"
