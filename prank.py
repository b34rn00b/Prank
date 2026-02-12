import pyautogui
import tkinter as tk
import random
import webbrowser
import subprocess
import time
from time import sleep

# Increase volume and open the video
try:
    pyautogui.press('volumeup', presses=50)
    webbrowser.open('https://www.youtube.com/watch?v=tePuCpix6i0')
except Exception as e:
    print(f"Error initializing setup: {e}")

class FakeUpdate:
    def __init__(self, root):
        self.root = root
        self.root.title("System Update")
        self.root.configure(bg="black")

        self.root.attributes("-fullscreen", True)
        self.root.attributes("-topmost", True)

        self.root.bind("<Escape>", self.exit)
        self.root.bind("<Control-q>", self.exit)

        self.w = self.root.winfo_screenwidth()
        self.h = self.root.winfo_screenheight()

        self.title_lbl = tk.Label(
            root, text="Applying system updates…",
            fg="white", bg="black", font=("DejaVu Sans", 34, "bold")
        )
        self.title_lbl.pack(pady=(self.h//6, 20))

        self.sub_lbl = tk.Label(
            root,
            text="Do not turn off your computer.\nThis may take a while.",
            fg="#cfcfcf", bg="black", font=("DejaVu Sans", 18)
        )
        self.sub_lbl.pack(pady=(0, 40))

        self.bar_w = int(self.w * 0.55)
        self.bar_h = 24
        self.canvas = tk.Canvas(root, width=self.bar_w, height=self.bar_h,
                                bg="black", highlightthickness=0)
        self.canvas.pack()

        self.canvas.create_rectangle(2, 2, self.bar_w-2, self.bar_h-2,
                                     outline="#444", width=2)
        self.fill = self.canvas.create_rectangle(4, 4, 4, self.bar_h-4,
                                                 outline="", fill="#7CFC00")

        self.pct_lbl = tk.Label(
            root, text="0%",
            fg="white", bg="black", font=("DejaVu Sans", 20, "bold")
        )
        self.pct_lbl.pack(pady=(18, 0))

        self.log_lbl = tk.Label(
            root, text="Initializing update engine…",
            fg="#9aa0a6", bg="black", font=("DejaVu Sans Mono", 14)
        )
        self.log_lbl.pack(pady=(30, 0))

        self.logs = [
            "Checking package lists…", "Downloading updates…",
            "Verifying signatures…", "Unpacking packages…",
            "Configuring packages…", "Updating initramfs…",
            "Cleaning up…", "Finalizing…"
        ]

        self.progress = 0
        self.last_log_change = time.time()
        
        # We target ~120 seconds. 
        # Updating every 1000ms (1s) with an average step of 0.83% 
        # will get us to 100% in about 2 minutes.
        self.tick()

    def tick(self):
        if self.progress < 99:
            # Randomize steps to look more organic
            # Weighted to take roughly 120 ticks
            step = random.uniform(0.5, 1.2)
            self.progress = min(99, self.progress + step)
            
            # Update UI
            display_pct = int(self.progress)
            fill_to = 4 + int((self.bar_w - 8) * (self.progress / 100))
            self.canvas.coords(self.fill, 4, 4, fill_to, self.bar_h - 4)
            self.pct_lbl.config(text=f"{display_pct}%")

            # Change log lines randomly
            if time.time() - self.last_log_change > random.uniform(5, 12):
                self.log_lbl.config(text=random.choice(self.logs))
                self.last_log_change = time.time()

            # Repeat every 1 second (1000ms)
            self.root.after(1000, self.tick)
        else:
            # Reach 99%, hold for a few seconds for suspense, then restart
            self.log_lbl.config(text="Update complete. System rebooting…")
            self.root.after(5000, self.initiate_restart)

    def initiate_restart(self):
        try:
            subprocess.run(["sudo", "shutdown", "-r", "now"], check=True)
        except Exception as e:
            print(f"Restart failed: {e}")
            self.exit()

    def exit(self, _event=None):
        self.root.attributes("-fullscreen", False)
        self.root.destroy()

if __name__ == "__main__":
    root = tk.Tk()
    app = FakeUpdate(root)
    root.mainloop()