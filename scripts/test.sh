#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")/.."
docker compose run --rm --no-deps hugo build --buildDrafts --cleanDestinationDir -d .build/dev
docker compose run --rm --no-deps hugo build --minify --cleanDestinationDir -d .build/prod
docker compose run --rm e2e "$@"
