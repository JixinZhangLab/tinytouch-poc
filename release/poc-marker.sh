#!/usr/bin/env bash
# Diagnostics-only marker for the benign tinyTouch workflow_run PoC.
# This copy lives in the fork PR commit; its output proves the privileged
# jobs executed the checked-out fork commit, not base-branch code.
set -u
stage="${1:-unknown}"
echo "POC_MARKER stage=${stage} rev=fork-payload-2"
echo "POC_MARKER stage=${stage} host=$(hostname) uid=$(id -u) user=$(id -un)"
echo "POC_MARKER stage=${stage} event=${GITHUB_EVENT_NAME:-?} workflow=${GITHUB_WORKFLOW:-?} ref=${GITHUB_REF:-?}"
echo "POC_MARKER stage=${stage} cwd=${PWD} git_sha=$(git rev-parse HEAD 2>/dev/null || echo no-git)"
