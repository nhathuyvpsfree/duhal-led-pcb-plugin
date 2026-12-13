# Working on this plugin

- This is a public instructions-only Codex plugin. Do not add private CAD, company standards, user-machine paths, credentials or personal project reports.
- Shared skill source: `plugins/duhal-led-pcb/skills/duhal-led-pcb/`. Keep the marketplace and both manifest formats compatible.
- Run `python tools/package.py` after edits. For a release, update both manifest versions and review the diff before pushing `main`.
- Do not change a user's CAD or installed personal skill while maintaining this repo.
- Automatic updating is a per-user Windows Scheduled Task explicitly enabled by `Install.ps1 -AutoUpdate`; do not add background hooks to the plugin itself.
- Do not claim a whole PCB passes from topology/clearance checks when a neck-width check fails. Keep engineering verification limits explicit.
