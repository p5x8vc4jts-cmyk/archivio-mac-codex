# Archivio Mac Codex

A local macOS dashboard for finding large files, tracking what changed since your last scan, and checking how much space apps and AI models use.

Run a Python script, then open the report in your browser. The scanner never moves or deletes your files. You can optionally connect Codex to ask about individual items directly from the dashboard.

**Requirements** · macOS · Python 3.9+ · No third-party Python packages

The dashboard, reports, and Codex replies are in Italian. This guide includes the Italian labels you'll see on screen.

## Quick start

```sh
git clone https://github.com/p5x8vc4jts-cmyk/archivio-mac-codex.git
cd archivio-mac-codex
python3 aggiorna.py
open "$HOME/Library/Application Support/ArchivioMacCodex/Dashboard.html"
```

macOS may ask for access to your folders. Check the dashboard for access errors if files are missing.

Try searching for `.mov` and selecting **Più grandi** (largest first). Use **Spazio per cartella** (space by folder) to narrow the results to one folder. Select **Azzera filtri** to clear the filters.

To refresh the dashboard, run `python3 aggiorna.py` again and reload the page. Each scan also saves a timestamped text report in the `Resoconti` folder.

> [!WARNING]
> Keep the generated `Dashboard.html` private. It contains your file paths and the key for the local Codex connection. Never commit it, share it, or publish it on GitHub Pages.

## What the dashboard measures

| View | Locations | How to read the numbers |
| --- | --- | --- |
| Files | Desktop, Downloads, Documents, Pictures, Movies, Music | Logical file sizes. The space you recover by deleting a file can differ. |
| Applications | `/Applications` and `~/Applications` | Disk usage of each app bundle. Documents, preferences, and external caches are excluded. |
| AI models | Default Hugging Face, Ollama, and Whisper caches | Hugging Face and Ollama estimates exclude data shared across models. Whisper lists individual checkpoints. |

The file scan skips hidden entries, symbolic links, and common managed libraries such as Photos and Music. The totals cover the locations above, so they won't match the entire disk.

### Track changes between scans

The first scan uses local creation dates to estimate which files arrived today. Later scans compare file identifiers and paths against the last complete inventory. **Prima rilevazione** means *first seen* and may differ from the original download date.

To track a cleanup session, run `python3 aggiorna.py --prima` before organizing your files. Run `python3 aggiorna.py` afterward to generate a report that includes detected moves. Both commands leave your personal files in place.

Reports use `Europe/Rome` by default. To use another time zone, run a scan with a setting such as `TZ=America/New_York python3 aggiorna.py`.

## Connect Codex (optional)

The experimental chat bridge requires a signed-in Codex CLI with support for `codex exec resume` and an existing conversation ID (UUID).

In a separate **zsh** terminal, open the repository folder and run the following commands. Paste the conversation ID when prompted.

```zsh
read -r 'ARCHIVIO_THREAD_ID?Codex conversation ID: '
export ARCHIVIO_THREAD_ID
python3 collegamento.py
```

Leave the terminal open. The bridge listens on `127.0.0.1:48938`. Click **Ricollega** (reconnect) in the dashboard, then type a question beside an item and click **Invia** (send). Stop the bridge with **Ctrl+C**.

For example, select an Ollama model and ask *“How much space is unique to this model, and what might still depend on it?”*

**What gets sent** — Clicking **Invia** passes your message and the item's absolute path, type, size, and modification date to Codex. The CLI runs in `read-only` mode by default. It may read files available to the session when answering.

**Write access** — Set `ARCHIVIO_SANDBOX=workspace-write` before starting the bridge only if you intend to allow changes within the Codex workspace. Other folders may remain inaccessible. AppCleaner workflows require a separate installation and permission to interact with the macOS interface.

## Troubleshooting

| Symptom | What to do |
| --- | --- |
| Missing files or incomplete scan | Review the access errors in the latest report, check folder permissions for your terminal, and scan again. |
| Dashboard shows old results | Run `python3 aggiorna.py` and reload the generated HTML file. |
| Codex won't connect | Check that the bridge is running and allow local connections if your browser prompts you. If you change `PORT` in [configura.py](configura.py), regenerate the page and restart the bridge. |
| **Da verificare** or **Esito incerto** | Check the Codex conversation and the saved request in `Richieste` before retrying. An action may already have run. |

## Local data and privacy

Inventories, reports, requests, and the generated key live outside the repository in `~/Library/Application Support/ArchivioMacCodex/`. Your browser may also retain recent requests in local storage.

To rotate the key, stop the bridge, remove only the `chiave` file from that directory, regenerate the dashboard, and restart the bridge. Close any old dashboard tabs.

## Scheduled reports

The scanner runs on demand. See [ROUTINE.md](ROUTINE.md) for optional morning review and evening cleanup prompts in Italian. Scheduling is a separate step.

## Contributing

Open an [issue](https://github.com/p5x8vc4jts-cmyk/archivio-mac-codex/issues) with your macOS and Python versions, steps to reproduce the problem, and the expected result. Use fictional paths and filenames. Leave inventories, dashboard files, chat logs, and keys out of issues and pull requests.
