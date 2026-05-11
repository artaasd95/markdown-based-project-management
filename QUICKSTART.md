# Quick Start

Repository owner: `artaasd95`  
Repository: [`https://github.com/artaasd95/markdown-based-project-management`](https://github.com/artaasd95/markdown-based-project-management)

This template is intended to be used as a standalone project management repository for each user. After setup, customize folders, templates, and workflows to fit your own process.

## 1) Copy template

- Use this repository as your base:
  - fork it, or
  - click **Use this template** and create your own repo.
- Keep this structure as a starting point, then adapt it for your own projects.

## 2) Replace placeholders

Search and replace:
- `OWNER` -> your GitHub username/org
- `REPO_NAME` -> your target repository name
- `PROJECT_SLUG` -> short project slug (for labels and folders)
- `PROJECT_NAME` -> display project name

Tip: If you keep using this original repository directly, set:
- `OWNER` -> `artaasd95`
- `REPO_NAME` -> `markdown-based-project-management`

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
- Remove or rewrite sample content so the repository reflects your own projects only.
