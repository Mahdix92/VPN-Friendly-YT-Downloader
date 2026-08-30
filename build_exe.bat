@echo off
echo ===========================================
echo YouTube Playlist Downloader Builder
echo ===========================================
echo.
echo 1. Installing requirements (yt-dlp, pyinstaller)...
pip install -r requirements.txt
pip install pyinstaller

echo.
echo 2. Building standalone EXE file...
pyinstaller --noconsole --onefile --name "YouTubePlaylistDownloader" main.py

echo.
echo ===========================================
echo Build Complete!
echo Your executable is located in the "dist" folder.
echo You can add "dist\YouTubePlaylistDownloader.exe" to VyprVPN split tunneling.
echo ===========================================
pause
