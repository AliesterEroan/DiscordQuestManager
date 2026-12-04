# Special Games Setup Guide

## Overview

Some Discord Quest games require specific folder structures and configuration files to be detected correctly by Discord. Discord Quest Manager now includes an **automatic setup system** for these games.

---

## How It Works

When you select a game that requires special handling, Discord Quest Manager will:

1. **Detect** that the game is in the special games list
2. **Automatically create** the required folder structure in the data directory
3. **Automatically generate** Steam manifest files (if required) in the data directory
4. **Track** all created folders and manifests for easy cleanup
5. **Create** the dummy executable in the correct location
6. **Notify** you of the setup status

## Important: Folders Are Created in Data Directory

All special game folders are created inside Discord Quest Manager's data directory:
```
DiscordQuestManager-data/
├── special_games/
│   ├── Fallout4/
│   ├── ARC Raiders/
│   ├── steamapps/
│   │   └── appmanifest_*.acf
│   └── special_folders_registry.json
```

This ensures:
- ✅ Easy cleanup (just delete the data directory or use the cleanup function)
- ✅ No interference with actual Steam/Epic installations
- ✅ All tracked in a registry file
- ✅ Safe deletion when not needed

---

## Supported Games

The following games are currently supported with automatic setup:

### Steam Games (require manifest files)
- **Fallout 4** - AppID: 377160
- **Fallout 76** - AppID: 1151340
- **GOALS** - AppID: 1730920
- **Marathon** - AppID: 1623450
- **Dragonheir: Silent Gods** - AppID: 2294320
- **Ready or Not** - AppID: 1161960
- **Blue Archive** - AppID: 1938590
- **Delta Force** - AppID: 2764250

### Epic Games Store Games
- **ARC Raiders**
- **Marvel Rivals**

---

## Automatic Setup Process

### Step 1: Select the Game
When you search for and select a game from the executables list, Discord Quest Manager checks if it's a special game.

### Step 2: Automatic Setup
Discord Quest Manager automatically handles everything:
- Creates the folder structure in the data directory
- Generates Steam manifest files (if required)
- Tracks all created folders in `special_folders_registry.json`
- No manual configuration needed

**Example for Fallout 4:**
```
DiscordQuestManager-data/
└── special_games/
    ├── Fallout4/
    └── steamapps/
        └── appmanifest_377160.acf
```

### Step 3: Start the Quest
When you start the quest, Discord Quest Manager will:
- Create the folder structure (if it doesn't exist)
- Generate the Steam manifest file (if required)
- Create the dummy executable in the correct location
- Display a setup success notification

### Step 4: Quest Runs Normally
Once setup is complete, the quest runs normally. Discord will detect the correct folder structure and executable.

---

## Manual Setup (If Automatic Fails)

If automatic setup fails, you can manually set up the game:

### For Steam Games

1. **Create the Folder Structure**
   ```
   C:\Program Files (x86)\Steam\steamapps\common\GameName\
   ```

2. **Create the Steam Manifest**
   - Navigate to: `C:\Program Files (x86)\Steam\steamapps\`
   - Create file: `appmanifest_APPID.acf` (replace APPID with the game's AppID)
   - Use the template from the [Game Detection Guide](discord_game_detection_guide.md)

3. **Set EXE Creation Path**
   - Open Discord Quest Manager settings
   - Set "Default EXE creation path" to the game folder
   - Example: `C:\Program Files (x86)\Steam\steamapps\common\Fallout4`

### For Epic Games

1. **Create the Folder Structure**
   ```
   C:\Program Files\Epic Games\GameName\
   ```

2. **Set EXE Creation Path**
   - Open Discord Quest Manager settings
   - Set "Default EXE creation path" to the game folder
   - Example: `C:\Program Files\Epic Games\ARC Raiders`

---

## Configuration

### Special Games Config File
The special games list is stored in: `config/special_games.json`

You can add new games to this file by following the format:

```json
{
  "special_games": {
    "Game Name": {
      "type": "steam",
      "appid": "123456",
      "folder": "GameFolder",
      "executable": "Game.exe",
      "required_structure": [
        "steamapps/common/GameFolder"
      ],
      "manifest_required": true
    }
  }
}
```

### Fields:
- **type**: Platform type (steam, epic, etc.)
- **appid**: Steam AppID (required for Steam games)
- **folder**: The folder name Steam/Epic uses
- **executable**: The executable file name
- **required_structure**: Required folder paths
- **manifest_required**: Whether a Steam manifest is needed

---

## Troubleshooting

### Automatic Setup Failed
1. **Check permissions** - Ensure you have write access to the Steam/Epic folders
2. **Check Steam path** - Verify Steam is installed at the default location
3. **Manual setup** - Follow the manual setup instructions above

### Quest Not Progressing
1. **Verify folder structure** - Ensure the folder matches exactly
2. **Check manifest file** - For Steam games, verify the `.acf` file exists
3. **Check executable name** - Ensure it matches Discord's database exactly
4. **Verify Discord is running** - Discord must be active to detect games

### Folder Creation Failed
1. **Run as Administrator** - Some folders require admin privileges
2. **Check disk space** - Ensure you have enough disk space
3. **Check antivirus** - Antivirus might block folder creation

---

## Adding New Games

To add a new game to the special games list:

1. **Find the game in detectable_apps.txt**
   - Search for the game name
   - Note the folder structure and executable name

2. **Get the Steam AppID (if Steam game)**
   - Go to [SteamDB](https://steamdb.info/)
   - Search for the game
   - Note the AppID

3. **Add to special_games.json**
   - Open `config/special_games.json`
   - Add the game following the format
   - Save the file

4. **Test the game**
   - Search for the game in Discord Quest Manager
   - Start a quest
   - Verify automatic setup works

---

## Logs

Check the debug log for detailed setup information:
```
DiscordQuestManager-data/log/debug.log
```

Look for:
- `Game X requires special handling`
- `Successfully set up special game structure for X`
- `Failed to create Steam manifest for X`

---

## Credits

- **Special Games Handler:** Automatic setup system for games requiring folder structures
- **Discord Detectable Apps:** Source of game folder information
- **SteamDB:** Source of Steam AppIDs

---

*Last Updated: 2026-10-24*
