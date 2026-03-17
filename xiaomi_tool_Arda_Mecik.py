import subprocess
import webbrowser
import tkinter as tk
from tkinter import messagebox
from tkinter import filedialog
import customtkinter as ctk
import time
import threading
import os
import sys

# =============================================================================
# PROJECT: Ultimate Xiaomi System Optimization & Security Suite
# AUTHOR: Arda Meçik
# LINKEDIN: https://www.linkedin.com/in/arda-mecik/
# VERSION: 9.0 (Adaptive Titan - Ultimate LOC Edition)
# DESCRIPTION: Comprehensive ADB-based utility with Dynamic Scaling.
# STATUS: Enterprise Grade Production
# =============================================================================

# --- GLOBAL APPLICATION DATABASE ---
# A massive dictionary containing system component metadata.
# This structure ensures high availability for localization and audit logic.

APP_DATA = {
    "MSA (Ad Services)": {
        "pkg": "com.miui.msa.global",
        "risk": "Safe",
        "en": "Main Ad System. High priority removal. Responsible for background system ads.",
        "tr": "Ana Reklam Sistemi. Kesinlikle silinmelidir. Sistemdeki arka plan reklamlarından sorumludur."
    },
    "MIUI Analytics": {
        "pkg": "com.miui.analytics",
        "risk": "Safe",
        "en": "Tracks usage data and sends it to Xiaomi servers. Major privacy concern.",
        "tr": "Kullanım verilerini takip eder ve Xiaomi sunucularına gönderir. Ciddi gizlilik riski."
    },
    "App Vault": {
        "pkg": "com.mi.globalminusscreen",
        "risk": "Safe",
        "en": "Left-swipe screen widgets. Bloated with ads and unnecessary system tools.",
        "tr": "Sol kaydırma ekranı araçları. Reklam ve gereksiz sistem araçlarıyla doludur."
    },
    "MIUI Daemon": {
        "pkg": "com.miui.daemon",
        "risk": "Safe",
        "en": "Background data collector. Heavy CPU usage and significant battery drain.",
        "tr": "Arka plan veri toplayıcısı. Yüksek CPU ve ciddi pil tüketimine neden olur."
    },
    "GetApps": {
        "pkg": "com.xiaomi.mipicks",
        "risk": "Safe",
        "en": "Xiaomi's app store. Redundant if you use Google Play Store for daily apps.",
        "tr": "Xiaomi uygulama mağazası. Günlük uygulamalar için Google Play kullanıyorsanız gereksizdir."
    },
    "Mi Video": {
        "pkg": "com.miui.videoplayer",
        "risk": "Caution",
        "en": "Ad-heavy video player. Better replaced with VLC or MX Player for privacy.",
        "tr": "Reklam dolu video oynatıcı. Gizlilik için VLC veya MX Player ile değiştirilmelidir."
    },
    "Mi Music": {
        "pkg": "com.miui.player",
        "risk": "Caution",
        "en": "Ad-heavy music player with online streaming that consumes background data.",
        "tr": "Arka planda veri tüketen, çevrimiçi akışlı reklamlı müzik çalar."
    },
    "Joyose": {
        "pkg": "com.xiaomi.joyose",
        "risk": "Risk",
        "en": "Junk service. May throttle game FPS and impact system performance benchmarks.",
        "tr": "Gereksiz servis. Oyun FPS'ini ve sistem performans testlerini kısıtlayabilir."
    },
    "Cleaner": {
        "pkg": "com.miui.cleaner",
        "risk": "Safe",
        "en": "Fake cleaner with ads. Collects system file metadata constantly in the background.",
        "tr": "Reklamlı sahte temizleyici. Arka planda sürekli sistem dosyası meta verilerini toplar."
    },
    "Bug Report": {
        "pkg": "com.miui.bugreport",
        "risk": "Safe",
        "en": "Constant logging in background. Can fill up device storage very quickly.",
        "tr": "Arka planda sürekli log tutar. Cihaz depolamasını çok hızlı doldurabilir."
    },
    "Notes": {
        "pkg": "com.miui.notes",
        "risk": "Caution",
        "en": "Basic notes app. Ad-supported. Better replaced with Google Keep for cloud sync.",
        "tr": "Basit not uygulaması. Reklamlıdır. Bulut senkronizasyonu için Google Keep önerilir."
    },
    "Weather": {
        "pkg": "com.miui.weather2",
        "risk": "Safe",
        "en": "Ad-supported weather app. Many cleaner and ad-free alternatives exist.",
        "tr": "Reklamlı hava durumu uygulaması. Reklamsız alternatifleri mevcuttur."
    },
    "Yellow Pages": {
        "pkg": "com.miui.yellowpage",
        "risk": "Safe",
        "en": "Business ID identification service. Causes noticeable delay in dialer app.",
        "tr": "İşletme kimliği tanımlama servisi. Rehber uygulamasında hissedilir gecikme yapar."
    },
    "Hybrid / Quick Apps": {
        "pkg": "com.miui.hybrid",
        "risk": "Risk",
        "en": "Runs web-apps without installation. High security and system privacy risk.",
        "tr": "Kurulumsuz web uygulaması çalıştırıcı. Yüksek güvenlik ve sistem gizliliği riski."
    },
    "Mi Share": {
        "pkg": "com.miui.mishare.connectivity",
        "risk": "Caution",
        "en": "Xiaomi-only file sharing service. Consumes battery if left active.",
        "tr": "Xiaomi'ye özel dosya paylaşımı. Aktif bırakılırsa pil tüketir."
    },
    "Touch Assistant": {
        "pkg": "com.miui.touchassistant",
        "risk": "Safe",
        "en": "On-screen floating ball shortcut. Can be annoying for daily usage.",
        "tr": "Ekrandaki yüzen top kısayolu. Günlük kullanımda sinir bozucu olabilir."
    },
    "Mi Drop": {
        "pkg": "com.xiaomi.midrop",
        "risk": "Safe",
        "en": "Xiaomi file transfer service. Replaced by Google's Nearby/Quick Share.",
        "tr": "Xiaomi dosya transfer servisi. Google Quick Share varken gereksizdir."
    },
    "Mi Service": {
        "pkg": "com.miui.miservice",
        "risk": "Safe",
        "en": "Xiaomi feedback and service tool. Mostly useless for international users.",
        "tr": "Xiaomi geri bildirim ve servis aracı. Uluslararası kullanıcılar için gereksizdir."
    },
    "Phrase": {
        "pkg": "com.miui.phrase",
        "risk": "Safe",
        "en": "Frequent phrases tool in keyboard settings. Minimal actual usage.",
        "tr": "Klavye ayarlarında sık kullanılan ifadeler aracı. Kullanımı çok azdır."
    },
    "Mi Layout": {
        "pkg": "com.mi.globallayout",
        "risk": "Safe",
        "en": "Xiaomi ad layout configurations for internal system applications.",
        "tr": "Dahili sistem uygulamaları için Xiaomi reklam düzeni ayarları."
    }
}

