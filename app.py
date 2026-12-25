"""Dhaka Flix Drive - Made by Afrid Islam Rabbi
Mount your ISP local media server as a Windows drive letter.
Requirements: Python 3.10+ (stdlib only), WinFsp + rclone (one-click setup inside).
"""
import os, shutil, subprocess, sys, threading, tkinter as tk
from tkinter import ttk, messagebox

APP = "Dhaka Flix Drive"
AUTHOR = "Made by Afrid Islam Rabbi"
GITHUB = "https://github.com/Afridislam"
DEFAULT_URL = "http://172.16.50.14/DHAKA-FLIX-14/"
CREATE_NO_WINDOW = 0x08000000 if sys.platform == "win32" else 0

def find_rclone():
    p = shutil.which("rclone")
    if p: return p
    cand = os.path.expandvars(r"%LOCALAPPDATA%\Microsoft\WinGet\Links\rclone.exe")
    return cand if os.path.exists(cand) else None

def winget_install(pkg):
    return subprocess.run(["winget","install","--id",pkg,"-e",
        "--accept-source-agreements","--accept-package-agreements"],
        creationflags=CREATE_NO_WINDOW).returncode

def startup_set(enabled, cmd):
    if sys.platform != "win32": return
    import winreg
    key = winreg.OpenKey(winreg.HKEY_CURRENT_USER,
        r"Software\Microsoft\Windows\CurrentVersion\Run", 0, winreg.KEY_SET_VALUE)
    if enabled: winreg.SetValueEx(key, APP, 0, winreg.REG_SZ, cmd)
    else:
        try: winreg.DeleteValue(key, APP)
        except FileNotFoundError: pass
    winreg.CloseKey(key)

def startup_get():
    if sys.platform != "win32": return False
    import winreg
    try:
        key = winreg.OpenKey(winreg.HKEY_CURRENT_USER,
            r"Software\Microsoft\Windows\CurrentVersion\Run")
        winreg.QueryValueEx(key, APP); winreg.CloseKey(key); return True
    except OSError: return False

class DriveApp(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title(APP); self.geometry("460x430"); self.resizable(False, False)
        self.configure(bg="#0a192f"); self.proc = None
        try: self.iconbitmap(os.path.join(os.path.dirname(os.path.abspath(__file__)), "logo.ico"))
        except Exception: pass
        tk.Label(self, text="🎬 Dhaka Flix Drive", font=("Segoe UI",20,"bold"),
                 fg="#33ff88", bg="#0a192f").pack(pady=(18,2))
        tk.Label(self, text="ISP local server → Windows drive", fg="#9fb3c8", bg="#0a192f").pack()
        tk.Label(self, text="Server URL:", fg="#ffffff", bg="#0a192f").pack(anchor="w", padx=30, pady=(16,2))
        self.url = tk.Entry(self, width=52); self.url.insert(0, DEFAULT_URL); self.url.pack(padx=30)
        row = tk.Frame(self, bg="#0a192f"); row.pack(pady=12)
        tk.Label(row, text="Drive letter:", fg="#ffffff", bg="#0a192f").pack(side="left")
        self.letter = ttk.Combobox(row, values=[c+":" for c in "ZYXWVUTSRQPONMLK"], width=5, state="readonly")
        self.letter.set("Z:"); self.letter.pack(side="left", padx=8)
        self.startup = tk.BooleanVar(value=startup_get())
        tk.Checkbutton(self, text="Auto-start with Windows (background)", variable=self.startup,
                       fg="#ffffff", bg="#0a192f", selectcolor="#123", activebackground="#0a192f",
                       command=self.toggle_startup).pack()
        self.status = tk.Label(self, text="Status: stopped", fg="#ffd166", bg="#0a192f", font=("Segoe UI",11,"bold"))
        self.status.pack(pady=10)
        btns = tk.Frame(self, bg="#0a192f"); btns.pack()
        for text, cmd in [("⚙ One-Click Setup", self.setup), ("▶ Mount Drive", self.mount),
                          ("⏹ Unmount", self.unmount), ("📁 Open Drive", self.open_drive)]:
            tk.Button(btns, text=text, width=20, command=cmd, bg="#123a5f", fg="#ffffff",
                      activebackground="#1b4f82", relief="flat", pady=6).pack(pady=4)
        tk.Label(self, text=AUTHOR, fg="#33ff88", bg="#0a192f", font=("Segoe UI",10,"bold")).pack(pady=(14,0))
        link = tk.Label(self, text=GITHUB, fg="#6cb2f5", bg="#0a192f", cursor="hand2")
        link.pack(); link.bind("<Button-1>", lambda e: __import__("webbrowser").open(GITHUB))
        if "--background" in sys.argv:
            self.after(500, lambda: (self.mount(), self.iconify()))

    def log(self, msg): self.status.config(text="Status: " + msg)
    def toggle_startup(self):
        exe = sys.executable
        script = os.path.abspath(__file__)
        cmd = f'"{exe}" "{script}" --background' if script.endswith(".py") else f'"{exe}" --background'
        startup_set(self.startup.get(), cmd)
        self.log("auto-start " + ("on" if self.startup.get() else "off"))
    def setup(self):
        def work():
            self.log("Installing WinFsp..."); winget_install("WinFsp.WinFsp")
            self.log("Installing rclone..."); winget_install("Rclone.Rclone")
            self.log("setup done - now click Mount Drive")
        threading.Thread(target=work, daemon=True).start()
    def mount(self):
        if self.proc and self.proc.poll() is None: self.log("already mounted"); return
        rclone = find_rclone()
        if not rclone:
            messagebox.showwarning(APP, "rclone not found. Run One-Click Setup first."); return
        self.proc = subprocess.Popen([rclone,"mount",":http:",self.letter.get(),
            "--http-url",self.url.get().strip(),"--volname","Dhaka Flix",
            "--vfs-cache-mode","full","--dir-cache-time","72h","--read-only"],
            creationflags=CREATE_NO_WINDOW)
        self.log(f"{self.letter.get()} drive mounting... check This PC")
    def unmount(self):
        if self.proc and self.proc.poll() is None:
            self.proc.terminate(); self.proc = None; self.log("drive unmounted")
        else: self.log("not mounted")
    def open_drive(self): os.startfile(self.letter.get() + "\\")

if __name__ == "__main__":
    DriveApp().mainloop()
