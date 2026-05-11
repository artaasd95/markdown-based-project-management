# Projects Management Template (Open Source)

Maintained by `artaasd95` at [`markdown-based-project-management`](https://github.com/artaasd95/markdown-based-project-management).

This repository is a clean, reusable template extracted from the current vault structure, without private project data.
It is designed to be used as a standalone project workspace by each user, then customized for that user's own planning style and workflow.

Use it as a starter for planning one or many projects with:
- Obsidian-friendly Markdown structure
- Reusable project pack templates
- GitHub Actions issue sync samples
- YAML task definitions

## What is included

- `Projects/` sample project folders and sample issue YAML files
- `Templates/` blank files for creating new project folders
- `.github/workflows/` example automation workflow
- `.github/scripts/` helper script for idempotent issue creation
- setup guides (`QUICKSTART.md`, `REQUIREMENTS.md`, `SOFTWARE-AND-EXTENSIONS.md`)
- structure docs (`PROJECT-STRUCTURE.md`)

## What is intentionally not included

- your real tasks, internal notes, credentials, and private links
- organization-specific secrets and token values
- historical execution data

## Quick start

1. Create your own repository from this template (or fork it).
2. Update placeholders and project-specific values (`OWNER`, `REPO_NAME`, `PROJECT_SLUG`, `PROJECT_NAME`) to match your account and use case.
3. Adjust sample YAML files under `Projects/*/issues/`.
4. Add required GitHub Actions secrets.
5. Push to `main` and run workflows.

After setup, treat this repository as your standalone planning system:
- create new project folders from `Templates/`
- modify Markdown structures to match your needs
- keep only the files and conventions that serve your workflow

See `QUICKSTART.md` for full setup.
