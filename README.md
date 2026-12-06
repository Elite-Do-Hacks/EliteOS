# ⌁ EliteOS

> **Experience Beyond Horizon** — A sleek, neon sci-fi local application & game launcher powered by Python and Flask.

![Python](https://img.shields.io/badge/Python-3.8%2B-00f0ff?style=for-the-badge&logo=python&logoColor=white)
![Flask](https://img.shields.io/badge/Flask-Web%20Engine-7c3aed?style=for-the-badge&logo=flask&logoColor=white)
![Platform](https://img.shields.io/badge/Platform-Windows%20%7C%20macOS%20%7C%20Linux-bc00dd?style=for-the-badge)

**EliteOS** (also known as *Elite Deck*) transforms any local directory into a futuristic, console-style dashboard. Built with a lightweight Flask backend and an embedded single-page cyberpunk UI, it lets you browse folders, launch games or applications natively, and locate files on disk—all from a smooth, fullscreen-ready interface.

---

## ✨ Features

- **🚀 Cinematic Boot Sequence:** Launches with an animated sci-fi boot overlay and one-click fullscreen authorization.
- **🌌 Neon Console-Deck UI:** Curved, reactive cards with glowing focus states, a bottom HUD status panel, and slide-in toast notifications.
- **📂 Seamless SPA Navigation:** Browse subdirectories asynchronously without page reloads, complete with smooth horizontal mouse-wheel scrolling carousels.
- **⚡ Native Cross-Platform Launching:** Execute files, scripts, and games directly using your OS's native handler (`Windows`, `macOS`, and `Linux`).
- **🔍 Reveal in File Manager:** Jump straight to any file's location in Windows Explorer, macOS Finder, or your Linux file manager with one click.
- **🛡️ Clean & Safe Workspace:** Automatically filters out hidden files, system clutter (`desktop.ini`, `thumbs.db`, `.` / `$` files), and prevents directory traversal outside the root workspace.
- **🗡️ Elite Assassin Utility:** Includes a dedicated Windows kill-switch script (`Elite Assassin.py`) to cleanly terminate `EliteOS.exe` if compiled into an executable.

---

## 🛠️ Tech Stack

- **Backend:** Python 3, Flask
- **Frontend:** HTML5, CSS3 (Orbitron & Alex Brush typography), Vanilla JavaScript (Fetch API)

---

## 📦 Installation & Usage

### Prerequisites
Make sure you have **Python 3.x** installed on your machine.

### 1. Clone the Repository
```bash
git clone https://github.com/your-username/EliteOS.git
cd EliteOS
```

### 2. Install Dependencies
```bash
pip install flask
```

### 3. Run EliteOS
Place `Main.py` in the root folder containing your games, apps, or files, then run:
```bash
python Main.py
```
EliteOS will start a local server at `http://127.0.0.1:5000` and automatically open the interface in your default web browser.

---

## 🗡️ Using Elite Assassin (Windows)

If you package `Main.py` into a standalone executable (`EliteOS.exe`) using a tool like PyInstaller, you can use **Elite Assassin** to force-close it at any time:

```bash
python "Elite Assassin.py"
```
This runs `taskkill /f /im EliteOS.exe` to immediately terminate the background process.

---

## 📁 Project Structure

```text
EliteOS/
├── Main.py              # Core Flask server, directory scanner, and embedded EliteOS web UI
├── Elite Assassin.py    # Windows task-terminator utility for EliteOS.exe
└── README.md            # Project documentation
```

---

## 📄 License

This project is open-source and available under the [MIT License](LICENSE).