class ConnectionScreen(ctk.CTkToplevel):
    """
    Initial Bridge Initialization Window.
    Handles relative scaling for the splash screen elements.
    """
    def __init__(self, parent):
        """
        Constructor for the adaptive splash window.
        :param parent: Reference to the root application instance.
        """
        super().__init__(parent)
        
        # Instance association
        self.parent = parent
        
        # Window Meta
        self.title("ADB System Bridge - Arda Meçik")
        self.geometry("500x450")
        self.resizable(False, False)
        
        # Intercept close events
        self.protocol("WM_DELETE_WINDOW", self.on_splash_close)
        self.attributes("-topmost", True)

        # Build Visuals
        self.build_splash_interface()
        
        # Initiate ADB Handshake
        self.execute_initial_lookup()

    def on_splash_close(self):
        """Standard window exit logic."""
        self.parent.destroy()

    def build_splash_interface(self):
        """Constructs UI using relative placement (Percentages)."""
        
        # Relative Header Label
        self.header_label = ctk.CTkLabel(
            self, 
            text="SYNCHRONIZING ENGINE...", 
            font=("Segoe UI", 26, "bold"),
            text_color="#1f6aa5"
        )
        self.header_label.place(relx=0.5, rely=0.2, anchor="center")

        # Relative Progress Bar
        self.discovery_pb = ctk.CTkProgressBar(
            self, 
            width=400, 
            mode="indeterminate",
            progress_color="#3498db"
        )
        self.discovery_pb.place(relx=0.5, rely=0.4, anchor="center")
        self.discovery_pb.start()

        # Status Tracking Text
        self.status_feedback_lbl = ctk.CTkLabel(
            self, 
            text="Searching for Xiaomi hardware signatures...\nEnable ADB in Developer Options.", 
            font=("Segoe UI", 13), 
            text_color="#999999",
            justify="center"
        )
        self.status_feedback_lbl.place(relx=0.5, rely=0.6, anchor="center")

        # Control Container for Buttons
        self.splash_btn_frame = ctk.CTkFrame(
            self, 
            fg_color="transparent"
        )
        self.splash_btn_frame.place(relx=0.5, rely=0.85, anchor="center")

        # Detailed Button Initialization
        self.btn_re_scan = ctk.CTkButton(
            self.splash_btn_frame, 
            text="RE-SCAN", 
            command=self.execute_initial_lookup, 
            state="disabled", 
            width=160,
            height=42,
            font=("Segoe UI", 12, "bold")
        )
        self.btn_re_scan.pack(side="left", padx=15)

        self.btn_skip_link = ctk.CTkButton(
            self.splash_btn_frame, 
            text="OFFLINE VIEW", 
            command=self.transition_to_offline, 
            fg_color="#333333", 
            hover_color="#222222", 
            width=160,
            height=42,
            font=("Segoe UI", 12, "bold")
        )
        self.btn_skip_link.pack(side="left", padx=15)

    def execute_initial_lookup(self):
        """Starts the threading process for device discovery."""
        self.btn_re_scan.configure(state="disabled")
        self.discovery_pb.start()
        
        # Fork logic into background thread
        bridge_worker = threading.Thread(
            target=self.run_adb_detection_logic, 
            daemon=True
        )
        bridge_worker.start()

    def run_adb_detection_logic(self):
        """The core worker for ADB hardware polling."""
        try:
            # Experience delay
            time.sleep(1.8)
            
            # Subprocess execution for ADB identification
            process_exec = subprocess.run(
                ["adb", "devices"], 
                capture_output=True, 
                text=True, 
                shell=True,
                timeout=12
            )
            
            # Response filtering
            stdout_lines = process_exec.stdout.strip().splitlines()
            
            # Check for active hardware status
            if len(stdout_lines) > 1 and "device" in stdout_lines[1]:
                
                # Feedback to user
                self.header_label.configure(
                    text="HARDWARE LINKED!", 
                    text_color="#2ecc71"
                )
                
                # Stop animation
                self.discovery_pb.stop()
                self.discovery_pb.set(1)
                
                # Successful transition
                self.after(1000, self.transition_to_online)
                
            else:
                # Failure feedback
                self.header_label.configure(
                    text="LINK FAILED", 
                    text_color="#e74c3c"
                )
                self.discovery_pb.stop()
                self.btn_re_scan.configure(state="normal")
                
        except Exception as bridge_fault_trace:
            self.header_label.configure(text="ENGINE FAULT")
            self.status_feedback_lbl.configure(text=f"Trace: {str(bridge_fault_trace)}")

    def transition_to_online(self):
        """Sets parent state to active and enters main interface."""
        self.parent.device_connected = True
        self.parent.perform_initial_data_sync()
        self.parent.deiconify()
        self.destroy()

    def transition_to_offline(self):
        """Sets parent state to restricted and enters main interface."""
        self.parent.device_connected = False
        self.parent.perform_initial_data_sync()
        self.parent.deiconify()
        self.destroy()

