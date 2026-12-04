# Figma Wireframe Guide for Discord Quest Manager v1.2.0

## 📐 Figma Wireframe Template

This guide provides a structured approach to designing the new UI in Figma based on the current application features.

---

## 🎯 Design Goals

### Primary Goals
- **Modern & Reactive:** Smooth animations, instant feedback
- **Clean & Focused:** Less visual clutter, clear hierarchy
- **Familiar UX:** Patterns similar to Discord/Slack (familiar to gamers)
- **Maintain Features:** All v1.2.0 features must be preserved

### Current Pain Points (from code analysis)
- Pixelated aesthetic may feel dated
- Layout may be cluttered with too many cards
- Multi-quest visibility could be clearer
- Timer progress could be more prominent
- Settings are complex (multiple tabs, many options)

---

## 📁 Figma File Structure

```
Discord Quest Manager Design/
├── 📁 Design System/
│   ├── 📁 Colors/
│   │   ├── Primary/
│   │   ├── Semantic/
│   │   └── Gradients/
│   ├── 📁 Typography/
│   │   ├── Font Families/
│   │   ├── Font Sizes/
│   │   └── Font Weights/
│   ├── 📁 Spacing/
│   │   ├── Scale/
│ │   └── Layout/
│   ├── 📁 Effects/
│   │   ├── Shadows/
│   │   ├── Blur/
│   │   └── Gradients/
│   └── 📁 Borders/
│       ├── Radius/
│       └── Width/
├── 📁 Components/
│   ├── 📁 Buttons/
│   │   ├── Primary/
│   │   ├── Secondary/
│   │   ├── Icon Button/
│   │   └── Danger/
│   ├── 📁 Cards/
│   │   ├── Default/
│   │   ├── Elevated/
│   │   └── Filled/
│   ├── 📁 Inputs/
│   │   ├── Search/
│   │   ├── Text/
│   │   └── Dropdown/
│   ├── 📁 Lists/
│   │   ├── Game Item/
│   │   ├── Favorite Item/
│   │   └── Recent Item/
│   ├── 📁 Progress/
│   │   ├── Linear/
│   │   └── Circular/
│   ├── 📁 Indicators/
│   │   ├── Status/
│   │   ├── Badge/
│   │   └── Timer/
│   └── 📁 Navigation/
│       ├── Sidebar/
│       ├── Tab/
│       └── Breadcrumb/
├── 📁 Screens/
│   ├── 📁 Main/
│   │   ├── State: Default/
│   │   ├── State: Quest Running/
│   │   ├── State: Multi-Quest/
│   │   └── State: Empty Queue/
│   ├── 📁 Settings/
│   │   ├── Tab: Theme/
│   │   ├── Tab: Quest/
│   │   ├── Tab: System/
│   │   ├── Tab: Dummy/
│   │   └── Tab: About/
│   ├── 📁 About/
│   │   └── Modal/
│   └── 📁 Dummy Window/
│       ├── State: Running/
│       ├── State: Paused/
│       └── State: Completed/
└── 📁 Assets/
    ├── 📁 Icons/
    └── 📁 Images/
```

---

## 🎨 Design System Setup

### Color Palette (Catppuccin-based)

#### Primary Colors
```
Background:    #1e1e2e (Base)
Surface:       #313244 (Cards/Containers)
Surface 0:     #45475a (Inputs)
Surface 1:     #585b70 (Hover)
Text:          #cdd6f4 (Primary)
Text Muted:    #a6adc8 (Secondary)
```

#### Accent Colors
```
Primary:      #89b4fa (Blue)
Success:      #a6e3a1 (Green)
Warning:      #f9e2af (Yellow)
Danger:       #f38ba8 (Red)
Accent:       #cba6f7 (Mauve)
Highlight:     #f5c2e7 (Pink)
```

#### Semantic Colors
```
Background:   #1e1e2e
Surface:      #313244
Surface 0:    #45475a
Surface 1:    #585b70
Border:       #45475a
Divider:      #313244
Text:         #cdd6f4
Text Muted:   #a6adc8
Text Faint:   #6c7086
```

### Typography

