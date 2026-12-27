# YouTube Downloader

**English** | [Русский](README.ru.md)

## Description
Downloads audio and video streams from YouTube in any chosen quality using `yt_dlp`. The script lets you manually pick format IDs and merges them into a single `.mkv` file with `ffmpeg`.

## Requirements
- **Recommended**: [uv](https://docs.astral.sh/uv/) — automatically installs the required Python version and dependencies.
- **Alternative**: **Python 3.10+** with `pip`.

## Usage

### Download the repository
Clone only the latest version (without full git history) and enter the folder:
```bash
git clone --depth 1 -b main https://github.com/mmmishaa/youtube-downloader.git
cd youtube-downloader
```
> Don't have Git? Click **Code -> Download ZIP** on GitHub and extract the archive, then open a terminal in that folder.

### Option 1 — via `uv` (recommended, Windows / macOS / Linux)
1. Install `uv` (if not already installed)

   Windows (PowerShell):
   ```powershell
   powershell -ExecutionPolicy ByPass -c "irm https://astral.sh/uv/install.ps1 | iex"
   ```

   Linux / macOS:
   ```bash
   curl -LsSf https://astral.sh/uv/install.sh | sh
   ```

   Restart your terminal after installation.

2. Run the script with a single command:
```bash
uv run yt_downloader.py
```

### Option 2 — via `pip`
1. Create and activate a virtual environment:
```bash
python -m venv .venv
```
   - **Windows (PowerShell)**: `.venv\Scripts\Activate.ps1`
   - **macOS / Linux**: `source .venv/bin/activate`

2. Install dependencies:
```bash
python -m pip install -r requirements.txt
```

3. Run the script:
```bash
python yt_downloader.py
```

### Next steps
1. On startup, the script automatically updates `yt-dlp` and downloads `ffmpeg` and `deno` if needed.
2. Follow the prompts:
   **Enter video URL**: Paste the video URL.  
   **Enter Video ID / Audio ID**: Enter the selected format IDs from the lists.  
3. The final file will be saved to the `Downloads/` folder in the project root.
