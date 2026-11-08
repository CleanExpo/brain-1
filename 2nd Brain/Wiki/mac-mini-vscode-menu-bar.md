---
type: wiki
updated: 2026-08-14
---

# Mac Mini — VS Code / Cursor menu bar

On this Mini (`Phills-Mac-mini`, VS Code 1.133), **File / Edit / Selection / View / Go / Run / Terminal / Help** are the native macOS application menu. They are **not** drawn inside the VS Code window chrome (custom title bar / Modern UI skin). Microsoft does not support an in-window application menu on native Mac.

## Where they appear

Top of the **main 1080p display**, only while Code is frontmost. The Unite-Group VS Code window sits at `y=30` under that bar. Cursor Agents on the 1440p display has a reduced menu (File, Edit, View, Window, Help) — Selection / Go / Run / Terminal are missing there by product design.

## Pin (applied 2026-08-14)

System Settings → Control Center → **Automatically hide and show the menu bar** → **Never**.

That combination is `AppleMenuBarVisibleInFullscreen=true` + `_HIHideMenuBar=false`. The Mini had been on **In Full Screen Only**, which hid the bar on the fullscreen Cursor Agents display.

VS Code / Cursor user settings also set:

- `window.menuBarVisibility`: `visible`
- `window.nativeFullScreen`: `false`
- `window.titleBarStyle`: `custom`
- `window.customTitleBarVisibility`: `windowed`

On Mac, `menuBarVisibility` is forced to classic (system bar). `visible` documents intent; it does not move File/Edit into the window. `titleBarStyle` needs a full app restart to apply.

Live AppleScript check: `autohide menu bar of dock preferences` must be `false`; Code must not be fullscreen.

## Do not

Do not chase `View: Toggle Menu Bar` or `window.menuStyle: custom` as a way to pin File/Edit inside the Mac window. Those are Windows/Linux (and context-menu) paths. Use **Command-Shift-P** for in-window command access.