#### Font Families
```
Primary:   Inter or Segoe UI
Monospace: JetBrains Mono or Fira Code (for timer/code)
```

#### Font Sizes
```
Display:     24px / 32px (1.5rem / 2rem)
Title:       18px / 20px (1.125rem / 1.25rem)
Heading:     16px (1rem)
Body:        14px (0.875rem)
Small:       12px (0.75rem)
Tiny:        11px (0.6875rem)
```

#### Font Weights
```
Regular:  400
Medium:   500
Semibold: 600
Bold:     700
```

### Spacing Scale (8pt Grid)

```
Scale 0:  0px
Scale 1:  4px
Scale 2: 8px
Scale 3: 12px
Scale 4: 16px
Scale 5: 20px
Scale 6: 24px
Scale 7: 32px
Scale 8: 40px
Scale 9: 48px
Scale 10: 56px
```

### Border Radius

```
Small:  4px
Medium: 8px
Large: 12px
X-Large: 16px
Full: 9999px (pill)
```

### Shadows

```
Subtle:  0 1px 3px rgba(0, 0, 0, 0.12)
Medium: 0 4px 6px rgba(0, 0, 0, 0.16)
Large:  0 8px 12px rgba(0, 0, 0, 0.24)
X-Large: 0 12px 24px rgba(0, 0, 0, 0.32)
```

---

## 🧩 Component Designs

### Button - Primary
```
States: Default, Hover, Active, Disabled
Size:  Height 40px, Padding X 24px
Border Radius: 8px
Icon: 20x20px (if present)
Background: #89b4fa (blue)
Text: #1e1e2e (dark)
Shadow: Medium shadow
Transition: All 150ms ease
```

### Button - Secondary
```
States: Default, Hover, Active, Disabled
Size:  Height 36px, Padding X 20px
Border Radius: 8px
Background: Transparent
Border: 1px solid #45475a
Text: #cdd6f4
```

### Button - Icon Only
```
Size: 40x40px (square)
Border Radius: 8px
Background: #313244
Icon: 20x20px
Hover: #45475a
```

### Card - Default
```
Background: #313244
Border Radius: 12px
Padding: 16px
Shadow: Subtle shadow
Border: 1px solid #45475a (optional)
```

### Card - Elevated
```
Background: #313244
Border Radius: 12px
Padding: 16px
Shadow: Medium shadow
Border: None
```

### Input - Search
```
Height: 44px
Border Radius: 8px
Background: #45475a
Border: 1px solid transparent
Focus: Border #89b4fa
Placeholder: #6c7086
Icon: 20x20px (search icon)
```

### List Item - Game
```
Height: 56px
Background: Transparent
Hover: #45475a
Selected: #89b4fa with 20% opacity
Left: Checkbox (24x24px)
Middle: Game name + exe name
Right: Action button (add/remove)
```

### Progress Bar - Linear
```
Height: 8px
Background: #45475a
Fill: #a6e3a1 (green)
Border Radius: 4px
Animation: Smooth transition 300ms
```

### Progress Bar - Circular (Timer)
```
Size: 120x120px
Stroke Width: 8px
Background: #45475a
Fill: #a6e3a1
Center: Time text (MM:SS)
```

---

## 📱 Screen Designs

### Screen 1: Main Window (Default State)

#### Layout: Sidebar + Main Content
```
┌─────────────────────────────────────────────────────────────┐
│  Sidebar (250px)              │  Main Content (Flexible)              │
├─────────────────────────────────────────────────────────────┤
│  [Logo + App Name]            │  ┌──────────────────────────────────┐  │
│  ● DATABASE READY             │  │  🔍 Search Games...           │  │
│  26,432 Games Available      │  └──────────────────────────────────┘  │
│                             │                                     │  │
│  ⭐ Favorites                │  ┌──────────────────────────────────┐  │
│  ▢ Game 1                   │  │  Target Executables             │  │
│  ▢ Game 2                   │  │                                  │  │
│  ▢ Game 3                   │  │  [Empty State]                   │  │
│                             │  │  Search to add games            │  │
│  ⏱ Recent                    │  │  to your queue                  │  │
│  ▢ Game A                   │  │                                  │  │
│  ▢ Game B                   │  └──────────────────────────────────┘  │
│  ▢ Game C                   │                                     │  │
│                             │  ┌──────────────────────────────────┐  │
│  [Spacer]                   │  │  Quest Queue (0 items)          │  │
│                             │  │                                  │  │
│  [🗑 Clean All Data]           │  │  ┌──────────────────────────────────┐  │
│  [⚙️ Settings]              │  │  │  Start Quest Button           │  │
│                             │  │  └──────────────────────────────────┘  │
└─────────────────────────────────────────────────────────────┘
```

