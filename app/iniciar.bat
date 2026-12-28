@echo off
chcp 65001 >nul
cd /d "%~dp0"
start "Servidor PCTO (nao feche)" cmd /k python -m http.server 8765
timeout /t 2 >nul
start "" "http://localhost:8765/index.html"
echo Servidor iniciado em http://localhost:8765/index.html
echo Para parar, feche a janela "Servidor PCTO (nao feche)".
