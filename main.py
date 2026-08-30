import tkinter as tk
from tkinter import ttk, filedialog, messagebox
import threading
import os
import subprocess
import yt_dlp
import re
import sys

TRANSLATIONS = {
    "EN": {
        "title": "VPN-Friendly YT Downloader",
        "url_lbl": "Video/Playlist URL:",
        "paste_btn": "Paste",
        "save_lbl": "Save Location:",
        "browse_btn": "Browse...",
        "open_folder_btn": "Open Folder",
        "format_lbl": "Format & Quality:",
        "qualities": ["Highest Quality", "1080p", "720p", "480p", "Audio (MP3)"],
        "sub_chk": "Download Subtitles (if available)",
        "queue_lbl": "Download Queue:",
        "add_btn": "Add to Queue",
        "resume_btn": "Start / Resume",
        "stop_btn": "Stop / Pause",
        "show_log_btn": "Show Logs",
        "log_start": "Checking link...",
        "log_folder": "Playlist folder created: ",
        "log_single": "Single video detected.",
        "log_finished": "Download finished successfully.",
        "log_stopped": "Download stopped (Paused).",
        "err_url": "Please enter a valid URL.",
        "err_dir": "Please select a save folder first.",
        "progress_playlist": "Video {0} of {1} | {2} | Speed: {3} | ETA: {4}",
        "progress_single": "Downloading | {0} | Speed: {1} | ETA: {2}",
        "progress_done": "Segment downloaded. Processing...",
        "status_idle": "Idle."
    },
    "FA": {
        "title": "دانلودر یوتیوب (سازگار با VPN)",
        "url_lbl": "آدرس پلی‌لیست یا ویدیو:",
        "paste_btn": "پیست (Paste)",
        "save_lbl": "محل ذخیره فایل‌ها:",
        "browse_btn": "انتخاب پوشه...",
        "open_folder_btn": "باز کردن پوشه",
        "format_lbl": "فرمت و کیفیت دانلود:",
        "qualities": ["بهترین کیفیت ممکن (Highest)", "کیفیت 1080p", "کیفیت 720p", "کیفیت 480p", "فقط صدا (Audio MP3)"],
        "sub_chk": "دانلود زیرنویس‌ها (در صورت وجود)",
        "queue_lbl": "صف دانلود:",
        "add_btn": "افزودن به صف",
        "resume_btn": "شروع / ادامه",
        "stop_btn": "توقف (Pause)",
        "show_log_btn": "نمایش لاگ‌ها",
        "log_start": "در حال بررسی لینک (پلی‌لیست یا تک ویدیو)...",
        "log_folder": "پوشه جدید برای پلی‌لیست ساخته شد: ",
        "log_single": "ویدیو تکی تشخیص داده شد.",
        "log_finished": "دانلود با موفقیت به پایان رسید.",
        "log_stopped": "دانلود متوقف شد.",
        "err_url": "لطفاً یک آدرس معتبر وارد کنید.",
        "err_dir": "لطفاً ابتدا پوشه ذخیره را انتخاب کنید.",
        "progress_playlist": "ویدیوی {0} از {1} | {2} | سرعت: {3} | باقیمانده: {4}",
        "progress_single": "در حال دانلود | {0} | سرعت: {1} | باقیمانده: {2}",
        "progress_done": "دانلود فایل تمام شد. در حال پردازش...",
        "status_idle": "آماده."
    },
    "FR": {
        "title": "Téléchargeur YT (Compatible VPN)",
        "url_lbl": "URL de la vidéo/playlist:",
        "paste_btn": "Coller",
        "save_lbl": "Emplacement de sauvegarde:",
        "browse_btn": "Parcourir...",
        "open_folder_btn": "Ouvrir dossier",
        "format_lbl": "Format et Qualité:",
        "qualities": ["Meilleure Qualité", "1080p", "720p", "480p", "Audio (MP3)"],
        "sub_chk": "Télécharger les sous-titres",
        "queue_lbl": "File d'attente:",
        "add_btn": "Ajouter",
        "resume_btn": "Démarrer",
        "stop_btn": "Pause/Arrêter",
        "show_log_btn": "Voir le journal",
        "log_start": "Vérification du lien...",
        "log_folder": "Dossier créé: ",
        "log_single": "Vidéo unique détectée.",
        "log_finished": "Téléchargement terminé.",
        "log_stopped": "Téléchargement arrêté.",
        "err_url": "URL invalide.",
        "err_dir": "Sélectionnez un dossier.",
        "progress_playlist": "Vidéo {0} sur {1} | {2} | Vitesse: {3} | Temps: {4}",
        "progress_single": "Téléchargement | {0} | Vitesse: {1} | Temps: {2}",
        "progress_done": "Segment téléchargé. Traitement...",
        "status_idle": "Inactif."
    },
    "ES": {
        "title": "Descargador YT (Compatible VPN)",
        "url_lbl": "URL de video/playlist:",
        "paste_btn": "Pegar",
        "save_lbl": "Guardar en:",
        "browse_btn": "Buscar...",
        "open_folder_btn": "Abrir carpeta",
        "format_lbl": "Formato y Calidad:",
        "qualities": ["Mejor Calidad", "1080p", "720p", "480p", "Audio (MP3)"],
        "sub_chk": "Descargar subtítulos",
        "queue_lbl": "Cola de descargas:",
        "add_btn": "Añadir a la cola",
        "resume_btn": "Iniciar",
        "stop_btn": "Pausar/Detener",
        "show_log_btn": "Ver registro",
        "log_start": "Comprobando enlace...",
        "log_folder": "Carpeta creada: ",
        "log_single": "Video único detectado.",
        "log_finished": "Descarga finalizada.",
        "log_stopped": "Descarga detenida.",
        "err_url": "URL no válida.",
        "err_dir": "Seleccione una carpeta.",
        "progress_playlist": "Video {0} de {1} | {2} | Vel: {3} | ETA: {4}",
        "progress_single": "Descargando | {0} | Vel: {1} | ETA: {2}",
        "progress_done": "Segmento descargado. Procesando...",
        "status_idle": "Inactivo."
    },
    "DE": {
        "title": "YT Downloader (VPN-freundlich)",
        "url_lbl": "Video/Playlist URL:",
        "paste_btn": "Einfügen",
        "save_lbl": "Speicherort:",
        "browse_btn": "Durchsuchen...",
        "open_folder_btn": "Ordner öffnen",
        "format_lbl": "Format & Qualität:",
        "qualities": ["Beste Qualität", "1080p", "720p", "480p", "Audio (MP3)"],
        "sub_chk": "Untertitel herunterladen",
        "queue_lbl": "Warteschlange:",
        "add_btn": "Hinzufügen",
        "resume_btn": "Starten",
        "stop_btn": "Pause/Stopp",
        "show_log_btn": "Protokoll anzeigen",
        "log_start": "Link wird überprüft...",
        "log_folder": "Ordner erstellt: ",
        "log_single": "Einzelnes Video erkannt.",
        "log_finished": "Erfolgreich abgeschlossen.",
        "log_stopped": "Download angehalten.",
        "err_url": "Ungültige URL.",
        "err_dir": "Bitte Ordner wählen.",
        "progress_playlist": "Video {0} von {1} | {2} | Tempo: {3} | Restzeit: {4}",
        "progress_single": "Wird geladen | {0} | Tempo: {1} | Restzeit: {2}",
        "progress_done": "Segment geladen. Verarbeitung...",
        "status_idle": "Bereit."
    },
    "RU": {
        "title": "Загрузчик YT (VPN-Friendly)",
        "url_lbl": "URL видео/плейлиста:",
        "paste_btn": "Вставить",
        "save_lbl": "Место сохранения:",
        "browse_btn": "Обзор...",
        "open_folder_btn": "Открыть папку",
        "format_lbl": "Формат и качество:",
        "qualities": ["Лучшее качество", "1080p", "720p", "480p", "Аудио (MP3)"],
        "sub_chk": "Скачать субтитры",
        "queue_lbl": "Очередь:",
        "add_btn": "Добавить",
        "resume_btn": "Старт",
        "stop_btn": "Пауза/Стоп",
        "show_log_btn": "Показать лог",
        "log_start": "Проверка ссылки...",
        "log_folder": "Папка создана: ",
        "log_single": "Обнаружено одно видео.",
        "log_finished": "Загрузка завершена.",
        "log_stopped": "Загрузка остановлена.",
        "err_url": "Неверный URL.",
        "err_dir": "Выберите папку.",
        "progress_playlist": "Видео {0} из {1} | {2} | Скорость: {3} | Ост: {4}",
        "progress_single": "Загрузка | {0} | Скорость: {1} | Ост: {2}",
        "progress_done": "Сегмент загружен. Обработка...",
        "status_idle": "Ожидание."
    },
    "ZH": {
        "title": "YT 下载器 (VPN 友好)",
        "url_lbl": "视频/播放列表 URL:",
        "paste_btn": "粘贴",
        "save_lbl": "保存位置:",
        "browse_btn": "浏览...",
        "open_folder_btn": "打开文件夹",
        "format_lbl": "格式和质量:",
        "qualities": ["最高质量", "1080p", "720p", "480p", "音频 (MP3)"],
        "sub_chk": "下载字幕",
        "queue_lbl": "下载队列:",
        "add_btn": "加入队列",
        "resume_btn": "开始 / 恢复",
        "stop_btn": "暂停/停止",
        "show_log_btn": "显示日志",
        "log_start": "正在检查链接...",
        "log_folder": "已创建文件夹: ",
        "log_single": "检测到单个视频。",
        "log_finished": "下载成功完成。",
        "log_stopped": "下载已暂停。",
        "err_url": "URL无效。",
        "err_dir": "请选择保存文件夹。",
        "progress_playlist": "视频 {0} / {1} | {2} | 速度: {3} | 剩余: {4}",
        "progress_single": "下载中 | {0} | 速度: {1} | 剩余: {2}",
        "progress_done": "片段下载完成。处理中...",
        "status_idle": "空闲。"
    }
}