#### Key Elements
- **Sidebar (fixed 250px width):** Logo, status, favorites, recent, buttons
- **Main Content (flexible):** Search bar, target executables, queue, controls
- **Status Indicator:** Green dot with status text
- **Quick Actions:** Clean data, Settings at bottom of sidebar

---

### Screen 2: Main Window (Quest Running)

#### Layout: With Active Quest Progress
```
┌─────────────────────────────────────────────────────────────┐
│  Sidebar (250px)              │  Main Content (Flexible)              │
├─────────────────────────────────────────────────────────────┤
│  [Logo + App Name]            │  ┌──────────────────────────────────┐  │
│  ● QUEST RUNNING             │  │  🔍 Search Games...           │  │
│  1 Active Quest            │  └──────────────────────────────────┘  │
│                             │                                     │  │
│  ⭐ Favorites                │  ┌──────────────────────────────────┐  │
│  ▢ Game 1                   │  │  🎮 Game: Game Name            │  │
│  ▢ Game 2                   │  │  ⏱️ 14:32 / 15:00            │  │
│  ▢ Game 3                   │  │  ████████████░░░░░░░░░ 96%   │  │
│                             │  │                                  │  │
│  ⏱ Recent                    │  │  [Pause] [Stop]                  │  │
│  ▢ Game A                   │  └──────────────────────────────────┘  │
│  ▢ Game B                   │                                     │  │
│  ▢ Game C                   │  ┌──────────────────────────────────┐  │
│  [Spacer]                   │  │  Quest Queue (2 queued)          │  │
│                             │  │  • Game 2 [x] [Start]          │  │
│  [🗑 Clean All Data]           │  │  • Game 3 [x] [Start]          │
│  [⚙️ Settings]              │  └──────────────────────────────────┘  │
└─────────────────────────────────────────────────────────────┘
```

#### Key Elements
- **Status Changes:** Red dot, "QUEST RUNNING"
- **Active Quest Card:** Shows current game, timer, progress bar
- **Timer Display:** Prominent countdown (MM:SS / total)
- **Progress Bar:** Visual progress indicator
- **Controls:** Pause/Stop buttons for active quest
- **Queue Management:** Shows queued games with quick start/stop

---

### Screen 3: Main Window (Multi-Quest Active)

#### Layout: Multiple Quests Running
```
┌─────────────────────────────────────────────────────────────┐
│  Sidebar (250px)              │  Main Content (Flexible)              │
├─────────────────────────────────────────────────────────────┤
│  [Logo + App Name]            │  ┌──────────────────────────────────┐  │
│  ● 2 QUESTS RUNNING         │  │  🔍 Search Games...           │  │
│  [Limit: 0 (Unlimited)]      │  └──────────────────────────────────┘  │
│                             │                                     │  │
│  ⭐ Favorites                │  ┌──────────────────────────────────┐  │
│  ▢ Game 1                   │  │  Quest 1                        │  │
│  ▢ Game 2                   │  │  🎮 Game: Game Name            │  │
│  ▢ Game 3                   │  │  ⏱️ 10:45 / 15:00            │  │
│                             │  │  ██████████░░░░░░░░░ 71%   │  │
│  ⏱ Recent                    │  │  [Pause] [Stop]                  │  │
│  ▢ Game A                   │  ├──────────────────────────────────┤  │
│  ▢ Game B                   │  │  Quest 2                        │  │
│  ▢ Game C                   │  │  🎮 Game: Another Game        │  │
│  [Spacer]                   │  │  ⏱️ 03:12 / 15:00            │  │
│                             │  │  ████░░░░░░░░░░░░░░░░░ 21%   │  │
│  [🗑 Clean All Data]           │  │  [Pause] [Stop]                  │
│  [⚙️ Settings]              │  └──────────────────────────────────┘  │
└─────────────────────────────────────────────────────────────┘
```

