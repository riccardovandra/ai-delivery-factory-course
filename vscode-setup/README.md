# VS Code Setup

The editor setup used throughout the course. It gives you the same interface: GitHub Dark theme, clean window with no status bar, Claude Code in the bottom panel, and markdown files opening as formatted documents.

## Option 1: Import the profile (recommended)

1. Open VS Code.
2. Press `Cmd+Shift+P` (Mac) or `Ctrl+Shift+P` (Windows).
3. Run **Profiles: Import Profile...**
4. Choose **Select File** and pick `ai-delivery-factory.code-profile` from this folder.
5. Click **Create Profile**. VS Code installs the extensions and applies the settings.

Your existing setup stays untouched. Switch between profiles from the gear icon in the bottom left.

## Option 2: Copy the files by hand

1. Install the extensions below from the Extensions panel.
2. Press `Cmd+Shift+P` and run **Preferences: Open User Settings (JSON)**. Paste the contents of `settings.json`.
3. Press `Cmd+Shift+P` and run **Preferences: Open Keyboard Shortcuts (JSON)**. Paste the contents of `keybindings.json`.

## Extensions

| Extension | ID | What it does |
| --- | --- | --- |
| GitHub Theme | `github.github-vscode-theme` | Dark color theme |
| Symbols | `miguelsolorio.symbols` | Minimal file icons |
| Claude Code | `anthropic.claude-code` | Claude Code inside the editor |
| Mark-up | `riccardovandra.mark-up` | Opens markdown files as formatted, editable documents |
| Python | `ms-python.python` | Run and edit Python scripts |
| Pylance | `ms-python.vscode-pylance` | Python autocomplete and type checking |
| Python Debugger | `ms-python.debugpy` | Step through Python code |
| Python Environments | `ms-python.vscode-python-envs` | Pick and manage Python environments |

## Shortcuts

- `Cmd+B` shows or hides the file sidebar.
- `Cmd+Shift+B` runs the build task for the current project.
- `Alt+C` with a file selected in the sidebar copies its relative path. Paste it into Claude Code to point at a file.

## Skip permissions

The settings enable the option to run Claude Code without permission prompts. It is off until you choose it inside Claude Code. Use it only in workspaces where you trust every command Claude might run.
