import tkinter as tk
from tkinter import ttk, scrolledtext
import threading
import time
from datetime import datetime
from utils.logger import log_info

class RealTimeDashboard:
    def __init__(self, reporter):
        self.reporter = reporter
        self.root = None
        self.status_var = None
        self.log_area = None
        self.targets_tree = None
        self.alerts_area = None
        self.running = False

    def _setup_gui(self):
        self.root = tk.Tk()
        self.root.title("EPTool - Global Hacking Dashboard v1.0")
        self.root.geometry("1000x700")
        self.root.configure(bg="#1e1e1e")

        # Style Configuration
        style = ttk.Style()
        style.theme_use('clam')
        style.configure("Treeview", background="#2d2d2d", foreground="white", fieldbackground="#2d2d2d", borderwidth=0)
        style.map("Treeview", background=[('selected', '#3498db')])

        # Title
        title_label = tk.Label(self.root, text="🚀 EPTool MISSION CONTROL", font=("Helvetica", 24, "bold"), bg="#1e1e1e", fg="#00d2ff")
        title_label.pack(pady=10)

        # Status Bar
        self.status_var = tk.StringVar(value="Status: Ready")
        status_bar = tk.Label(self.root, textvariable=self.status_var, font=("Courier", 12), bg="#333", fg="#27ae60", anchor="w")
        status_bar.pack(fill="x", side="bottom")

        # Main Container
        main_frame = tk.Frame(self.root, bg="#1e1e1e")
        main_frame.pack(fill="both", expand=True, padx=20, pady=10)

        # Left Panel (Targets & Alerts)
        left_panel = tk.Frame(main_frame, bg="#1e1e1e")
        left_panel.pack(side="left", fill="both", expand=True)

        # Targets Table
        tk.Label(left_panel, text="ACTIVE TARGETS", font=("Helvetica", 14, "bold"), bg="#1e1e1e", fg="#fff").pack(anchor="w")
        self.targets_tree = ttk.Treeview(left_panel, columns=("Target", "Status", "Progress"), show="headings", height=8)
        self.targets_tree.heading("Target", text="Target")
        self.targets_tree.heading("Status", text="Status")
        self.targets_tree.heading("Progress", text="Progress")
        self.targets_tree.pack(fill="x", pady=5)

        # Alerts Window
        tk.Label(left_panel, text="CRITICAL ALERTS", font=("Helvetica", 14, "bold"), bg="#1e1e1e", fg="#e74c3c").pack(anchor="w", pady=(10, 0))
        self.alerts_area = scrolledtext.ScrolledText(left_panel, height=10, bg="#000", fg="#e74c3c", font=("Consolas", 10))
        self.alerts_area.pack(fill="both", expand=True, pady=5)

        # Right Panel (Live Logs)
        right_panel = tk.Frame(main_frame, bg="#1e1e1e")
        right_panel.pack(side="right", fill="both", expand=True, padx=(20, 0))

        tk.Label(right_panel, text="LIVE MISSION LOGS", font=("Helvetica", 14, "bold"), bg="#1e1e1e", fg="#27ae60").pack(anchor="w")
        self.log_area = scrolledtext.ScrolledText(right_panel, bg="#000", fg="#00ff00", font=("Consolas", 9))
        self.log_area.pack(fill="both", expand=True, pady=5)

        # Buttons
        btn_frame = tk.Frame(right_panel, bg="#1e1e1e")
        btn_frame.pack(fill="x", pady=10)
        ttk.Button(btn_frame, text="REFRESH DATA", command=self._update_loop).pack(side="left", padx=5)
        ttk.Button(btn_frame, text="STOP ALL ATTACKS", command=self.root.destroy).pack(side="right", padx=5)

    def _update_loop(self):
        if not self.running: return
        
        # Poll findings for updates
        findings = self.reporter.findings
        
        # Update Log Area
        self.log_area.delete(1.0, tk.END)
        for module, data in findings.items():
            self.log_area.insert(tk.END, f"[{datetime.now().strftime('%H:%M:%S')}] {module.upper()} updated\n")
            if module == 'captured_creds':
                for cred in (data if isinstance(data, list) else [data]):
                    self.alerts_area.insert(tk.END, f"🚨 CREDENTIALS STOLEN: {cred.get('username')} @ {cred.get('target')}\n")
                    self.alerts_area.see(tk.END)

        # Update Status
        self.status_var.set(f"Status: Monitoring Operation... {len(findings)} modules reporting.")
        
        if self.running:
            self.root.after(3000, self._update_loop)

    def start(self):
        self.running = True
        self._setup_gui()
        self._update_loop()
        log_info("Dashboard: GUI started.")
        self.root.mainloop()
        self.running = False