#### Key Elements
- **Status:** Shows active quest count
- **Stacked Quest Cards:** Each quest has its own card
- **Individual Controls:** Pause/Stop per quest
- **Compact Display:** Smaller timer to fit multiple quests
- **Scrollable:** Quest cards stack vertically

---

### Screen 4: Settings (Theme Tab)

#### Layout: Tabbed Settings Dialog
```
┌─────────────────────────────────────────────────────────────┐
│  Settings                                   [x]                    │
├─────────────────────────────────────────────────────────────┤
│  [Theme] [Quest] [System] [Dummy] [About]                           │
├─────────────────────────────────────────────────────────────┤
│                                                              │
│  Theme Selection                                             │
│  ┌────────────────────────────────────────────────────────┐  │
│  │  ● Catppuccin Mocha (Dark)                             │  │
│  │  ○ Catppuccin Latte (Light)                            │  │
│  │  ○ Custom                                             │  │
│  └────────────────────────────────────────────────────────┘  │
│                                                              │
│  Custom Theme Editor (only shown when Custom selected)       │
│  ┌────────────────────────────────────────────────────────┐  │
│  │  Background:  [Color Picker] #1e1e2e              │  │
  │  Surface:      [Color Picker] #313244              │  │
│  │  Text:          [Color Picker] #cdd6f4              │  │
  │  Primary:       [Color Picker] #89b4fa              │  │
  │  [Reset to Defaults]                                       │  │
  │  [Save Custom Theme]                                      │  │
  └────────────────────────────────────────────────────────┘  │
│                                                              │
│  [Cancel]                    [Save]                        │
└─────────────────────────────────────────────────────────────┘
```

#### Key Elements
- **Tab Navigation:** 5 tabs (Theme, Quest, System, Dummy, About)
-**Radio Buttons:** For theme selection
-**Color Picker:** Custom theme editor
-**Buttons:** Cancel, Save at bottom

---

### Screen 5: Settings (Quest Tab)

#### Layout: Quest Configuration
```
┌─────────────────────────────────────────────────────────────┐
│  Settings                                   [x]                    │
├─────────────────────────────────────────────────────────────┤
│  [Theme] [Quest] [System] [Dummy] [About]                           │
├─────────────────────────────────────────────────────────────┤
│                                                              │
│  Quest Duration                                             │
│  ┌────────────────────────────────────────────────────────┐  │
│  │  ● 5 minutes                                           │  │
│  │  ○ 10 minutes                                          │  │
│  │  ● 15 minutes                                          │  │
│  │  ○ 30 minutes                                          │  │
│  │  ○ Custom: [15] minutes                                 │  │
│  └────────────────────────────────────────────────────────┘  │
│                                                              │
│  ☑ Remember last used duration                            │
│                                                              │
│  Multi-Quest Concurrency                                    │
│  ┌────────────────────────────────────────────────────────┐  │
│  │  Run: [3] quests simultaneously                   │  │
│  │  ▼                                                    │  │
│  │  Note: 0 = unlimited                               │  │
│  └────────────────────────────────────────────────────────┘  │
│                                                              │
│  [Cancel]                    [Save]                        │
└─────────────────────────────────────────────────────────────┘
```

---

### Screen 6: Settings (System Tab)

#### Layout: System Configuration
```
┌─────────────────────────────────────────────────────────────┐
│  Settings                                   [x]                    │
├─────────────────────────────────────────────────────────────┤
│  [Theme] [─Quest─] [System] [Dummy] [About]                           │
├─────────────────────────────────────────────────────────────┤
│                                                              │
│  Data Folder Location                                       │
│  ┌────────────────────────────────────────────────────────┐  │
│  │  [📁] %APPDATA%\DiscordQuestManager                             │  │
│  │  [Change...]                                          │  │
│  └────────────────────────────────────────────────────────┘  │
│                                                              │
│  Default EXE Creation Path                                  │
│  ┌────────────────────────────────────────────────────────┐  │
│  │  [📁] E:\Projects\Apps\Discord\DiscordQuestManager\            │  │
│  │  [Change...]                                          │  │
│  └────────────────────────────────────────────────────────┘  │
│                                                              │
│  System Settings                                             │
│  ☑ Minimize to system tray when closing                     │
│  ☑ Auto-clean dummy files on exit                           │
│  ☑ Open Discord automatically if not running                  │
│  ☑ Check for updates on startup                           │
│                                                              │
│  [Cancel]                    [Save]                        │
└─────────────────────────────────────────────────────────────┘
```

