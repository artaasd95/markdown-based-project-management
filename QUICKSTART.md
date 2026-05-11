# Quick Start

## 1) Copy template

- Create a new repository.
- Copy all contents of this `open-source-template/` folder to the repository root.

## 2) Replace placeholders

Search and replace:
- `OWNER` -> your GitHub username/org
- `REPO_NAME` -> your target repository name
- `PROJECT_SLUG` -> short project slug (for labels and folders)
- `PROJECT_NAME` -> display project name

## 3) Configure GitHub Actions

- Go to repository settings -> Secrets and variables -> Actions.
- Add secret:
  - `SYNC_ISSUES_TOKEN` (PAT with `repo` scope if targeting another repo)
- If syncing to same repo, you may use `${{ secrets.GITHUB_TOKEN }}` in workflow.

## 4) Edit sample YAML

- Update `Projects/sample-project/issues/sprint-s1.yaml`.
- Optional: update `Projects/concurrent-hub/issues/concurrent-tasks.yaml`.

## 5) Trigger workflow

- Push changes to `main` or `master`.
- Or run workflow manually via `workflow_dispatch`.

## 6) Start planning

- Duplicate `Templates/` files into a new folder under `Projects/`.
- Fill out project goals, roadmap, and action queue.
- Keep long-form planning in Markdown and execution in GitHub Issues.
