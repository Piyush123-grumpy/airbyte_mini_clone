#!/usr/bin/env bash
set -euo pipefail

RELEASE_NAME="${1:-airbyte-mini-clone}"
NAMESPACE="${2:-default}"
IMAGE_TAG="${3:-}"
SCRIPT_DIR="$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")" && pwd)"
CHART_DIR="$SCRIPT_DIR/airbyte_mini_clone"

if [[ -z "$IMAGE_TAG" ]]; then
  if git -C "$SCRIPT_DIR" rev-parse --verify HEAD >/dev/null 2>&1; then
    IMAGE_TAG="$(git -C "$SCRIPT_DIR" rev-parse HEAD)"
  elif git rev-parse --verify HEAD >/dev/null 2>&1; then
    IMAGE_TAG="$(git rev-parse HEAD)"
  else
    echo "Error: could not determine git SHA; pass tag as 3rd argument." >&2
    exit 1
  fi
fi

if command -v helm >/dev/null 2>&1; then
  HELM_CMD=(helm)
elif command -v microk8s >/dev/null 2>&1 && microk8s helm version >/dev/null 2>&1; then
  HELM_CMD=(microk8s helm)
else
  echo "Error: neither 'helm' nor 'microk8s helm' is available." >&2
  exit 1
fi

echo "Deploying '$RELEASE_NAME' to '$NAMESPACE' from '$CHART_DIR' with tag '$IMAGE_TAG'..."
"${HELM_CMD[@]}" upgrade --install "$RELEASE_NAME" "$CHART_DIR" \
  --namespace "$NAMESPACE" \
  --create-namespace \
  --set "controlPlane.image.tag=${IMAGE_TAG}"

echo "Helm release deployed successfully."