---

### Screen 7: Settings (Dummy Tab)

#### Layout: Dummy Window Configuration
```
┌─────────────────────────────────────────────────────────────┐
│  Settings                                   [x]                    │
├─────────────────────────────────────────────────────────────┤
│  [Theme] [Quest] [System] [Dummy─] [About]                           │
├─────────────────────────────────────────────────────────────┤
│                                                              │
│  Cat Character Selection                                     │
│  ┌────────────────────────────────────────────────────────┐  │
│  │  🐱 Cat-1 (Default)  🐱 Cat-2  🐱 Cat-3              │  │
│  │  🐱 Cat-4            🐱 Cat-5  🐱 Cat-6              │  │
│  └────────────────────────────────────────────────────────┘  │
│                                                              │
│  Dummy Window Settings                                       │
│  ☑ Show animated cat character                            │
│  ☑ Play alarm when quest completes                        │
│  Alarm Sound: [Default ▼]  Volume: [100%]                    │
│                                                              │
│  [Cancel]                    [Save]                        │
└─────────────────────────────────────────────────────────────┘
```

---

### Screen 8: About Dialog

#### Layout: Simple Modal
```
┌─────────────────────────────────────────────────────────────┐
│  About                                   [x]                    │
├─────────────────────────────────────────────────────────────┤
│                                                              │
│  [Icon]                                                    │
│                                                              │
│  Discord Quest Manager                                      │
│  Version 1.2.0                                             │
│                                                              │
│  Created by Aliester Eroan                                    │
│                                                              │
│  Emulates game processes to solve Discord quests.                │
│                                                              │
│  ┌────────────────────────────────────────────────────────┐  │
│  │  [Check for Updates]                                    │  │
│  └────────────────────────────────────────────────────────┘  │
│                                                              │
│  [Close]                                                     │
└─────────────────────────────────────────────────────────────┘
```

---

### Screen 9: Dummy Window (Running State)

#### Layout: Minimized Quest Window
```
┌─────────────────────────────────────────────────────────────┐
│  🎮 Game Name                                    [-] [✕]  │
├─────────────────────────────────────────────────────────────┤
│                                                              │
│  [Animated Cat GIF]                                          │
│                                                              │
│  Running...                                                 │
│  ⏱️ 14:32 / 15:00                                           │
│  ████████████░░░░░░░░░ 96%                                    │
│                                                              │
│  [Pause] [Stop]                                              │
└─────────────────────────────────────────────────────────────┘
```

#### Key Elements
- **Minimal UI:** Just title, cat animation, timer, controls
- **Topmost:** Always visible (as in current implementation)
- **Animated Cat:** 6 different cats with animations
- **Progress:** Visual progress indicator
- **Controls:** Pause, Stop, Close

---

## 🎯 Layout Options

### Option A: Modern Sidebar (Recommended)
- **Similar to Discord/Slack:** Familiar to gamers
- **Sidebar width:** 260px (current is 250px)
- **Main content:** Takes remaining space
- **Pros:** Familiar, space-efficient, proven pattern
- **Cons:** Less space for content when sidebar is large

### Option B: Dashboard Cards
- **Grid-based layout:** Cards for each section
- **No sidebar:** Everything in main area
- **Pros:** More content space, modern feel
- **Cons:** May feel cluttered with many features

### Option C: Compact Toolbar
- **Top toolbar:** Search, queue status, settings
- **Sidebar hidden/collapsible**
- **Pros:** Maximum content space
- **Cons:** More complex, less discoverable features

---

## 🔧 Figma Skills You Need

