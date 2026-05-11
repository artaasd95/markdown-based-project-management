# Project Structure

```text
open-source-template/
├── .github/
│   ├── workflows/
│   │   └── sample-project-sync-issues.yml
│   └── scripts/
│       └── sync_issues.py
├── Projects/
│   ├── sample-project/
│   │   ├── Project-Hub.md
│   │   ├── Action-Queue.md
│   │   ├── Architecture.md
│   │   ├── Roadmap.md
│   │   ├── GitHub-Project-Setup.md
│   │   ├── issues/
│   │   │   └── sprint-s1.yaml
│   │   └── Daily/
│   │       └── README.md
│   └── concurrent-hub/
│       ├── Project-Hub.md
│       └── issues/
│           └── concurrent-tasks.yaml
├── Templates/
│   ├── Project-Hub.md
│   ├── Action-Queue.md
│   ├── Architecture.md
│   ├── Roadmap.md
│   ├── GitHub-Project-Setup.md
│   └── Daily/
│       └── README.md
├── README.md
├── QUICKSTART.md
├── REQUIREMENTS.md
└── SOFTWARE-AND-EXTENSIONS.md
```

## Usage model

- Planning and architecture live in Markdown files.
- Execution tasks live in GitHub Issues.
- YAML files are source-of-truth inputs for issue sync automation.
