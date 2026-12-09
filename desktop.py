"""Windows desktop shell for the local AstraTrade Streamlit engine."""
import ctypes
import os
from pathlib import Path
import socket
import subprocess
import sys
import time
import traceback
from urllib.request import urlopen

ROOT = Path(__file__).resolve().parent
LOG = ROOT / "desktop.log"

def main():
    import webview
    os.chdir(ROOT)
    with socket.socket() as s:
        s.bind(("127.0.0.1", 0))
        port = s.getsockname()[1]
    url = f"http://127.0.0.1:{port}"
    python = Path(sys.executable).with_name("python.exe")
    with LOG.open("w", encoding="utf-8") as log:
        server = subprocess.Popen(
            [str(python), "-m", "streamlit", "run", str(ROOT / "app.py"),
             "--server.address", "127.0.0.1", "--server.port", str(port),
             "--server.headless", "true", "--browser.gatherUsageStats", "false"],
            cwd=ROOT, stdout=log, stderr=subprocess.STDOUT,
            creationflags=subprocess.CREATE_NO_WINDOW,
        )
        try:
            deadline = time.monotonic() + 60
            while time.monotonic() < deadline:
                if server.poll() is not None:
                    raise RuntimeError("Streamlit stopped unexpectedly.")
                try:
                    with urlopen(url + "/_stcore/health", timeout=1) as response:
                        if response.status == 200:
                            break
                except OSError:
                    time.sleep(.25)
            else:
                raise RuntimeError("Local server did not become ready.")
            webview.settings["ALLOW_DOWNLOADS"] = True
            webview.create_window("AstraTrade Terminal | Desktop Edition", url,
                                  maximized=True, min_size=(900, 600))
            webview.start(gui="edgechromium", debug=False)
        finally:
            if server.poll() is None:
                server.terminate()
                try:
                    server.wait(timeout=5)
                except subprocess.TimeoutExpired:
                    server.kill()
                    server.wait()

if __name__ == "__main__":
    try:
        main()
    except Exception:
        details = traceback.format_exc()
        with LOG.open("a", encoding="utf-8") as log:
            log.write("\n" + details)
        ctypes.windll.user32.MessageBoxW(None, f"Could not start AstraTrade. Check {LOG}", "AstraTrade", 0x10)
        sys.exit(1)
