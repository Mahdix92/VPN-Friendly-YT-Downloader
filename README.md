# 🚀 VPN-Friendly YouTube & Playlist Downloader (yt-dlp GUI)

[🇬🇧 English](README.md) | [🇮🇷 فارسی](README-fa.md) | [🇪🇸 Español](README-es.md) | [🇫🇷 Français](README-fr.md) | [🇩🇪 Deutsch](README-de.md) | [🇷🇺 Русский](README-ru.md) | [🇨🇳 中文](README-zh.md)

[![Release](https://img.shields.io/github/v/release/Mahdix92/VPN-Friendly-YT-Downloader?color=blue&style=for-the-badge)](https://github.com/Mahdix92/VPN-Friendly-YT-Downloader/releases)
[![Python](https://img.shields.io/badge/Python-3.11-yellow?style=for-the-badge&logo=python)](https://python.org)
[![OS](https://img.shields.io/badge/OS-Windows-informational?style=for-the-badge&logo=windows)](https://microsoft.com)

A fast, lightweight, and **VPN-optimized graphical interface (GUI)** for `yt-dlp`. Designed specifically for users with unstable internet connections or those relying on split-tunneling VPNs. 

It effortlessly handles large YouTube playlists, auto-extracts MP3s, and smartly fetches subtitles based on your selected UI language.

## 🌟 Key Features for SEO & Usability
- **VPN Split-Tunneling Ready**: Comes as a standalone `.exe`. Simply route `YouTubePlaylistDownloader.exe` through your VPN (e.g., VyprVPN, ExpressVPN) and leave the rest of your PC's traffic untouched.
- **Smart Resume (Anti-Hang)**: Did your connection drop at 99%? Just hit *Start / Resume*. It picks up exactly where it left off without re-downloading.
- **Playlist Folder Automation**: Automatically fetches playlist metadata, sanitizes the name, and creates a dedicated folder for your videos.
- **Intelligent Subtitles**: Automatically matches subtitle downloads to your chosen UI language (e.g., UI in Spanish -> downloads English + Spanish `.srt`).
- **7 Languages Built-in**: English, Persian (Farsi), French, Spanish, German, Russian, and Chinese.

## 📥 Download & Installation
1. Go to the [Releases page](https://github.com/Mahdix92/VPN-Friendly-YT-Downloader/releases).
2. Download `YouTubePlaylistDownloader.exe`.
3. Run the executable. No Python installation required!

*(Note: The first time you run it, it automatically creates a shortcut in your Windows Start Menu so you can easily target it with your VPN client).*

## 💻 Tech Stack
- **Backend**: `yt-dlp` (The most powerful YouTube extractor available)
- **Frontend**: Python `Tkinter` (ttk Clam theme)
- **Audio Processing**: `FFmpeg` (Bundled automatically during build)

## 🛠️ Build from Source
If you prefer to compile it yourself:
```cmd
git clone https://github.com/Mahdix92/VPN-Friendly-YT-Downloader.git
cd VPN-Friendly-YT-Downloader
build_exe.bat
```

## 🐛 Feedback & Issues
If you encounter any bugs, have feature requests, or need help, please [open an issue](https://github.com/Mahdix92/VPN-Friendly-YT-Downloader/issues). Pull requests are always welcome!
