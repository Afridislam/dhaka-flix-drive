"""Dhaka Flix Drive - Made by Afrid Islam Rabbi
One simple app: checks requirements, installs them, then ON/OFF your drive.
GitHub: https://github.com/Afridislam/dhaka-flix-drive
"""
import os, shutil, subprocess, sys, threading, tkinter as tk

APP = "Dhaka Flix Drive"
SERVER_URL = "http://172.16.50.14/DHAKA-FLIX-14/"   # fixed, not editable
DRIVE = "Z:"
CREATE_NO_WINDOW = 0x08000000 if sys.platform == "win32" else 0
BG, FG, ACCENT, MUTED = "#0a192f", "#ffffff", "#33ff88", "#9fb3c8"

def find_rclone():
    p = shutil.which("rclone")
    if p: return p
    cand = os.path.expandvars(r"%LOCALAPPDATA%\Microsoft\WinGet\Links\rclone.exe")
    return cand if os.path.exists(cand) else None

def winfsp_ok():
    return os.path.exists(os.path.expandvars(r"%ProgramFiles(x86)%\WinFsp\bin\winfsp-x64.dll")) or \
           os.path.exists(os.path.expandvars(r"%ProgramFiles%\WinFsp\bin\winfsp-x64.dll"))

def requirements_ok():
    return bool(find_rclone()) and winfsp_ok()

def winget_install(pkg):
    subprocess.run(["winget","install","--id",pkg,"-e",
        "--accept-source-agreements","--accept-package-agreements"],
        creationflags=CREATE_NO_WINDOW)

def startup_set(enabled):
    if sys.platform != "win32": return
    import winreg
    cmd = f'"{sys.executable}" --background' if getattr(sys, "frozen", False) \
          else f'"{sys.executable}" "{os.path.abspath(__file__)}" --background'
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

class App(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title(APP); self.geometry("420x460"); self.resizable(False, False)
        self.configure(bg=BG); self.proc = None
        base = getattr(sys, "_MEIPASS", os.path.dirname(os.path.abspath(__file__)))
        try: self.iconbitmap(os.path.join(base, "logo.ico"))
        except Exception: pass
        tk.Label(self, text="🎬 Dhaka Flix Drive", font=("Segoe UI",20,"bold"),
                 fg=ACCENT, bg=BG).pack(pady=(22,2))
        tk.Label(self, text="Your ISP movie server, as a PC drive", fg=MUTED, bg=BG).pack()
        self.body = tk.Frame(self, bg=BG); self.body.pack(fill="both", expand=True, padx=36, pady=18)
        tk.Label(self, text="Made by Afrid Islam Rabbi", fg=ACCENT, bg=BG,
                 font=("Segoe UI",10,"bold")).pack(pady=(0,14))
        if "--background" in sys.argv and requirements_ok():
            self.show_main(); self.turn_on(); self.iconify()
        elif requirements_ok():
            self.show_main()
        else:
            self.show_setup()

    def clear(self):
        for w in self.body.winfo_children(): w.destroy()

    def big_button(self, text, cmd):
        b = tk.Button(self.body, text=text, command=cmd, bg="#123a5f", fg=FG,
                      activebackground="#1b4f82", relief="flat",
                      font=("Segoe UI",13,"bold"), pady=12)
        b.pack(fill="x", pady=8); return b

    # Step 1: requirements
    def show_setup(self):
        self.clear()
        tk.Label(self.body, text="Step 1 of 2 — Requirements", fg=FG, bg=BG,
                 font=("Segoe UI",13,"bold")).pack(pady=(6,10))
        tk.Label(self.body, text="This app needs two free tools:\nWinFsp and rclone.\n\nClick below and everything\ninstalls automatically.",
                 fg=MUTED, bg=BG, justify="center").pack()
        self.setup_btn = self.big_button("⬇  Download && Install", self.install)
        self.setup_status = tk.Label(self.body, text="", fg="#ffd166", bg=BG)
        self.setup_status.pack(pady=6)

    def install(self):
        self.setup_btn.config(state="disabled")
        def work():
            self.setup_status.config(text="Installing WinFsp… (allow permission if asked)")
            winget_install("WinFsp.WinFsp")
            self.setup_status.config(text="Installing rclone…")
            winget_install("Rclone.Rclone")
            if requirements_ok():
                self.setup_status.config(text="All requirements installed ✅")
                self.big_button("▶  Run", self.show_main)
            else:
                self.setup_status.config(text="Install did not finish. Restart the app and try again.")
                self.setup_btn.config(state="normal")
        threading.Thread(target=work, daemon=True).start()

    # Step 2: main ON/OFF
    def show_main(self):
        self.clear()
        tk.Label(self.body, text="Dhaka Flix Server", fg=FG, bg=BG,
                 font=("Segoe UI",13,"bold")).pack(pady=(6,4))
        self.state = tk.Label(self.body, text="● OFF", fg="#ff6b6b", bg=BG,
                              font=("Segoe UI",26,"bold"))
        self.state.pack(pady=8)
        self.toggle = self.big_button("Turn ON", self.toggle_drive)
        self.info = tk.Label(self.body, text="Turn ON and the Z: drive\nappears in This PC.",
                             fg=MUTED, bg=BG, justify="center")
        self.info.pack(pady=6)
        self.bg = tk.BooleanVar(value=startup_get())
        tk.Checkbutton(self.body, text="Run in background at PC startup",
                       variable=self.bg, fg=FG, bg=BG, selectcolor="#123",
                       activebackground=BG, command=lambda: startup_set(self.bg.get())).pack(pady=10)
        self.big_button("📁  Open Drive", lambda: os.startfile(DRIVE + "\\"))

    def toggle_drive(self):
        if self.proc and self.proc.poll() is None: self.turn_off()
        else: self.turn_on()

    def turn_on(self):
        rclone = find_rclone()
        if not rclone: return
        self.proc = subprocess.Popen([rclone,"mount",":http:",DRIVE,
            "--http-url",SERVER_URL,"--volname","Dhaka Flix",
            "--vfs-cache-mode","full","--dir-cache-time","72h","--read-only"],
            creationflags=CREATE_NO_WINDOW)
        self.state.config(text="● ON", fg=ACCENT)
        self.toggle.config(text="Turn OFF")
        self.info.config(text="Z: drive is live in This PC.\nDouble-click a movie to play it.")

    def turn_off(self):
        if self.proc: self.proc.terminate(); self.proc = None
        self.state.config(text="● OFF", fg="#ff6b6b")
        self.toggle.config(text="Turn ON")
        self.info.config(text="Drive removed.")

if __name__ == "__main__":
    App().mainloop()
