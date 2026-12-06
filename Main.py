import os
import sys
import subprocess
import threading
import webbrowser
from flask import Flask, render_template_string, request, jsonify

app = Flask(__name__)
# Formatting Styles
RESET = "\033[0m"
BOLD = "\033[1m"
UNDERLINE = "\033[4m"

# Bold Text Colors
B_RED = "\033[1;31m"
B_GREEN = "\033[1;32m"
B_YELLOW = "\033[1;33m"
B_BLUE = "\033[1;34m"
B_MAGENTA = "\033[1;35m"
B_CYAN = "\033[1;36m"
B_WHITE = "\033[1;97m"
# Mixed Example: Bold White Text on Red Background (Great for Errors)
ALERT_BG = "\033[1;97;41m"
# Usage Examples
print(f"{B_CYAN}   Elite Deck{RESET}")
print(f"{B_YELLOW}  ⚠️ Warning: Get Ready For The Experience Beyond Horizon {RESET}")
print(f"{ALERT_BG}  EliteOS Deployed {RESET}")
BASE_DIR = os.path.abspath(os.getcwd())
def scan_directory(current_path):
    items = {"folders": [], "files": []}
    if not os.path.exists(current_path):
        return items
    try:
        for item in os.listdir(current_path):
            # ITEM 7: Hidden files, system files, and dots strictly excluded from OS view
            if item == os.path.basename(__file__) or item.startswith('.') or item.startswith('$') or item.lower() in ['desktop.ini', 'thumbs.db']: 
                continue
            full_path = os.path.join(current_path, item)          
            if os.path.isdir(full_path):
                items["folders"].append(item)
            else:
                items["files"].append(item)
    except Exception:
        pass
    items["folders"].sort()
    items["files"].sort()
    return items