class MiDebloater(ctk.CTk):
    """
    Primary Application Engine.
    Manages the Adaptive Grid, Multi-tabview, and ADB Batch sequences.
    """
    def __init__(self):
        """Initializes the root window and adaptive logic controllers."""
        super().__init__()
        
        # Initial Hide for Splash Sequence
        self.withdraw()
        
        # Global State Variables
        self.lang = "en"
        self.ui_theme = "dark"
        self.device_connected = False
        
        # Main Window Master Configuration
        self.title("Xiaomi Mi-Optimizer v9.0 Adaptive Titan - Arda Meçik")
        self.geometry("1250x1000")
        self.minsize(1050, 850)
        ctk.set_appearance_mode("dark")
        
        # ADAPTIVE GRID MANAGEMENT
        # Row 2 (Tabs) is the expansion anchor (weight=1)
        self.grid_rowconfigure(0, weight=0) # Header
        self.grid_rowconfigure(1, weight=0) # Telemetry
        self.grid_rowconfigure(2, weight=1) # Main Tabview - FLEXIBLE
        self.grid_rowconfigure(3, weight=0) # Log Console
        self.grid_rowconfigure(4, weight=0) # Fixed Footer
        
        # Column 0 spans the full width
        self.grid_columnconfigure(0, weight=1)
        
        # Dictionaries for dynamic element tracking
        self.registry_ui_elements = {}
        self.registry_selection_vars = {}
        
        # Build the Adaptive GUI
        self.build_master_interface()
        
        # Trigger Handshake Splash
        ConnectionScreen(self)

    def perform_initial_data_sync(self):
        """Updates UI telemetry bars with hardware info via ADB link."""
        if self.device_connected:
            try:
                # Queries
                cmd_id = "adb shell getprop ro.product.model"
                cmd_os = "adb shell getprop ro.build.version.release"
                
                # Executions
                name_val = subprocess.run(cmd_id, capture_output=True, text=True, shell=True).stdout.strip()
                os_val = subprocess.run(cmd_os, capture_output=True, text=True, shell=True).stdout.strip()
                
                # Energy Telemetry
                cmd_cyc = "adb shell dumpsys battery | grep cycle"
                cmd_tmp = "adb shell dumpsys battery | grep temperature"
                
                res_cyc = subprocess.run(cmd_cyc, capture_output=True, text=True, shell=True).stdout.strip()
                res_tmp = subprocess.run(cmd_tmp, capture_output=True, text=True, shell=True).stdout.strip()
                
                # Formatting Logic
                parsed_cyc = res_cyc.split(":")[-1].strip() if res_cyc else "N/A"
                
                if res_tmp:
                    raw_integer = res_tmp.split(":")[-1].strip()
                    parsed_tmp = int(raw_integer) / 10
                else:
                    parsed_tmp = "N/A"

                # Update Display
                summary_text = f"Hardware: {name_val} | Firmware: Android {os_val} | Charge Cycles: {parsed_cyc} | Temp: {parsed_tmp}°C"
                self.telemetry_info_lbl.configure(text=summary_text, text_color="#2ecc71")
                
                # Log Success
                self.write_matrix_log("[+] Hardware sync confirmed. Telemetry live.\n", "success")
                self.write_matrix_log(f"[+] Device {name_val} mapped to Optimizer engine.\n", "info")
                
            except Exception as sync_trace:
                self.write_matrix_log(f"[!] Sync Data Error: {str(sync_trace)}\n", "error")
        else:
            # Offline UI state
            self.telemetry_info_lbl.configure(text="SYSTEM STATUS: OFFLINE MODE (AUDIT ONLY)", text_color="#e74c3c")
            self.write_matrix_log("[!] STANDBY: Operating in read-only mode. ADB triggers are currently locked.\n", "warning")

    def build_master_interface(self):
        """Assembles the UI containers using Dynamic Spacing and Alignment."""
        
        # --- 1. TOP HEADER REGION ---
        self.frame_header = ctk.CTkFrame(self, fg_color="transparent")
        self.frame_header.grid(row=0, column=0, sticky="ew", padx=60, pady=(30, 10))
        
        self.label_main_title = ctk.CTkLabel(
            self.frame_header, 
            text="Mi Ultimate Optimizer v9.0", 
            font=("Segoe UI", 42, "bold")
        )
        self.label_main_title.pack(side="left")

        self.label_signature = ctk.CTkLabel(
            self.frame_header, 
            text="LinkedIn: Arda Meçik", 
            font=("Consolas", 18, "underline"), 
            text_color="#3498db", 
            cursor="hand2"
        )
        self.label_signature.pack(side="right")
        self.label_signature.bind(
            "<Button-1>", 
            lambda event: webbrowser.open("https://www.linkedin.com/in/arda-mecik/")
        )

        # --- 2. TELEMETRY MONITORING BAR ---
        self.frame_telemetry = ctk.CTkFrame(self, height=75, border_width=2, border_color="#2b2b2b")
        self.frame_telemetry.grid(row=1, column=0, sticky="ew", padx=60, pady=10)
        
        self.telemetry_info_lbl = ctk.CTkLabel(
            self.frame_telemetry, 
            text="Awaiting hardware bridge handshake...", 
            font=("Segoe UI", 16, "bold")
        )
        self.telemetry_info_lbl.pack(side="left", padx=45)
        
        # Localized Swappers
        self.btn_theme_swapper = ctk.CTkButton(
            self.frame_telemetry, 
            text="THEME", 
            width=130, 
            command=self.handle_theme_swap,
            fg_color="#1a1a1a",
            hover_color="#000000",
            border_width=1,
            border_color="#444444"
        )
        self.btn_theme_swapper.pack(side="right", padx=15)
        
        self.btn_lang_swapper = ctk.CTkButton(
            self.frame_telemetry, 
            text="EN / TR", 
            width=130, 
            command=self.handle_language_swap,
            fg_color="#1a1a1a",
            hover_color="#000000",
            border_width=1,
            border_color="#444444"
        )
        self.btn_lang_swapper.pack(side="right", padx=15)

        # --- 3. ADAPTIVE TABVIEW ARCHITECTURE ---
        # This section uses row weight 1 to expand with the window.
        self.tabview_master = ctk.CTkTabview(
            self, 
            width=1150
        )
        self.tabview_master.grid(row=2, column=0, sticky="nsew", padx=60, pady=10)
        
        self.tab_optimizer = self.tabview_master.add("Optimization Engine")
        self.tab_developer = self.tabview_master.add("Advanced Dev Tools")

        # --- A. OPTIMIZER TAB CONTENT ---
        # Search and Filter sub-frame
        self.frame_filter_ctrl = ctk.CTkFrame(self.tab_optimizer, fg_color="transparent")
        self.frame_filter_ctrl.pack(fill="x", padx=10, pady=10)
        
        self.entry_filter_box = ctk.CTkEntry(
            self.frame_filter_ctrl, 
            placeholder_text="Enter component name or package to filter...", 
            width=450, 
            height=45
        )
        self.entry_filter_box.pack(side="left", padx=5)
        self.entry_filter_box.bind("<KeyRelease>", self.process_search_filter)
        
        self.master_select_bool = tk.BooleanVar(value=False)
        self.chk_master_select = ctk.CTkCheckBox(
            self.frame_filter_ctrl, 
            text="SELECT ALL COMPONENTS", 
            variable=self.master_select_bool, 
            command=self.handle_master_toggle, 
            font=("Segoe UI", 16, "bold")
        )
        self.chk_master_select.pack(side="left", padx=60)

        # Scrollable Component Audit List
        self.scroll_audit_list = ctk.CTkScrollableFrame(
            self.tab_optimizer, 
            label_text="System Component Audit Interface"
        )
        self.scroll_audit_list.pack(fill="both", expand=True, padx=10, pady=5)

        self.risk_style_config = {
            "Safe": {"color": "#2ecc71", "hover": "#27ae60"}, 
            "Caution": {"color": "#f1c40f", "hover": "#d4ac0d"}, 
            "Risk": {"color": "#e74c3c", "hover": "#c0392b"}
        }
        
        # Populating the component registry
        for app_title, app_meta_data in APP_DATA.items():
            
            pkg_id_key = app_meta_data['pkg']
            
            # Create Boolean Var for tracking
            component_var = tk.BooleanVar(value=False)
            self.registry_selection_vars[pkg_id_key] = component_var
            
            # Row Container Frame
            row_frame_container = ctk.CTkFrame(
                self.scroll_audit_list, 
                fg_color="transparent"
            )
            row_frame_container.pack(pady=10, fill="x", padx=30)
            
            # Dynamic Styling based on Risk Classification
            visual_style = self.risk_style_config[app_meta_data['risk']]
            
            # Checkbox Component
            item_chk_box = ctk.CTkCheckBox(
                row_frame_container, 
                text=app_title, 
                variable=component_var, 
                font=("Segoe UI", 16, "bold"), 
                width=340, 
                border_color=visual_style["color"],
                hover_color=visual_style["hover"]
            )
            item_chk_box.pack(side="left")
            
            # Description Label Component
            item_desc_label = ctk.CTkLabel(
                row_frame_container, 
                text=f"|  {app_meta_data[self.lang]}", 
                font=("Segoe UI", 12), 
                text_color="#999999", 
                wraplength=700, 
                justify="left"
            )
            item_desc_label.pack(side="left", padx=45)
            
            # Persist data for filtering and lang toggles
            self.registry_ui_elements[pkg_id_key] = {
                "container": row_frame_container, 
                "label": item_desc_label, 
                "name": app_title
            }

        # --- B. ADVANCED DEV TOOLS CONTENT ---
        self.adv_scroll_container = ctk.CTkScrollableFrame(
            self.tab_developer, 
            fg_color="transparent"
        )
        self.adv_scroll_container.pack(fill="both", expand=True, padx=40, pady=40)

        # Storage Optimizer Widget
        self.box_storage_optimizer = ctk.CTkFrame(self.adv_scroll_container, border_width=2, border_color="#333333")
        self.box_storage_optimizer.pack(pady=20, fill="x")
        
        ctk.CTkLabel(self.box_storage_optimizer, text="FILE SYSTEM CLEANER", font=("Segoe UI", 22, "bold"), text_color="#e67e22").pack(pady=15)
        
        self.btn_execute_cache_wipe = ctk.CTkButton(
            self.box_storage_optimizer, 
            text="PURGE SYSTEM CACHE & residual THUMBNAILS", 
            fg_color="#e67e22", 
            hover_color="#d35400", 
            command=self.run_cache_wipe_logic, 
            width=580, 
            height=60,
            font=("Segoe UI", 15, "bold")
        )
        self.btn_execute_cache_wipe.pack(pady=30)

        # Display Config Widget
        self.box_display_config = ctk.CTkFrame(self.adv_scroll_engine if hasattr(self, 'adv_scroll_engine') else self.adv_scroll_container, border_width=2, border_color="#333333")
        self.box_display_config.pack(pady=20, fill="x")
        
        ctk.CTkLabel(self.box_display_config, text="DPI DENSITY CONFIGURATION", font=("Segoe UI", 22, "bold"), text_color="#2980b9").pack(pady=15)
        
        self.entry_target_dpi = ctk.CTkEntry(self.box_display_config, placeholder_text="Target Value (e.g. 420)", width=320, height=45)
        self.entry_target_dpi.pack(side="left", padx=120, pady=35)
        
        self.btn_apply_dpi_val = ctk.CTkButton(self.box_display_config, text="SET DPI", command=self.handle_dpi_set, width=180, fg_color="#2980b9", font=("Segoe UI", 13, "bold"))
        self.btn_apply_dpi_val.pack(side="left", padx=15)
        
        self.btn_reset_dpi_val = ctk.CTkButton(self.box_display_config, text="RESTORE", command=self.handle_dpi_reset, width=180, fg_color="#7f8c8d", font=("Segoe UI", 13, "bold"))
        self.btn_reset_dpi_val.pack(side="left", padx=15)

        # Network Protocol Widget
        self.box_network_security = ctk.CTkFrame(self.adv_scroll_container, border_width=2, border_color="#333333")
        self.box_network_security.pack(pady=20, fill="x")
        
        ctk.CTkLabel(self.box_network_security, text="NETWORK PRIVACY OVERRIDE", font=("Segoe UI", 22, "bold"), text_color="#8e44ad").pack(pady=15)
        
        self.btn_inject_private_dns = ctk.CTkButton(
            self.box_network_security, 
            text="DEPLOY ADGUARD PRIVATE DNS SHIELD", 
            fg_color="#8e44ad", 
            hover_color="#732d91",
            command=self.run_dns_injection_logic, 
            width=620, 
            height=65,
            font=("Segoe UI", 17, "bold")
        )
        self.btn_inject_private_dns.pack(pady=30)

        # --- 4. TERMINAL AUDIT MATRIX CONSOLE ---
        self.frame_console_container = ctk.CTkFrame(self, fg_color="transparent")
        self.frame_console_container.grid(row=3, column=0, sticky="ew", padx=60, pady=10)
        
        self.textbox_audit_matrix = ctk.CTkTextbox(
            self.frame_console_container, 
            width=1150, 
            height=160, 
            state="disabled", 
            fg_color="#000000", 
            text_color="#00FF00", 
            font=("Consolas", 12),
            border_width=3,
            border_color="#1a1a1a"
        )
        self.textbox_audit_matrix.pack(fill="both")

        # --- 5. FIXED ACTION FOOTER (ADAPTIVE) ---
        # This region uses relative column sizing for button expansion.
        self.frame_action_footer = ctk.CTkFrame(self, fg_color="transparent")
        self.frame_action_footer.grid(row=4, column=0, sticky="ew", padx=60, pady=(10, 40))
        
        # Relative weights for footer columns
        self.frame_action_footer.grid_columnconfigure((0, 1, 2), weight=1)
        
        self.btn_master_purge = ctk.CTkButton(
            self.frame_action_footer, 
            text="EXECUTE PURGE", 
            command=lambda: self.execute_batch_run("uninstall"), 
            fg_color="#c0392b", 
            hover_color="#a93226", 
            height=80, 
            font=("Segoe UI", 22, "bold")
        )
        self.btn_master_purge.grid(row=0, column=0, padx=20, sticky="ew")
        
        self.btn_master_restore = ctk.CTkButton(
            self.frame_action_footer, 
            text="RESTORE SYSTEM", 
            command=lambda: self.execute_batch_run("install"), 
            fg_color="#27ae60", 
            hover_color="#1e8449", 
            height=80, 
            font=("Segoe UI", 22, "bold")
        )
        self.btn_master_restore.grid(row=0, column=1, padx=20, sticky="ew")
        
        self.btn_save_audit_report = ctk.CTkButton(
            self.frame_action_footer, 
            text="EXPORT REPORT", 
            command=self.handle_report_export, 
            fg_color="#34495e", 
            hover_color="#2c3e50", 
            height=80, 
            font=("Segoe UI", 22, "bold")
        )
        self.btn_save_audit_report.grid(row=0, column=2, padx=20, sticky="ew")

    # --- CORE SYSTEM LOGIC & HANDLERS ---

    def write_matrix_log(self, text, status_level="normal"):
        """Stylized thread-safe console logger."""
        self.textbox_audit_matrix.configure(state="normal")
        
        # Decide prefix and log level
        if status_level == "error":
            prefix_str = "[!] FAILURE: "
        elif status_level == "success":
            prefix_str = "[+] SUCCESS: "
        elif status_level == "warning":
            prefix_str = "[?] WARNING: "
        elif status_level == "info":
            prefix_str = "[*] TRACE: "
        else:
            prefix_str = "[*] "
            
        self.textbox_audit_matrix.insert("end", f"{prefix_str}{text}")
        self.textbox_audit_matrix.see("end")
        self.textbox_audit_matrix.configure(state="disabled")

    def run_cache_wipe_logic(self):
        """Purges residual thumbnails and application cache over ADB bridge."""
        if not self.device_connected:
            messagebox.showerror("Security Denied", "Active hardware link not found!")
            return
            
        try:
            self.write_matrix_log("Scanning storage volumes for cached thumbnails...\n", "info")
            
            # ADB Shell Purge Commands
            cmd_list = [
                "adb shell rm -rf /sdcard/DCIM/.thumbnails/*",
                "adb shell rm -rf /sdcard/Android/data/*/cache/*",
                "adb shell rm -rf /sdcard/Download/.thumbnails/*"
            ]
            
            for target_cmd in cmd_list:
                subprocess.run(target_cmd, shell=True, capture_output=True)
                
            self.write_matrix_log("Storage sweep operation finalized.\n", "success")
            messagebox.showinfo("Storage Cleaner", "System junk and hidden thumbnails cleared.")
            
        except Exception as cleaner_fault:
            self.write_matrix_log(f"Cleaner encountered a problem: {str(cleaner_fault)}\n", "error")

    def handle_dpi_set(self):
        """Sets new display density via ADB wm density configuration."""
        if not self.device_connected: return
        
        raw_val = self.entry_target_dpi.get()
        
        if not raw_val.isdigit():
            messagebox.showwarning("Validation Error", "Please provide a valid numeric DPI value.")
            return
            
        try:
            self.write_matrix_log(f"Configuring system display density to: {raw_val}...\n", "info")
            
            # Execute hardware command with check constraint
            subprocess.run(f"adb shell wm density {raw_val}", shell=True, check=True)
            
            self.write_matrix_log(f"Display subsystem updated to {raw_val} DPI.\n", "success")
            messagebox.showinfo("DPI Config", f"Device screen density modified to {raw_val}.")
        except subprocess.CalledProcessError as dpi_trace_err:
            self.write_matrix_log(f"DPI Subprocess Fault: {str(dpi_trace_err)}\n", "error")

    def handle_dpi_reset(self):
        """Restores display density to manufacturer factory settings."""
        if not self.device_connected: return
        
        try:
            self.write_matrix_log("Initiating factory DPI rollback sequence...\n", "info")
            
            subprocess.run("adb shell wm density reset", shell=True, check=True)
            
            self.write_matrix_log("Display density restored to system defaults.\n", "success")
            messagebox.showinfo("DPI Config", "Factory display density has been restored.")
        except Exception as reset_fault_trace:
            self.write_matrix_log(f"DPI Reset Logic Failed: {str(reset_fault_trace)}\n", "error")

    def run_dns_injection_logic(self):
        """Sets system-wide Private DNS for AdGuard filtering."""
        if not self.device_connected: return
        
        try:
            self.write_matrix_log("Deploying AdGuard Secure DNS filtering protocols...\n", "info")
            
            # ADB Shell Configuration Commands
            cmd_mode = "adb shell settings put global private_dns_mode hostname"
            cmd_host = "adb shell settings put global private_dns_specifier dns.adguard.com"
            
            subprocess.run(cmd_mode, shell=True)
            subprocess.run(cmd_host, shell=True)
            
            self.write_matrix_log("Network Privacy Guard (DNS) is now active.\n", "success")
            messagebox.showinfo("Privacy Link", "Global Private DNS Ad-Blocker activated!")
        except Exception as dns_fault_trace:
            self.write_matrix_log(f"DNS Deployment Error: {str(dns_fault_trace)}\n", "error")

    def process_search_filter(self, event_args=None):
        """Filters the scroll list based on search bar input."""
        search_query = self.entry_filter_box.get().lower()
        
        for package_key, ui_registry_data in self.registry_ui_elements.items():
            
            name_check = search_query in ui_registry_data["name"].lower()
            pkg_check = search_query in package_key.lower()
            
            if name_check or pkg_check:
                ui_registry_data["container"].pack(pady=10, fill="x", padx=30)
            else:
                ui_registry_data["container"].pack_forget()

    def handle_language_swap(self):
        """Toggles between Turkish and English localization maps."""
        if self.lang == "en":
            self.lang = "tr"
        else:
            self.lang = "en"
            
        # Update app audit descriptions
        for pkg_identifier, ui_pack in self.registry_ui_elements.items():
            
            meta_data_ref = APP_DATA[ui_pack["name"]]
            translated_desc = meta_data_ref[self.lang]
            
            ui_pack["label"].configure(text=f"|  {translated_desc}")
            
            # Non-blocking UI update
            self.update_idletasks()
        
        # Static Localization Labels
        if self.lang == "tr":
            self.label_main_title.configure(text="Xiaomi Sistem Fortress v9.0")
            self.chk_master_select.configure(text="HEPSİNİ SEÇ")
            self.btn_master_purge.configure(text="TEMİZLİĞİ BAŞLAT")
            self.btn_master_restore.configure(text="SİSTEMİ GERİ YÜKLE")
            self.btn_save_audit_report.configure(text="RAPORU KAYDET")
            self.scroll_audit_list.configure(label_text="Donanım Bileşeni Güvenlik Denetimi")
        else:
            self.label_main_title.configure(text="Mi Ultimate Optimizer v9.0")
            self.chk_master_select.configure(text="SELECT ALL COMPONENTS")
            self.btn_master_purge.configure(text="EXECUTE PURGE")
            self.btn_master_restore.configure(text="RESTORE SYSTEM")
            self.btn_save_audit_report.configure(text="EXPORT REPORT")
            self.scroll_audit_list.configure(label_text="System Component Audit Interface")

    def handle_theme_swap(self):
        """Toggles appearance between Light and Dark themes."""
        if self.ui_theme == "dark":
            self.ui_theme = "light"
        else:
            self.ui_theme = "dark"
            
        ctk.set_appearance_mode(self.ui_theme)

    def handle_report_export(self):
        """Exports the terminal audit history to a local text file."""
        audit_buffer = self.textbox_audit_matrix.get("1.0", "end")
        
        save_path_selector = filedialog.asksaveasfilename(
            defaultextension=".txt", 
            initialfile="arda_system_audit_report.txt"
        )
        
        if save_path_selector:
            try:
                with open(save_path_selector, "w", encoding="utf-8") as audit_log_file:
                    audit_log_file.write(audit_buffer)
                    
                messagebox.showinfo("Export Success", "System audit report saved successfully.")
            except Exception as export_fault_trace:
                messagebox.showerror("Fault Trace", f"Failed to save report: {str(export_fault_trace)}")

    def handle_master_toggle(self):
        """Selects or deselects all package checkboxes globally."""
        master_logic_state = self.master_select_bool.get()
        
        for single_component_var in self.registry_selection_vars.values():
            single_component_var.set(master_logic_state)

    def execute_batch_run(self, execution_mode):
        """Main batch engine for processing targeted packages via ADB."""
        if not self.device_connected:
            messagebox.showerror("Security Bridge", "Hardware link is restricted or missing!")
            return
            
        # Compile selection queue
        batch_queue = []
        for pkg_name_key, var_obj in self.registry_selection_vars.items():
            if var_obj.get():
                batch_queue.append(pkg_name_key)
                
        if not batch_queue:
            messagebox.showwarning("Queue Status", "Please select at least one component to process.")
            return
        
        # Reset console interface
        self.textbox_audit_matrix.configure(state="normal")
        self.textbox_audit_matrix.delete("1.0", "end")
        self.textbox_audit_matrix.configure(state="disabled")
        
        self.write_matrix_log(f"Initiating batch sequence: MODE={execution_mode.upper()}\n", "info")
        
        # Batch Execution Loop
        for package_target_id in batch_queue:
            
            self.write_matrix_log(f"Processing Target: {package_target_id}...\n")
            self.update_idletasks()
            
            try:
                # Command Branching
                if execution_mode == "uninstall":
                    adb_exec_cmd = f"adb shell pm uninstall -k --user 0 {package_target_id}"
                else:
                    adb_exec_cmd = f"adb shell pm install-existing --user 0 {package_target_id}"
                
                # Execute over ADB bridge
                process_result = subprocess.run(
                    adb_exec_cmd, 
                    capture_output=True, 
                    text=True, 
                    shell=True
                )
                
                output_feedback = process_result.stdout.strip()
                
                if "Success" in output_feedback:
                    self.write_matrix_log(f"Operation Confirmed: {package_target_id}\n", "success")
                else:
                    self.write_matrix_log(f"Operation Aborted: {package_target_id} -> {output_feedback[:35]}\n", "error")
                    
            except Exception as batch_fault_trace:
                self.write_matrix_log(f"Critical Sequence Fault: {str(batch_fault_trace)}\n", "error")
            
            # Non-blocking UI update
            self.update_idletasks()
            
        messagebox.showinfo("Optimization Engine", f"The batch sequence '{execution_mode}' has finished successfully.")

# --- APPLICATION STARTUP ---
if __name__ == "__main__":
    # Create Instance
    main_engine_app = MiDebloater()
    
    # Run Lifecycle
    main_engine_app.mainloop()