### Essential Skills (Beginner)
1. **Basic Navigation**
   - Frames, Components, Pages
   - Layers panel
   - Properties panel

2. **Shapes & Vectors**
   - Rectangle, Ellipse, Line tools
   - Boolean operations (union, subtract, intersect)
   - Corner radius
   - Stroke and fill

3. **Text & Typography**
   - Text tool
   - Font selection
   - Font size, weight, line height
   - Text alignment

4. **Colors**
   - Fill
   - Stroke
   - Color picker
   - Color palette
   - Gradient fills

5. **Components**
   - Create component
   - Override properties
   - Component instances
   - Auto layout

### Intermediate Skills
1. **Auto Layout**
   - Frame layout (horizontal, vertical)
   - Constraints
   - Auto layout padding/margin
   - Responsive frames

2. **Design Tokens (Variables)**
   - Create color variables
   - Create number variables (spacing, sizing)
   - Use variables in designs
   - Mode switching (light/dark)

3. **Components (Advanced)**
   - Component properties
   - Component variants
   - Nested components
   - Instance swap

4. **Effects**
   - Drop shadows
   - Layer blur
   - Background blur
   - Gradient fills

5. **Interactive Components**
   - Button states (default, hover, pressed, disabled)
   - Interactive components
   - Prototyping

### Advanced Skills
1. **Variants**
   - Component variants (buttons with different styles)
   - Instance properties
   - Property mapping

2. **Components from FigJam**
   - Importing components
   - UI kits
   - Design systems

3. **Plugin Ecosystem**
   - Content reel (import design assets)
   - Arc (charting)
   - Autoflow (rename layers)
   - Design system kits

4. **Collaboration**
   - Team libraries
   - Sharing files
   - Comments
   - Version history

---

## 📚 Recommended Learning Path

### Week 1: Figma Basics
1. Figma interface tour
2. Create simple wireframe (rectangle tool)
3. Add text and basic styling
4. Create basic component (button)
5. Use components in design

### Week 2: Design System
1. Set up color variables
2. Create spacing scale
3. Create typography styles
4. Create shadow styles
5. Apply design tokens throughout

### Week 3: Components
1. Design button variants (primary, secondary, icon)
2. Design card component
3. Design input component
4. Create component library
5. Use components in screens

### Week 4: Screens & Interactions
1. Design main screen (default state)
2. Design interactive states (hover, active, disabled)
3. Create simple prototype
4. Design remaining screens
5. Animate transitions

### Week 5: Refinement
1. Apply design system consistently
2. Adjust spacing and hierarchy
3. Create light/dark mode
4. Export assets for development
5. Prepare handoff documentation

---

## 🎨 Figma Design Tips for This Project

### 1. Start with Current Features
List all current features first:
- ✅ Game search
- ✅ Favorites/Recent lists
- ✅ Quest queue management
- ✅ Timer/progress display
- ✅ Multi-quest support
- ✅ Settings (5 tabs, many options)
- ✅ Clean dummies utility
- ✅ About dialog
- ✅ Dummy window with cat animations

### 2. Design for Dark Mode First
Since current app uses dark theme (Catppuccin Mocha):
- Start with dark color palette
- Ensure good contrast for accessibility
- Test light mode variant later

### 3. Use Auto Layout
- Use frames for responsiveness
- Set constraints for dynamic content
- Design for minimum window size (1000x600)

### 4. Create Reusable Components
- Buttons, cards, inputs, lists
- Make them adaptable (different sizes, states)
- Include all states (default, hover, active, disabled)

