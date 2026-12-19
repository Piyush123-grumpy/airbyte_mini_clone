#!/usr/bin/env bash
set -euo pipefail

RELEASE_NAME="${1:-airbyte-mini-clone}"
NAMESPACE="${2:-default}"
SCRIPT_DIR="$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")" && pwd)"
CHART_DIR="$SCRIPT_DIR/airbyte_mini_clone"

if command -v helm >/dev/null 2>&1; then
  HELM_CMD=(helm)
elif command -v microk8s >/dev/null 2>&1 && microk8s helm version >/dev/null 2>&1; then
  HELM_CMD=(microk8s helm)
else
  echo "Error: neither 'helm' nor 'microk8s helm' is available." >&2
  exit 1
fi

echo "Deploying '$RELEASE_NAME' to '$NAMESPACE' from '$CHART_DIR'..."
"${HELM_CMD[@]}" upgrade --install "$RELEASE_NAME" "$CHART_DIR" \
  --namespace "$NAMESPACE" \
  --create-namespace

echo "Helm release deployed successfully."