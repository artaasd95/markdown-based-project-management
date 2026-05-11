# Projects Management Template (Open Source)

This folder is a clean, reusable template extracted from the current vault structure, without private project data.

Use it as a starter for planning multiple projects with:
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

1. Copy this folder into a new repository.
2. Rename placeholders (`OWNER`, `REPO_NAME`, `PROJECT_SLUG`).
3. Adjust sample YAML files under `Projects/*/issues/`.
4. Add required GitHub Actions secrets.
5. Push to `main` and run workflows.

See `QUICKSTART.md` for full setup.
