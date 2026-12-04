# Discord Game Detection Guide

## Overview

Some Discord Quests require specific folder paths to be detected correctly. Discord uses a detection system that checks not only for running executables but also for the correct folder structure on disk.

This guide explains how Discord's game detection works and how to use the Discord Quest Manager effectively.

---

## How Discord Game Detection Works

Discord's game detection system operates locally on your machine and uses multiple methods:

### 1. Process Table Scanning
- Discord periodically scans the Windows process table
- It matches running executable names against a known database
- This is the basic detection method used for most games

### 2. Folder Path Verification (Steam Games)
For certain high-value rewards (Orbs/Quests), Discord verifies:
- The presence of Steam metadata files (`.acf` files) in the Steam library
- The correct folder structure matching Steam's installation paths
- Game ownership/installation state via Steam registry tracking

### 3. Executable Resolution
Discord's database often contains multiple entries for a single game:
- Launchers
- Crash reporters
- The actual game client
- Debug executables

Discord filters these to find the most likely candidate for detection.

---

## Discord Detectable Apps Database

A comprehensive list of applications that Discord detects is maintained at:
- **Repository:** https://github.com/LoneDestroyer/Discord-Detectable-Apps
- **Local Copy:** `docs/detectable_apps.txt`

### Format
```
App Name
  📂 folder
    💾 file1.exe
  💾 standalone.exe
```

### How to Use
1. Open `detectable_apps.txt`
2. Use `Ctrl+F` (or `Cmd+F` on Mac) to search for specific applications
3. Note the folder structure and executable names

---

## Games with Special Detection Requirements

Some games require specific folder paths to be detected correctly:

### Steam Games
Steam games often require:
- The executable to be in the correct Steam library folder
- A valid `appmanifest_*.acf` file in `steamapps/`
- Correct Steam registry entries

Example folder structure:
```
C:\Program Files (x86)\Steam\steamapps\
├── appmanifest_123456.acf
└── common\
    └── GameFolder\
        └── game.exe
```

### Epic Games Store Games
Epic Games games may require:
- The executable to be in the Epic Games installation folder
- Specific manifest files

### Other Platforms
Some games from other platforms (GOG, Microsoft Store, etc.) may have their own detection requirements.

---

## Using Discord Quest Manager

### Basic Usage (Process-Only Detection)
For most games, Discord Quest Manager works by:
1. Creating a dummy executable with the correct name
2. Running it in the background
3. Discord detects the process name and updates quest progress

### Advanced Usage (Folder Path Detection)
For games that require folder path verification:

1. **Find the Game in detectable_apps.txt**
   - Search for the game name
   - Note the required folder structure

2. **Set the EXE Creation Path**
   - Open Discord Quest Manager settings
   - Set "Default EXE creation path" to match the required folder
   - Example: `C:\Program Files (x86)\Steam\steamapps\common\GameName`

3. **Create the Dummy Executable**
   - The dummy will be created in the specified path
   - Discord will see the correct folder structure

---

## Examples

### Example 1: Fallout 4
From `detectable_apps.txt`:
```
Fallout 4
  📂 Fallout4
    💾 Fallout4.exe
```

**Setup:**
1. Set EXE creation path to: `C:\Program Files (x86)\Steam\steamapps\common\Fallout4`
2. Create dummy executable: `Fallout4.exe`
3. Discord will detect the correct folder structure

### Example 2: ARC Raiders
From `detectable_apps.txt`:
```
ARC Raiders
  📂 ARC Raiders
    💾 ARC Raiders.exe
```

**Setup:**
1. Set EXE creation path to match your game installation folder
2. Create dummy executable: `ARC Raiders.exe`
3. Discord will detect the process and folder

---

## Troubleshooting

### Quest Not Progressing
1. **Check the executable name** - Make sure it matches Discord's database exactly
2. **Check the folder path** - Some games require specific folder structures
3. **Check for Steam verification** - Steam games may require `.acf` files
4. **Verify Discord is running** - Discord must be active to detect games

### Executable Not Found in Database
1. The game may not be in Discord's detectable apps list
2. Try searching for alternative names or publisher names
3. Check if the game has a different executable name

### Steam Games Not Detected
1. Ensure Steam is installed and running
2. Check that the Steam library path is correct
3. Verify the game's AppID from SteamDB
4. Create a fake `appmanifest_*.acf` file if needed

---

## Advanced: Creating Fake Steam Manifests

For Steam games that require verification, you may need to create a fake `.acf` manifest:

### Step 1: Find Game Metadata
1. Go to [SteamDB](https://steamdb.info/)
2. Search for the game
3. Note the **AppID** and **installdir** (folder name)

### Step 2: Create Fake Manifest
1. Navigate to: `C:\Program Files (x86)\Steam\steamapps\`
2. Create file: `appmanifest_APPID.acf` (replace APPID with actual number)
3. Use this template:
```json
"AppState"
{
	"appid"		"123456"
	"universe"		"1"
	"LauncherPath"		"C:\\Program Files (x86)\\Steam\\steam.exe"
	"name"		"Game Name"
	"StateFlags"		"6"
	"installdir"		"GameFolder"
	"LastUpdated"		"1765561425"
	"LastPlayed"		"1765481714"
	"SizeOnDisk"		"59134564089"
	"StagingSize"		"0"
	"buildid"		"21157139"
	"LastOwner"		"21157139"
	"DownloadType"		"4"
	"UpdateResult"		"0"
	"BytesToDownload"		"199982468"
	"BytesDownloaded"		"0"
	"BytesToStage"		"0"
	"BytesStaged"		"0"
	"TargetBuildID"		"21676404"
	"AutoUpdateBehavior"		"0"
	"AllowOtherDownloadsWhileRunning"		"0"
	"AllowDownloadsDuring gameplay"		"0"
	"InstalledOnSteam"		"1"
	"UpdatePaused"		"0"
	"Platform"		"1"
	"UserConfig"		"0"
	"UPID"		"123456"
}
```

Replace:
- `123456` with the actual AppID
- `Game Name` with the actual game name
- `GameFolder` with the actual folder name

---

## Important Notes

- **Use Responsibly:** This tool is for testing and development purposes only
- **Discord Detection Changes:** Discord may update their detection system at any time
- **Database Updates:** The `detectable_apps.txt` file may become outdated
- **Check Official Sources:** Always verify information from official Discord documentation

---

## Resources

- **Discord Detectable Apps Repository:** https://github.com/LoneDestroyer/Discord-Detectable-Apps
- **SteamDB:** https://steamdb.info/
- **Discord Quest Guide:** https://www.discordquest.com/
- **Discord API Documentation:** https://discord.com/developers/docs

---

## Credits

- **Discord Detectable Apps:** Maintained by LoneDestroyer
- **SteamDB:** Steam database for game metadata
- **Discord Quest Manager:** Aliester Eroan

---

*Last Updated: 2026-10-24*
