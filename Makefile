GITHUB_TOKEN ?= $(shell gh auth token 2>/dev/null)
export GITHUB_TOKEN

.PHONY: dev test publish

dev:
	docker compose up

test:
	scripts/test.sh

publish:
	docker compose run --rm --no-deps hugo build --minify --cleanDestinationDir
