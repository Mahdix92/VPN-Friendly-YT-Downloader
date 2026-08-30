# VPN-Friendly YT Downloader

A lightweight, robust, and VPN-friendly YouTube video and playlist downloader built with Python and Tkinter.

## 🌟 Why this downloader?
In regions with heavy internet censorship, users often rely on VPNs with **Split Tunneling** (where only specific apps pass through the VPN). Most downloaders fail in these environments because their background processes aren't caught by the VPN.

This downloader is compiled into a single standalone `.exe` file that natively registers itself, making it incredibly easy to add to any VPN's split-tunneling list (like VyprVPN, ExpressVPN, etc.). Furthermore, it's highly resilient to connection drops.

## ✨ Features
- **Smart Playlist Handling:** Automatically creates a folder with the playlist's name before downloading.
- **Queue System:** Add multiple playlists or videos to a queue to download them sequentially.
- **Pause/Resume:** Connection dropped? Power outage? Hit Stop, and when you start again, it will resume exactly where it left off.
- **Quality Selection:** Download in Highest Quality, 1080p, 720p, 480p, or extract MP3 audio.
- **Auto-Subtitles:** One-click option to download all available subtitles (including auto-generated).
- **Multi-language UI:** Switch instantly between English, Persian (Farsi), French, Spanish, German, Russian, and Chinese.
- **Auto-Shortcut:** Automatically creates a Start Menu shortcut on first run, making it easy to find and add to your VPN's settings.

## 🚀 How to Use
1. Download the `YouTubePlaylistDownloader.exe` from the Releases tab.
2. (Optional) Add the `.exe` to your VPN's split-tunneling allowed apps.
3. Open the app.
4. Copy a YouTube URL and click **Paste**. (Note: the Paste button completely overwrites the existing URL for convenience. You can also use `Ctrl+A` and backspace to manually clear the box).
5. Choose your quality, check the subtitle box if needed, and hit **Add to Queue**.

## 🛠️ Built With
- **Python 3**
- **Tkinter** (GUI)
- **yt-dlp** (The core extraction engine)
- **FFmpeg** (For merging 1080p+ video and audio streams)

## 📝 License
This project is open-source and free to use.
