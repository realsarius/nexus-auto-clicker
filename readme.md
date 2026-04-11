# Nexus Auto Clicker

This project is a small `PyAutoGUI` script that keeps watching your screen for a matching download button image and clicks it when it appears.

It was written to work with the Nexus Mods flow and depends on the `Nexus No Wait ++` userscript.

## Table of Contents

- [Auto Clicker](#auto-clicker)
  - [Table of Contents](#table-of-contents)
  - [Before You Start](#before-you-start)
  - [Install](#install)
  - [What It Does](#what-it-does)
  - [Requirements](#requirements)
  - [Warning](#warning)

## Before You Start

Install one of these userscript managers first:

- Tampermonkey: [Chrome](https://chromewebstore.google.com/detail/tampermonkey/dhdgffkkebhmkfjojejmpbldmpobfkfo) | [Firefox](https://addons.mozilla.org/en-US/firefox/addon/tampermonkey/)
- Violentmonkey: [Chrome](https://chromewebstore.google.com/detail/violentmonkey/jinjaccalgkegednnccohejagnlnfdag) | [Firefox](https://addons.mozilla.org/en-US/firefox/addon/violentmonkey/)
- Greasemonkey: [Firefox](https://addons.mozilla.org/en-US/firefox/addon/greasemonkey/)

Then install the required userscript from GreasyFork:

[Get Nexus No Wait ++](https://greasyfork.org/en/scripts/519037-nexus-no-wait)

## Install

```powershell
py -3.12 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install pyautogui pillow pyscreeze opencv-python
```

Make sure to install the userscript on your browser provided above, and than 

```powershell
python .\auto_downloader.py
```

To run the script.

## What It Does

- Repeatedly scans the screen for `download_launcher.PNG`
- Clicks near the top-left of the matched button when it finds it
- Waits a few seconds and keeps checking forever

## Requirements

- Python 3
- `pyautogui`
- `pillow`
- `pyscreeze`
- `opencv-python`
- A desktop session where the target button is visible on screen
- The image files in this repository:
  - `download_launcher.PNG`
  - `download_website.PNG`

`opencv-python` is required because the script uses the `confidence` argument in `locateOnScreen()`.

## Warning

⚠ This script may violate Nexus Mods' Terms of Service. Use at your own risk.

No bans have been reported, but use caution and avoid excessive automated downloads to avoid getting rate-limited.
