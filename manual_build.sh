#!/usr/bin/env bash
set -euo pipefail

SC_TAG=$(./update-dockerfile.py) || {
  echo "ERROR: update-dockerfile.py failed" >&2
  exit 1
}

if [[ -z "${SC_TAG}" ]]; then
  echo "ERROR: SC_TAG is empty" >&2
  exit 1
fi

docker build . --tag "${SC_TAG}"