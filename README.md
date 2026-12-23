# DesktopBlocks

**Version 1.0.0 - Multi-platform**

DesktopBlocks is a transparent, full-screen falling-block puzzle game that runs directly over your desktop. Instead of opening a separate game board, it uses your entire primary screen as the playing field, leaving the applications and wallpaper underneath visible.

## Features

- Transparent, always-on-top desktop overlay
- Smooth falling pieces with rotation and collision detection
- Soft drop, hard drop and a landing-position preview
- Lock delay, allowing adjustments after a piece touches the stack
- Row clearing, score tracking and next-piece preview
- Adjustable falling speed
- Automatic pause when the game loses focus, with more transparent blocks on Linux
- Shared game logic and Cairo renderer for Linux and Windows
- Mouse click-through outside the HUD on Linux

## Platform support

| Platform | Backend | Status |
| --- | --- | --- |
| Linux (Wayland) | GTK 3 + GtkLayerShell | Tested on KDE Plasma |
| Windows | PySide6 (Qt 6) | Experimental; Qt backend tested on Linux only |
| Linux (X11) | GTK 3 + GtkLayerShell | Not supported |
| macOS | - | Not` supported |

## Installation

Download the source code by selecting **Code > Download ZIP** on this repository's GitHub page, extract it, and open a terminal in the folder containing `main.py`.

Alternatively, clone the repository using the URL provided by GitHub's **Code** menu.

### Linux (Wayland)

You need Python 3 and a Wayland compositor supporting the Layer Shell protocol, such as KDE Plasma on Wayland, Hyprland or Sway. GNOME and X11 are not supported by the native GTK backend. Support for individual Wayland compositors may vary.

Check your session type:

```bash
echo $XDG_SESSION_TYPE
```

The output should be `wayland`.

#### Arch Linux / CachyOS / Manjaro

```bash
sudo pacman -S python python-gobject python-cairo gtk3 gtk-layer-shell
```

#### Debian / Ubuntu (e.g. Debian 12+ or Ubuntu 24.04+)

```bash
sudo apt update
sudo apt install python3 python3-gi python3-gi-cairo python3-cairo gir1.2-gtk-3.0 gir1.2-gtklayershell-0.1
```

On Ubuntu, the `universe` repository may need to be enabled first. Use a supported Wayland desktop such as KDE Plasma rather than the default GNOME session.

#### Fedora

```bash
sudo dnf install python3 python3-gobject python3-cairo gtk3 gtk-layer-shell
```

#### Run the game

From the project directory, run:

```bash
python3 main.py
```

Use your distribution's system Python for the GTK backend. A standard virtual environment may not have access to the GTK bindings installed by the package manager.

### Windows (experimental)

1. Install 64-bit Python 3.12 from [python.org](https://www.python.org/downloads/). Python 3.12 is the recommended starting point for dependency compatibility, not a tested minimum version.
2. Open PowerShell in the project directory.
3. Create a virtual environment and install the dependencies:

```powershell
py -3.12 -m venv .venv
.\.venv\Scripts\python.exe -m pip install --upgrade pip
.\.venv\Scripts\python.exe -m pip install PySide6 pycairo
```

4. Start the game:

```powershell
.\.venv\Scripts\python.exe main.py
```

You do not need GTK, GtkLayerShell or PyGObject on Windows. The commands above use the virtual environment directly, so activating it is optional.

> **Note:** The Windows backend has not yet been tested on a native Windows installation. Mouse click-through is not implemented in the Qt backend in version 1.0.0. Alt+Tab-based pausing was tested with the Qt backend on Linux.

## Controls

| Key | Action |
| --- | --- |
| Left / Right arrow | Move the active piece |
| Up arrow | Rotate the active piece |
| Down arrow | Soft drop |
| Space | Hard drop |
| F | Toggle falling speed multiplier (1x / 3x) |
| R | Restart the game |
| Escape | Exit the game |

On the Linux backend, click the upper-left HUD to return keyboard focus to the game. Click outside the HUD to interact with applications underneath the overlay. Losing focus pauses the game.

## Project structure

```text
DesktopBlocks/
├── main.py             # Selects the appropriate OS backend
├── game.py             # Shared game state, physics and gameplay logic
├── renderer.py         # Shared Cairo drawing functions
├── backends/
│   ├── linux.py        # GTK3 / GtkLayerShell overlay and input
│   └── windows.py      # PySide6 overlay and input
└── README.md
```

## Roadmap

- [ ] Add mouse click-through outside the HUD to the Qt backend
- [ ] Test and refine the backend on native Windows
- [ ] Improve compatibility across different Wayland compositors

## Technologies

- [Python](https://www.python.org/)
- [Pycairo](https://pycairo.readthedocs.io/)
- [GTK 3 / PyGObject](https://pygobject.gnome.org/)
- [GtkLayerShell](https://github.com/wmww/gtk-layer-shell)
- [PySide6](https://doc.qt.io/qtforpython-6/)

## Feedback

Bug reports and suggestions are welcome through GitHub Issues. For platform-specific bugs, please include your operating system, Python version, desktop environment and session type (Wayland or X11, if applicable).