### 5. Design for Gamers
- Familiar patterns (Discord/Slack-inspired)
- Clear visual feedback (success/error states)
- Minimal distraction (they're playing games, not staring at the app)
- Fast interactions (one-click actions)

### 6. Consider Animated Transitions
- Button hover effects (150ms ease)
- Card expansion/collapse
- Progress bar animations
- Theme switch transitions

### 7. Design for Clarity
- Clear visual hierarchy (most important = most prominent)
- Group related items together
- Use consistent spacing
- Avoid visual clutter

---

## 📝 Handoff to Development

When designs are ready, provide:
1. **Design System Export**
   - CSS variables for colors
   - Spacing scale
   - Typography system
   - Component specs (dimensions, states)

2. **Asset Export**
   - Icons (PNG, SVG if possible)
   - Cat animations (GIF, frames)
   - Logo

3. **Interactive Prototype**
   - Link to Figma prototype
   - Document interactions and states

4. **Documentation**
   - Component usage guidelines
   - Color usage rules
   - Spacing guidelines
   - Animation specs

---

## 🚀 Next Steps

1. **Download Figma** (free at figma.com)
2. **Create new file** named "Discord Quest Manager"
3. **Set up design system** (colors, typography, spacing)
4. **Create component library** (buttons, cards, inputs, lists)
5. **Design screens** (main, settings, about, dummy window)
6. **Create interactive prototype**
7. **Export assets** for implementation

---

## 💡 Pro Tips

- **Use styles for consistency:** Apply styles to text, colors, effects
- **Use variants for flexibility:** Create button variants for different styles
- **Use constraints for responsiveness:** Ensure design adapts to window size
- **Name layers logically:** e.g., "Button/Primary/Default", "Card/Elevated/Hover"
- **Use frames for layout:** Auto layout makes responsive design easier
- **Test in dark mode first:** Ensure good contrast from the start
- **Gather feedback early:** Share with friends who use Discord/Slack
- **Keep it simple:** Don't over-design - focus on clarity and usability

---

## 🎯 Quick Start Template

### Figma File Structure
```
Discord Quest Manager.figma
├── 📁 Design System
│   ├── 📁 Colors
│   ├── 📁 Typography
│   ├── 📁 Spacing
│   └── 📁 Effects
├── 📁 Components
│   ├── 📁 Buttons
│   ├── 📁 Cards
│   ├── 📁 Inputs
│   └── 📁 Lists
├── 📁 Screens
│   ├── Main
│   ├── Settings
│   ├── About
│   └── Dummy Window
└── 📁 Assets
```

### First Design (Wireframe)
Create a low-fidelity wireframe showing:
- Sidebar on left (250px)
- Main content area (flexible)
- Search bar at top
- Queue/cards below search
- Status indicator in sidebar
- Settings button at bottom of sidebar

### Second Design (Mid-Fidelity)
Add:
- Colors from Catppuccin palette
- Proper typography
- Card styling
- Button styling
- Progress bar styling

### Third Design (High-Fidelity)
Add:
- Shadows and effects
- Hover states
- Active states
- Animations
- All screens
- Interactive prototype

---

## 📊 Evaluation Checklist

When reviewing your design, ask:
- [ ] Is the most important action (Start Quest) prominently displayed?
- [ ] Can I search, add, and start a quest in under 5 clicks?
- [ ] Can I see the timer/progress clearly while it's running?
- [ ] Can I access settings without interrupting a quest?
- [ ] Is the visual hierarchy clear (primary vs secondary vs tertiary)?
- [ ] Does it work in both dark and light modes?
- [ ] Is it responsive to window resizing?
- [ ] Does it feel familiar to Discord/Slack users?
- [ ] Is it clean and not cluttered?
- [ ] Are all features from v1.2.0 preserved?

---

## 🎨 Color Inspiration

### Current Palette (Catppuccin)
https://catppuccin.com/

### Alternative Palettes
- **Dracula:** Dark theme with high contrast
- **Nord:** Similar to Catppuccin, very popular
- **Gruvbox:** Warm dark theme
- **Tokyo Night:** VS Code default dark theme

### UI Inspiration
- **Discord:** Familiar sidebar + channel list pattern
- **Slack:** Similar sidebar + channel list
- **VS Code:** Panel-based layout, clean
- **Notion:** Clean card-based layout

---

## 🔗 Resources

### Figma Learning
- Figma's official YouTube channel
- Figma Community forums
- Figma "Tips & Tricks" blog

### Design Resources
- Dribbble (UI/UX inspiration)
- Behance (high-quality designs)
- Pinterest (mood boards)
- UI Movement (UI patterns)

### Discord Quest Manager Specific
- Current app screenshots (for comparison)
- Discord's actual UI (for reference)
- Similar app designs (process managers, timers)

---

**Happy designing! 🎨**
