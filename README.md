# ryanjgoodwin.com

Personal site built with [Hugo](https://gohugo.io/) and the custom `two-halves` theme in `themes/two-halves/`. Everything runs in Docker; nothing else needs installing.

## Commands

```bash
make dev       # dev server with drafts at http://localhost:1313
make test      # dev + prod builds into .build/, then pytest + Playwright e2e tests
make publish   # production build into public/
```

`make` reads `GITHUB_TOKEN` from `gh auth token` when it isn't already set, to avoid GitHub API rate limits when fetching pull request data.