HTML_TEMPLATE = """
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <link rel="icon" type="image/svg+xml" href="data:image/svg+xml,<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 100 100'><text y='0.9em' font-size='90' fill='%2300f0ff'>⌁</text></svg>">
    <title>EliteOS</title>
    <link rel="preconnect" href="https://fonts.googleapis.com">
    <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
    <link href="https://fonts.googleapis.com/css2?family=Alex+Brush&family=Orbitron:wght@400;700;900&display=swap" rel="stylesheet">
      
    <style>
        /* ITEM 3 & 5: Neon Sci-Fi Theme, Curved Edges, Smooth Unified Interface */
        * { box-sizing: border-box; -webkit-tap-highlight-color: transparent; font-family: 'Orbitron', sans-serif; }
        body { background: #020408; color: #e2e8f0; padding: 0; margin: 0; width: 100vw; height: 100vh; overflow: hidden; display: flex; justify-content: center; align-items: center; }
        
        /* ITEM 12: Booting Sequence Overlay Interface Animation CSS */
        #boot-screen { position: fixed; top: 0; left: 0; width: 100vw; height: 100vh; background: #020408; z-index: 9999; display: flex; flex-direction: column; justify-content: center; align-items: center; transition: opacity 0.4s ease-out; pointer-events: all; opacity: 1; }
        .boot-logo { font-family: 'Alex Brush', cursive; font-size: 6rem; background: linear-gradient(180deg, #00f0ff 0%, #7c3aed 100%); -webkit-background-clip: text; -webkit-text-fill-color: transparent; filter: drop-shadow(0 0 15px rgba(0,240,255,0.6)); animation: pulseGlow 2s infinite ease-in-out; }
        .boot-bar { width: 250px; height: 3px; background: rgba(255,255,255,0.05); border-radius: 10px; margin-top: 20px; overflow: hidden; position: relative; box-shadow: 0 0 8px rgba(0,240,255,0.2); }
        
        .boot-progress { width: 100%; height: 100%; background: linear-gradient(90deg, #7c3aed, #00f0ff); position: absolute; transform: translateX(-100%); }
        /* Dynamic transition class wrapper handling high-performance rendering flow updates */
        .boot-progress.run-anim { animation: loadProgress 0.8s forwards cubic-bezier(0.1, 0.8, 0.3, 1); }
        
        .boot-status { font-size: 0.65rem; letter-spacing: 3px; color: #00f0ff; text-transform: uppercase; margin-top: 15px; min-height: 15px; opacity: 0.8; animation: pulseText 1.5s infinite; }
        
        .boot-trigger-panel { display: flex; flex-direction: column; align-items: center; opacity: 0; transition: opacity 0.4s ease-in; }
        .boot-trigger-panel.active { opacity: 1; }
        
        .boot-btn { background: linear-gradient(180deg, rgba(0,240,255,0.15), rgba(124,58,237,0.15)); border: 1px solid #00f0ff; color: #00f0ff; font-weight: 700; font-size: 0.75rem; letter-spacing: 2px; padding: 10px 24px; border-radius: 12px; cursor: pointer; text-transform: uppercase; margin-top: 12px; transition: all 0.2s; box-shadow: 0 0 15px rgba(0,240,255,0.2); }
        .boot-btn:hover { background: #00f0ff; color: #020408; box-shadow: 0 0 25px rgba(0,240,255,0.6); transform: scale(1.02); }

        .console-deck { width: 100vw; display: flex; flex-direction: column; align-items: center; justify-content: center; padding: 0 30px; gap: 15px; }
        .deck-header { text-align: center; width: 100%; margin-bottom: -10px; position: relative; }
        
        /* ITEM 2: Upgraded stylized premium text design glow framework */
        .deck-title { font-family: 'Alex Brush', cursive; font-size: 5.5rem; line-height: 1.1; margin: 0; padding: 5px 0; background: linear-gradient(180deg, #ffffff 0%, #c084fc 35%, #00f0ff 100%); -webkit-background-clip: text; -webkit-text-fill-color: transparent; filter: drop-shadow(0 2px 20px rgba(0,240,255,0.5)); }
        
        /* ITEM 1: Dedicated Custom Top Corner Window Expand Utility Control Button */
        .fs-toggle { position: absolute; top: 10px; right: 20px; background: rgba(0, 240, 255, 0.05); border: 1px solid rgba(0, 240, 255, 0.2); color: #00f0ff; padding: 6px 14px; border-radius: 8px; font-size: 0.7rem; font-weight: 700; cursor: pointer; transition: all 0.2s; letter-spacing: 1px; }
        .fs-toggle:hover { background: rgba(0, 240, 255, 0.2); box-shadow: 0 0 10px rgba(0,240,255,0.4); }

        .deck-body { width: 100%; display: flex; flex-direction: column; gap: 18px; overflow: hidden; min-height: 380px; }
        .deck-section { width: 100%; display: flex; flex-direction: column; align-items: flex-start; overflow: hidden; }
        
        .section-label { font-size: 0.75rem; font-weight: 700; text-transform: uppercase; letter-spacing: 3px; color: #64748b; margin-bottom: 8px; padding-left: 4px; width:100%; display:flex; justify-content:space-between; align-items:center; }
        .back-btn { background: rgba(255,255,255,0.03); border: 1px solid rgba(255,255,255,0.1); color: #cbd5e1; padding: 5px 14px; border-radius: 10px; cursor: pointer; font-size: 0.7rem; font-weight:700; text-transform:uppercase; transition: all 0.2s; }
        .back-btn:hover { background: rgba(255,255,255,0.1); color: #fff; border-color: rgba(255,255,255,0.3); }
        
        /* ITEM 8 & 9: Scrolling Carousels optimized to prevent layout flattening or card size crushing */
        .carousel-view { 
            display: flex; 
            gap: 20px; 
            overflow-x: auto; 
            overflow-y: hidden; 
            padding: 8px 6px 16px 6px; 
            width: 100%; 
            scrollbar-width: none; 
            white-space: nowrap; 
            -webkit-overflow-scrolling: touch; 
        }
        .carousel-view::-webkit-scrollbar { display: none; height: 0px; width: 0px; }
        
        /* ITEM 3, 8 & 9: Rounded card containers featuring animated glow effects and reactive focus tracking */
        .game-card { flex-shrink: 0; min-width: 210px; max-width: 210px; height: 145px; background: #090d16; border: 1px solid rgba(255, 255, 255, 0.04); border-radius: 22px; padding: 16px; cursor: pointer; display: flex; flex-direction: column; justify-content: space-between; align-items: flex-start; transition: all 0.3s cubic-bezier(0.2, 0.8, 0.2, 1); box-shadow: 0 10px 30px rgba(0,0,0,0.6); position: relative; overflow: hidden; }
        .game-card-title { font-size: 0.85rem; font-weight: 700; color: #94a3b8; width: 100%; white-space: normal; word-wrap: break-word; display: -webkit-box; -webkit-line-clamp: 2; -webkit-box-orient: vertical; overflow: hidden; line-height: 1.4; letter-spacing: 0.5px; }
        
        .card-actions { width: 100%; display: flex; gap: 8px; transform: translateY(30px); opacity: 0; transition: all 0.3s cubic-bezier(0.2, 0.8, 0.2, 1); }
        
        .inner-play-btn { flex: 2; background: #00f0ff; color: #020408; border: none; border-radius: 12px; padding: 8px 0; font-size: 0.75rem; font-weight: 900; text-transform: uppercase; text-align: center; cursor: pointer; box-shadow: 0 0 12px rgba(0,240,255,0.3); }
        
        /* ITEM 6: Interactive Reveal Action tool assigned directly to Library Card layouts */
        .inner-reveal-btn { flex: 1; background: rgba(255,255,255,0.05); color: #94a3b8; border: 1px solid rgba(255,255,255,0.1); border-radius: 12px; padding: 8px 0; font-size: 0.75rem; font-weight: 700; text-align: center; cursor: pointer; transition: all 0.2s; }
        .inner-reveal-btn:hover { background: rgba(255,255,255,0.15); color: #fff; border-color: rgba(255,255,255,0.3); }
        
        .game-card.folder-card { border-left: 3px solid #bc00dd; }
        .folder-icon { font-size: 1.1rem; margin-bottom: 2px; filter: drop-shadow(0 0 5px rgba(188,0,221,0.5)); }
        
        /* Responsive Card States */
        .game-card:hover { transform: translateY(-5px); background: #0e1424; border-color: rgba(0, 240, 255, 0.2); box-shadow: 0 15px 35px rgba(0,240,255,0.1); }
        .game-card:hover .game-card-title { color: #fff; }
        
        .game-card.selected { background: linear-gradient(135deg, #0b1528 0%, #03273a 100%); border-color: #00f0ff; transform: scale(1.02); box-shadow: 0 0 25px rgba(0, 240, 255, 0.25); }
        .game-card.selected .game-card-title { color: #ffffff; font-weight: 700; }
        .game-card.selected .card-actions { opacity: 1; transform: translateY(0); }
        
        .hud-status-panel { background: #050911; border: 1px solid rgba(255,255,255,0.02); padding: 14px 24px; border-radius: 20px; font-size: 0.8rem; color: #475569; font-weight: 700; text-align: center; width: 100%; letter-spacing: 1.5px; box-shadow: inset 0 2px 8px rgba(0,0,0,0.8); text-transform: uppercase; }
        
        /* ITEM 10: System Launch Alert Notification popups styling */
        #toast-container { position: fixed; bottom: 85px; right: 30px; z-index: 10000; display: flex; flex-direction: column; gap: 10px; }
        .toast-box { background: rgba(5, 9, 17, 0.95); border-left: 4px solid #00f0ff; border-top: 1px solid rgba(0,240,255,0.2); border-bottom: 1px solid rgba(0,240,255,0.2); border-right: 1px solid rgba(0,240,255,0.2); color: #fff; padding: 16px 24px; border-radius: 0 14px 14px 0; font-size: 0.8rem; min-width: 280px; box-shadow: 0 10px 30px rgba(0,0,0,0.5), 0 0 15px rgba(0,240,255,0.1); display: flex; align-items: center; justify-content: space-between; transform: translateX(120%); animation: slideIn 0.3s forwards cubic-bezier(0.1, 0.8, 0.3, 1); }
        .toast-box.error { border-left-color: #ef4444; }
        
        /* Keyframe Sequences */
        @keyframes loadProgress { to { transform: translateX(0); } }
        @keyframes pulseGlow { 0%, 100% { filter: drop-shadow(0 0 10px rgba(0,240,255,0.4)); } 50% { filter: drop-shadow(0 0 25px rgba(0,240,255,0.7)); } }
        @keyframes slideIn { to { transform: translateX(0); } }
        @keyframes pulseText { 0%, 100% { opacity: 0.4; } 50% { opacity: 1; } }
    </style>
</head>
<body>

<div id="boot-screen">
    <div class="boot-logo">EliteOS</div>
    <div class="boot-bar"><div class="boot-progress run-anim"></div></div>
    <div class="boot-status" id="boot-status-text">INITIALIZING CORE STORAGE...</div>
    <div class="boot-trigger-panel" id="boot-panel">
        <button class="boot-btn" onclick="authorizeCoreOS()">Initialize Core OS</button>
    </div>
</div>

<div id="toast-container"></div>

<div class="console-deck">
    <div class="deck-header">
        <div class="deck-title">EliteOS</div>
        <button class="fs-toggle" onclick="toggleFullscreen()">⚡ Fullscreen</button>
    </div>
    
    <div class="deck-body" id="deck-workspace-canvas">
        </div>
    
    <div class="hud-status-panel" id="hud-box">Select A Package Unit To Run</div>
</div>

<script>
    let activeTargetName = "";
    let currentRelPath = "";

    // Initial load parameters injected cleanly on boot sequence pipeline initialization
    const initialFolders = {{ content.folders|tojson }};
    const initialFiles = {{ content.files|tojson }};

    // ITEM 12: Holds boot overlay layout until explicit terminal initiation interaction is committed
    window.addEventListener('DOMContentLoaded', () => {
        setTimeout(() => {
            document.getElementById('boot-status-text').innerText = "MATRIX MAPPING STABLE";
            document.getElementById('boot-panel').classList.add('active');
        }, 800);
        // Stage initial structural lanes cleanly inside memory layout mapping
        renderWorkspaceMatrix(initialFolders, initialFiles);
    });

    function fadeOverlayOut() {
        const bootOverlay = document.getElementById('boot-screen');
        bootOverlay.style.opacity = '0';
        bootOverlay.style.pointerEvents = 'none';
    }

    // ITEM 1: Core dynamic user gesture boot authorization handler matching strict browser policy layers
    function authorizeCoreOS() {
        if (!document.fullscreenElement) {
            document.documentElement.requestFullscreen().catch(() => {
                showNotification("Fullscreen engagement skipped.", false);
            });
        }
        
        // Hide the choice selection box completely to clear the canvas layout for browsing mode transitions
        document.getElementById('boot-panel').style.opacity = '0';
        setTimeout(() => {
            document.getElementById('boot-panel').style.display = 'none';
        }, 400);
        
        fadeOverlayOut();
    }

    function toggleFullscreen() {
        if (!document.fullscreenElement) {
            document.documentElement.requestFullscreen().catch(err => {
                showNotification("Fullscreen mapping failure", true);
            });
        } else {
            document.exitFullscreen();
        }
    }

    // Single-Page Application dynamic array layer reconstruction render pipeline engine
    function renderWorkspaceMatrix(folders, files) {
        const canvas = document.getElementById('deck-workspace-canvas');
        let htmlContent = "";

        // ROW 1: Directories
        if (folders.length > 0) {
            htmlContent += `
            <div class="deck-section">
                <div class="section-label">
                    <span>Directories</span>
                    ${currentRelPath !== "" ? `<button class="back-btn" onclick="navigateBack()">↩ Back</button>` : ""}
                </div>
                <div class="carousel-view scroll-lane">
            `;
            folders.forEach(folder => {
                let folderEscaped = folder.replace(/'/g, "\\\\'");
                htmlContent += `
                    <div class="game-card folder-card" onclick="openFolder('${folderEscaped}')">
                        <div>
                            <div class="folder-icon">📁</div>
                            <div class="game-card-title" style="color: #bc00dd;">${folder}</div>
                        </div>
                        <div style="font-size:0.65rem; color:#475569; font-weight:700; letter-spacing:1px; text-transform:uppercase;">Explore</div>
                    </div>
                `;
            });
            htmlContent += `</div></div>`;
        } else if (currentRelPath !== "") {
            htmlContent += `
            <div class="deck-section" style="margin-bottom: -10px;">
                <div class="section-label">
                    <span>Directories</span>
                    <button class="back-btn" onclick="navigateBack()">↩ Back</button>
                </div>
            </div>
            `;
        }

        // ROW 2: System Library Packages
        htmlContent += `
        <div class="deck-section">
            <div class="section-label"><span>Available Packages</span></div>
            <div class="carousel-view scroll-lane">
        `;

        if (files.length > 0) {
            files.forEach(game => {
                let gameEscaped = game.replace(/'/g, "\\\\'");
                htmlContent += `
                    <div class="game-card" onclick="selectGame(this, '${gameEscaped}', event)">
                        <div class="game-card-title">${game}</div>
                        <div class="card-actions">
                            <button class="inner-play-btn" onclick="executeLauncher('${gameEscaped}', event)">Play</button>
                            <button class="inner-reveal-btn" title="Reveal Location" onclick="revealLocation('${gameEscaped}', event)">📂</button>
                        </div>
                    </div>
                `;
            });
        } else {
            if (folders.length === 0) {
                htmlContent += `<div style="padding:40px; color:#334155; font-size:0.8rem; font-weight:700; text-align:center; width:100%; letter-spacing:1px;">No launchable assets located inside this workspace environment.</div>`;
            }
        }
        
        htmlContent += `</div></div>`;
        canvas.innerHTML = htmlContent;

        // Re-attach horizontal mousewheel matrix scrolling handlers seamlessly
        document.querySelectorAll('.scroll-lane').forEach(lane => {
            lane.addEventListener('wheel', (event) => {
                if (event.deltaY !== 0) {
                    event.preventDefault();
                    lane.scrollLeft += event.deltaY * 1.3;
                }
            });
        });
    }

    // Asynchronous background filesystem bridge fetch execution call pipelines integrated with transition sequence
    function loadDirectoryLane(targetPath) {
        const overlay = document.getElementById('boot-screen');
        const progress = overlay.querySelector('.boot-progress');
        const statusText = document.getElementById('boot-status-text');
        
        // Surface the loading transition screen instantly
        statusText.innerText = "ACCESSING SECTOR MATRIX...";
        overlay.style.pointerEvents = 'all';
        overlay.style.opacity = '1';
        
        // Reset and kick off the hardware matrix progress bar line animation sweep
        progress.classList.remove('run-anim');
        void progress.offsetWidth; // Trigger DOM reflow layout flush
        progress.classList.add('run-anim');

        let hb = document.getElementById('hud-box');
        hb.style.color = "#64748b";
        hb.innerHTML = "SCANNING MATRIX SEGMENT...";

        // Promise orchestration matching hardware fetch completion cleanly to cinematic transition speed curves
        Promise.all([
            fetch('/api/data?path=' + encodeURIComponent(targetPath)).then(res => res.json()),
            new Promise(resolve => setTimeout(resolve, 800))
        ])
        .then(([data]) => {
            currentRelPath = data.current_rel_path;
            renderWorkspaceMatrix(data.content.folders, data.content.files);
            hb.innerHTML = "Select A Package Unit To Run";
            fadeOverlayOut();
        })
        .catch(err => {
            showNotification("Failed resolving local directory matrix mapping structure.", true);
            fadeOverlayOut();
        });
    }

    function openFolder(folderName) {
        let newPath = currentRelPath ? currentRelPath + "/" + folderName : folderName;
        loadDirectoryLane(newPath);
    }

    function navigateBack() {
        let parts = currentRelPath.split('/');
        parts.pop();
        let parentPath = parts.join('/');
        loadDirectoryLane(parentPath);
    }

    // ITEM 10: Centralized instant UI alert pop-up toast pipeline manager
    function showNotification(text, isError = false) {
        const container = document.getElementById('toast-container');
        const box = document.createElement('div');
        box.className = 'toast-box' + (isError ? ' error' : '');
        box.innerHTML = `<span>${text}</span><span style="margin-left:20px;cursor:pointer;opacity:0.5" onclick="this.parentElement.remove()">✕</span>`;
        container.appendChild(box);
        setTimeout(() => { if(box) box.remove(); }, 4000);
    }

    function selectGame(cardElement, name, event) {
        if (event) event.stopPropagation();
        document.querySelectorAll('.game-card').forEach(card => card.classList.remove('selected'));
        cardElement.classList.add('selected');
        activeTargetName = name;
        let hb = document.getElementById('hud-box');
        hb.style.color = "#00f0ff";
        hb.innerHTML = "SYSTEM READY &nbsp;::&nbsp; <b>" + name + "</b>";
    }

    function executeLauncher(name, event) {
        if (event) event.stopPropagation();
        let hb = document.getElementById('hud-box');
        hb.style.color = "#34d399";
        hb.innerHTML = "EXECUTING MODULE &nbsp;::&nbsp; <b>" + name + "</b>";
        
        let targetFile = currentRelPath ? currentRelPath + "/" + name : name;
        showNotification("Launching package: " + name);
        
        fetch('/launch?filename=' + encodeURIComponent(targetFile))
            .then(res => res.json())
            .then(data => {
                if(!data.success) {
                    hb.style.color = "#ef4444";
                    hb.innerHTML = "LAUNCH ERROR &nbsp;::&nbsp; " + data.message;
                    showNotification("Launcher Block: " + data.message, true);
                }
            });
    }

    // ITEM 6: Interactive interface bridge route passing file pointers directly to local disk utilities
    function revealLocation(name, event) {
        if (event) event.stopPropagation();
        let targetFile = currentRelPath ? currentRelPath + "/" + name : name;
        showNotification("Opening file location container...");
        fetch('/reveal?filename=' + encodeURIComponent(targetFile))
            .then(res => res.json())
            .then(data => {
                if(!data.success) {
                    showNotification("Location discovery block: " + data.message, true);
                }
            });
    }
</script>
</body>
</html>
"""

