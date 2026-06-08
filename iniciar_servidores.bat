@echo off
REM Script para iniciar automaticamente el servidor proxy y HTTP
REM Uso: iniciar_servidores.bat

color 0A
title Servidores HTTP - Proxy & Compartir Archivos

echo.
echo ════════════════════════════════════════════════════════
echo   SERVIDOR HTTP + PROXY AUTOMATICO
echo ════════════════════════════════════════════════════════
echo.

REM Obtener IP local
for /f "tokens=2 delims=:" %%a in ('ipconfig ^| find "IPv4"') do set IP=%%a
set IP=%IP:~1%

echo [INFO] Detectada IP local: %IP%
echo.

REM Iniciar servidor HTTP en puerto 8000
echo [INICIANDO] Servidor HTTP en puerto 8000...
start "Servidor HTTP (8000)" cmd /k "python -m http.server 8000"
timeout /t 2 /nobreak

REM Iniciar servidor Proxy en puerto 8080
echo [INICIANDO] Servidor Proxy en puerto 8080...
start "Servidor Proxy (8080)" cmd /k "python proxy_servidor.py"
timeout /t 2 /nobreak

echo.
echo ════════════════════════════════════════════════════════
echo   ✅ SERVIDORES ACTIVOS
echo ════════════════════════════════════════════════════════
echo.
echo   📁 Servidor HTTP (Archivos)
echo      → http://%IP%:8000
echo      → http://localhost:8000
echo.
echo   🌐 Servidor Proxy (Internet)
echo      → http://%IP%:8080
echo      → http://localhost:8080
echo.
echo   📱 USA EN TU CELULAR:
echo      → http://%IP%:8000 (para archivos locales)
echo      → http://%IP%:8080 (para internet)
echo.
echo ════════════════════════════════════════════════════════
echo.
echo [NOTA] Se abrirán dos ventanas nuevas
echo        Presiona CTRL+C en cualquier ventana para detenerla
echo.
pause