class YtDownloaderApp:
    def __init__(self, root):
        self.root = root
        self.lang = "EN"
        self.queue = []
        self.is_running = False
        self.stop_flag = False
        self.logs = []
        
        # Apply modern theme
        style = ttk.Style()
        if 'clam' in style.theme_names():
            style.theme_use('clam')
            
        self.root.title(TRANSLATIONS[self.lang]["title"])
        self.root.geometry("680x560")
        
        self.create_auto_shortcut()
        self.setup_ui()
        self.apply_language()

    def create_auto_shortcut(self):
        try:
            exe_path = sys.executable
            if not exe_path.lower().endswith("python.exe") and not exe_path.lower().endswith("pythonw.exe"):
                shortcut_path = os.path.join(os.environ["APPDATA"], r"Microsoft\Windows\Start Menu\Programs\YouTube Playlist Downloader.lnk")
                if not os.path.exists(shortcut_path):
                    cmd = f'$s=(New-Object -COM WScript.Shell).CreateShortcut("{shortcut_path}"); $s.TargetPath="{exe_path}"; $s.Save()'
                    subprocess.run(["powershell", "-Command", cmd], creationflags=subprocess.CREATE_NO_WINDOW)
        except Exception:
            pass

    def t(self, key):
        return TRANSLATIONS[self.lang][key]

    def setup_ui(self):
        main_frame = tk.Frame(self.root, padx=20, pady=15)
        main_frame.pack(fill=tk.BOTH, expand=True)
        
        # Header - Lang selector
        top_frame = tk.Frame(main_frame)
        top_frame.pack(fill=tk.X, pady=(0, 20))
        
        tk.Label(top_frame, text="🌍", font=('Segoe UI Emoji', 12)).pack(side=tk.LEFT)
        self.lang_var = tk.StringVar(value="EN")
        lang_cb = ttk.Combobox(top_frame, textvariable=self.lang_var, values=list(TRANSLATIONS.keys()), state="readonly", width=5)
        lang_cb.pack(side=tk.LEFT, padx=5)
        lang_cb.bind("<<ComboboxSelected>>", self.change_lang)
        
        self.show_log_btn = ttk.Button(top_frame, command=self.open_log_window)
        self.show_log_btn.pack(side=tk.RIGHT)
        
        # URL Section
        self.url_lbl = ttk.Label(main_frame, font=('Tahoma', 10, 'bold'))
        self.url_lbl.pack(anchor=tk.W, pady=(0, 5))
        
        url_frame = tk.Frame(main_frame)
        url_frame.pack(fill=tk.X, pady=(0, 15))
        
        self.url_var = tk.StringVar()
        self.url_entry = ttk.Entry(url_frame, textvariable=self.url_var, font=('Arial', 11))
        self.url_entry.pack(side=tk.LEFT, fill=tk.X, expand=True, ipady=3)
        
        # Fix Ctrl+A
        def select_all(event):
            self.url_entry.select_range(0, 'end')
            self.url_entry.icursor('end')
            return 'break'
        self.url_entry.bind('<Control-a>', select_all)
        self.url_entry.bind('<Control-A>', select_all)

        self.paste_btn = ttk.Button(url_frame, command=self.paste_url, width=12)
        self.paste_btn.pack(side=tk.RIGHT, padx=(10, 0))
        
        # Save Dir Section
        self.save_lbl = ttk.Label(main_frame, font=('Tahoma', 10, 'bold'))
        self.save_lbl.pack(anchor=tk.W, pady=(0, 5))
        
        dir_frame = tk.Frame(main_frame)
        dir_frame.pack(fill=tk.X, pady=(0, 15))
        
        self.save_dir_var = tk.StringVar()
        self.save_dir_var.set(os.path.join(os.path.expanduser('~'), 'Downloads'))
        ttk.Entry(dir_frame, textvariable=self.save_dir_var, state="readonly", font=('Arial', 10)).pack(side=tk.LEFT, fill=tk.X, expand=True, ipady=3)
        
        self.browse_btn = ttk.Button(dir_frame, command=self.browse_dir, width=10)
        self.browse_btn.pack(side=tk.RIGHT, padx=(10, 0))
        
        self.open_folder_btn = ttk.Button(dir_frame, command=self.open_folder, width=12)
        self.open_folder_btn.pack(side=tk.RIGHT, padx=(10, 0))

        # Format & Subs Section
        self.format_lbl = ttk.Label(main_frame, font=('Tahoma', 10, 'bold'))
        self.format_lbl.pack(anchor=tk.W, pady=(0, 5))
        
        self.format_var = tk.StringVar()
        self.format_cb = ttk.Combobox(main_frame, textvariable=self.format_var, state="readonly", font=('Tahoma', 10))
        self.format_cb.pack(fill=tk.X, pady=(0, 10))
        
        self.sub_var = tk.BooleanVar(value=False)
        self.sub_chk = ttk.Checkbutton(main_frame, variable=self.sub_var)
        self.sub_chk.pack(anchor=tk.W, pady=(0, 20))
        
        # Queue Section
        self.queue_lbl = ttk.Label(main_frame, font=('Tahoma', 10, 'bold'))
        self.queue_lbl.pack(anchor=tk.W, pady=(0, 5))
        
        self.listbox = tk.Listbox(main_frame, height=4, font=('Arial', 10), relief=tk.FLAT, borderwidth=1, highlightthickness=1, highlightbackground="#ccc")
        self.listbox.pack(fill=tk.X, pady=(0, 15))
        
        # Progress Section
        self.progress_lbl = ttk.Label(main_frame, font=('Tahoma', 9), foreground="#555")
        self.progress_lbl.pack(anchor=tk.W, pady=(0, 5))
        
        self.progress_bar = ttk.Progressbar(main_frame, orient='horizontal', mode='determinate')
        self.progress_bar.pack(fill=tk.X, pady=(0, 20))
        
        # Controls Section
        ctrl_frame = tk.Frame(main_frame)
        ctrl_frame.pack(fill=tk.X)
        
        # Using a custom style for bigger, colored buttons in ttk
        style = ttk.Style()
        style.configure('Add.TButton', font=('Tahoma', 10, 'bold'), padding=8)
        style.configure('Resume.TButton', font=('Tahoma', 10, 'bold'), padding=8)
        style.configure('Stop.TButton', font=('Tahoma', 10, 'bold'), padding=8)

        self.add_btn = ttk.Button(ctrl_frame, command=self.add_to_queue, style='Add.TButton')
        self.add_btn.pack(side=tk.LEFT, fill=tk.X, expand=True, padx=(0,5))
        
        self.resume_btn = ttk.Button(ctrl_frame, command=self.resume_queue, style='Resume.TButton')
        self.resume_btn.pack(side=tk.LEFT, fill=tk.X, expand=True, padx=(5,5))
        
        self.stop_btn = ttk.Button(ctrl_frame, command=self.stop_download, style='Stop.TButton')
        self.stop_btn.pack(side=tk.RIGHT, fill=tk.X, expand=True, padx=(5,0))

    def change_lang(self, event=None):
        self.lang = self.lang_var.get()
        self.apply_language()

    def apply_language(self):
        self.root.title(self.t("title"))
        self.url_lbl.config(text=self.t("url_lbl"))
        self.paste_btn.config(text=self.t("paste_btn"))
        self.save_lbl.config(text=self.t("save_lbl"))
        self.browse_btn.config(text=self.t("browse_btn"))
        self.open_folder_btn.config(text=self.t("open_folder_btn"))
        self.format_lbl.config(text=self.t("format_lbl"))
        self.sub_chk.config(text=self.t("sub_chk"))
        self.queue_lbl.config(text=self.t("queue_lbl"))
        self.add_btn.config(text=self.t("add_btn"))
        self.resume_btn.config(text=self.t("resume_btn"))
        self.stop_btn.config(text=self.t("stop_btn"))
        self.show_log_btn.config(text=self.t("show_log_btn"))
        
        if not self.is_running:
            self.progress_lbl.config(text=self.t("status_idle"))
        
        idx = 0
        if self.format_cb['values']:
            try:
                idx = self.format_cb.current()
            except:
                pass
        self.format_cb['values'] = self.t("qualities")
        self.format_cb.current(idx if idx >= 0 else 0)

    def paste_url(self):
        try:
            self.url_var.set(self.root.clipboard_get())
        except tk.TclError:
            pass

    def browse_dir(self):
        dir_path = filedialog.askdirectory()
        if dir_path:
            self.save_dir_var.set(dir_path)
            
    def open_folder(self):
        path = self.save_dir_var.get()
        if os.path.exists(path):
            os.startfile(path)

    def open_log_window(self):
        if not hasattr(self, 'log_win') or not self.log_win.winfo_exists():
            self.log_win = tk.Toplevel(self.root)
            self.log_win.title(self.t("show_log_btn"))
            self.log_win.geometry("600x400")
            
            # Text Widget
            self.log_text_widget = tk.Text(self.log_win, font=('Consolas', 9), bg="#1e1e1e", fg="#cccccc", state=tk.NORMAL)
            self.log_text_widget.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
            
            # Copy Button
            copy_btn = ttk.Button(self.log_win, text="Copy All", command=self.copy_all_logs)
            copy_btn.pack(pady=(0, 10))
            
            self.log_text_widget.insert(tk.END, "\n".join(self.logs))
            self.log_text_widget.see(tk.END)
        else:
            self.log_win.lift()

    def copy_all_logs(self):
        try:
            self.root.clipboard_clear()
            self.root.clipboard_append(self.log_text_widget.get("1.0", tk.END))
            messagebox.showinfo("Copied", "Log copied to clipboard!")
        except Exception:
            pass

    def log_message(self, msg, display_in_ui=False):
        if "No supported JavaScript runtime" in msg:
            return
            
        self.logs.append(msg)
        
        # Keep log size manageable
        if len(self.logs) > 1000:
            self.logs = self.logs[-1000:]
            
        if hasattr(self, 'log_win') and self.log_win.winfo_exists():
            self.log_text_widget.insert(tk.END, msg + "\n")
            self.log_text_widget.see(tk.END)
            
        if display_in_ui:
            self.progress_lbl.config(text=msg)
            
        self.root.update_idletasks()

    class MyLogger:
        def __init__(self, log_callback):
            self.log_callback = log_callback
        def debug(self, msg): self.log_callback(msg)
        def info(self, msg): self.log_callback(msg)
        def warning(self, msg): self.log_callback(f"Warning: {msg}")
        def error(self, msg): self.log_callback(f"Error: {msg}")

    def add_to_queue(self):
        url = self.url_var.get().strip()
        if not url:
            messagebox.showwarning("Error", self.t("err_url"))
            return
            
        if not self.save_dir_var.get():
            messagebox.showwarning("Error", self.t("err_dir"))
            return

        if url in self.queue:
            return
            
        self.queue.append(url)
        self.listbox.insert(tk.END, url)
        self.url_var.set("")
        
        if not self.is_running:
            self.start_next()

    def resume_queue(self):
        if not self.is_running and self.queue:
            self.start_next()

    def stop_download(self):
        self.stop_flag = True
        self.log_message(self.t("log_stopped"), display_in_ui=True)
        self.progress_bar['value'] = 0

    def start_next(self):
        if not self.queue or self.stop_flag:
            self.is_running = False
            self.stop_flag = False
            self.progress_lbl.config(text=self.t("status_idle"))
            self.progress_bar['value'] = 0
            return
            
        self.is_running = True
        self.stop_flag = False
        self.progress_bar['value'] = 0
        
        url = self.queue[0]
        # Highlight running item
        for i in range(self.listbox.size()):
            self.listbox.itemconfig(i, bg='white')
        self.listbox.itemconfig(0, bg='#e3f2fd')
        
        t = threading.Thread(target=self.download_task, args=(url,), daemon=True)
        t.start()
        
    def my_hook(self, d):
        if self.stop_flag:
            raise KeyboardInterrupt()
            
        if d['status'] == 'downloading':
            total = d.get('total_bytes') or d.get('total_bytes_estimate', 0)
            downloaded = d.get('downloaded_bytes', 0)
            
            p_idx = d.get('playlist_index')
            p_cnt = d.get('playlist_count')
            
            speed = d.get('_speed_str', 'N/A')
            eta = d.get('_eta_str', 'N/A')
            percent = d.get('_percent_str', '0%').strip()
            
            # Clean ansi escape codes from yt-dlp output
            ansi_escape = re.compile(r'\x1B(?:[@-Z\\-_]|\[[0-?]*[ -/]*[@-~])')
            speed = ansi_escape.sub('', speed).strip()
            eta = ansi_escape.sub('', eta).strip()
            percent = ansi_escape.sub('', percent).strip()
            
            if total > 0:
                prog = (downloaded / total) * 100
                self.progress_bar['value'] = prog
                
            if p_idx and p_cnt:
                msg = self.t("progress_playlist").format(p_idx, p_cnt, percent, speed, eta)
            else:
                msg = self.t("progress_single").format(percent, speed, eta)
                
            self.progress_lbl.config(text=msg)
            self.root.update_idletasks()
            
        elif d['status'] == 'finished':
            self.progress_bar['value'] = 100
            self.progress_lbl.config(text=self.t("progress_done"))
            self.root.update_idletasks()

    def download_task(self, url):
        base_save_path = self.save_dir_var.get()
        idx = self.format_cb.current()
        
        is_audio = (idx == 4)
        quality_map = [None, "1080", "720", "480", None]
        q_val = quality_map[idx]
        
        self.log_message(self.t("log_start"), display_in_ui=True)
        
        try:
            with yt_dlp.YoutubeDL({'quiet': True, 'no_warnings': True}) as ydl:
                info = ydl.extract_info(url, download=False, process=False)
            
            if 'entries' in info or info.get('_type') == 'playlist':
                playlist_title = info.get('title', 'YouTube Playlist')
                if not playlist_title or playlist_title == 'NA':
                    playlist_title = 'YouTube Playlist'
                
                playlist_title = re.sub(r'[\\/*?:"<>|]', "", playlist_title).strip()
                save_path = os.path.join(base_save_path, playlist_title)
                os.makedirs(save_path, exist_ok=True)
                outtmpl = os.path.join(save_path, '%(playlist_index)s - %(title)s.%(ext)s')
                self.log_message(self.t("log_folder") + playlist_title)
            else:
                save_path = base_save_path
                outtmpl = os.path.join(save_path, '%(title)s.%(ext)s')
                self.log_message(self.t("log_single"))
        except Exception:
            save_path = base_save_path
            outtmpl = os.path.join(save_path, '%(playlist_title|Uncategorized)s', '%(playlist_index|)s%(playlist_index& - |)s%(title)s.%(ext)s')

        ydl_opts = {
            'outtmpl': outtmpl,
            'download_archive': os.path.join(save_path, 'download_history.txt'),
            'continuedl': True,
            'ignoreerrors': "only_download",
            'retries': 5,
            'fragment_retries': 5,
            'progress_hooks': [self.my_hook],
            'logger': self.MyLogger(self.log_message),
            'sleep_interval_requests': 1,
            'sleep_interval_subtitles': 2,
        }

        if is_audio:
            ydl_opts['format'] = 'bestaudio/best'
            ydl_opts['postprocessors'] = [{
                'key': 'FFmpegExtractAudio',
                'preferredcodec': 'mp3',
                'preferredquality': '192',
            }]
        elif q_val:
            ydl_opts['format'] = f'bestvideo[height<={q_val}][ext=mp4]+bestaudio[ext=m4a]/best[height<={q_val}][ext=mp4]/best'
        else:
            ydl_opts['format'] = 'bestvideo[ext=mp4]+bestaudio[ext=m4a]/best[ext=mp4]/best'

        if self.sub_var.get():
            ydl_opts['writesubtitles'] = True
            ydl_opts['writeautomaticsub'] = True
            
            lang_to_sub = {
                "EN": ["en"],
                "FA": ["en", "fa"],
                "FR": ["en", "fr"],
                "ES": ["en", "es"],
                "DE": ["en", "de"],
                "RU": ["en", "ru"],
                "ZH": ["en", "zh", "zh-Hans", "zh-Hant"]
            }
            ydl_opts['subtitleslangs'] = lang_to_sub.get(self.lang, ["en"])
            
            if 'postprocessors' not in ydl_opts:
                ydl_opts['postprocessors'] = []
            
            ydl_opts['postprocessors'].append({
                'key': 'FFmpegSubtitlesConvertor',
                'format': 'srt',
            })

        try:
            with yt_dlp.YoutubeDL(ydl_opts) as ydl:
                ydl.download([url])
            
            if not self.stop_flag:
                self.log_message(self.t("log_finished"), display_in_ui=True)
                
        except KeyboardInterrupt:
            self.log_message(self.t("log_stopped"), display_in_ui=True)
        except Exception as e:
            self.log_message(f"Error: {e}", display_in_ui=True)
                
        if not self.stop_flag:
            self.root.after(0, self.pop_queue)
        self.root.after(0, self.start_next)

    def pop_queue(self):
        if self.queue:
            self.queue.pop(0)
            self.listbox.delete(0)

if __name__ == "__main__":
    root = tk.Tk()
    app = YtDownloaderApp(root)
    root.mainloop()