@app.route('/')
def index():
    content = scan_directory(BASE_DIR)
    return render_template_string(HTML_TEMPLATE, content=content)
# Dynamic async data scanner servicing single-page framework navigation modules securely
@app.route('/api/data')
def api_data():
    rel_path = request.args.get('path', '')
    safe_path = os.path.normpath(os.path.join(BASE_DIR, rel_path))
    if not safe_path.startswith(BASE_DIR):
        safe_path = BASE_DIR
        rel_path = ""
    content = scan_directory(safe_path)
    return jsonify(content=content, current_rel_path=rel_path)
# ITEM 13: Clean, high-performance execution runtime optimized explicitly for native desktop platform interactions
@app.route('/launch')
def launch():
    filename = request.args.get('filename', '')
    file_path = os.path.normpath(os.path.join(BASE_DIR, filename))
    if not file_path.startswith(BASE_DIR) or not os.path.exists(file_path):
        return jsonify(success=False, message="Target resource absent from current workspace matrix structure.")
    try:
        if sys.platform == "win32":
            os.startfile(file_path)
        elif sys.platform == "darwin":
            subprocess.Popen(['open', file_path])
        else:
            subprocess.Popen(['xdg-open', file_path])
        return jsonify(success=True)
    except Exception as e: 
        return jsonify(success=False, message=str(e))

# ITEM 6: Core route handler logic resolving disk directory paths and matching target operating systems
@app.route('/reveal')
def reveal():
    filename = request.args.get('filename', '')
    file_path = os.path.normpath(os.path.join(BASE_DIR, filename))
    if not file_path.startswith(BASE_DIR) or not os.path.exists(file_path):
        return jsonify(success=False, message="Target location container inaccessible.")
    try:
        if sys.platform == "win32":
            subprocess.Popen(f'explorer /select,"{file_path}"')
        elif sys.platform == "darwin":
            subprocess.Popen(['open', '-R', file_path])
        else:
            subprocess.Popen(['xdg-open', os.path.dirname(file_path)])
        return jsonify(success=True)
    except Exception as e:
        return jsonify(success=False, message=str(e))
def open_browser():
    webbrowser.open("http://127.0.0.1:5000")
if __name__ == '__main__':
    threading.Timer(1.5, open_browser).start()
    app.run(host='127.0.0.1', port=5000, debug=False)
 # ------------------------------------------------------#