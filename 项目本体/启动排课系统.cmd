@echo off
chcp 936 >nul
setlocal
title 排课系统原型 · PiAgent 智能排课（本机服务）

rem ============================================================
rem  启动本机排课系统：Flask 后端（5000）+ pi-bridge（8710）。
rem  已经在跑就直接开浏览器；PY 从 local.env.cmd 读取（本机私有，不入库）。
rem ============================================================

set "APP=%~dp0backend"
set "URL=http://127.0.0.1:5000/"

call :probe5000
if not errorlevel 1 (
    echo 服务已在运行，直接打开浏览器。
    start "" "%URL%"
    ping -n 2 127.0.0.1 >nul
    exit /b
)

if exist "%~dp0local.env.cmd" call "%~dp0local.env.cmd"
if not defined PY (
    for /f "delims=" %%i in ('where python 2^>nul') do if not defined PY set "PY=%%i"
)
if not defined PY (
    echo [!] 未找到 Python。请在 local.env.cmd 里写：set "PY=<python.exe 的完整路径>"
    pause
    exit /b 1
)
if not exist "%PY%" (
    echo [!] 解释器不存在：%PY%
    echo     请修改 local.env.cmd 里的 PY。
    pause
    exit /b 1
)

call :probe3306
if errorlevel 1 (
    echo [!] 未连上 127.0.0.1:3306。MySQL 没起时后端会失败，请先启动 MySQL。
    echo.
)

echo 正在启动排课系统，请稍候……
cd /d "%APP%"
start "排课系统服务" /min "%PY%" app.py

set "N=0"
:wait
call :probe5000
if not errorlevel 1 goto ready
set /a N+=1
if %N% geq 45 goto timeout
ping -n 2 127.0.0.1 >nul
goto wait

:ready
echo 服务已就绪：%URL%
start "" "%URL%"
exit /b

:timeout
echo [!] 等了 45 秒仍未监听 5000。请查看弹出的服务窗口里的错误信息。
pause
exit /b 1

:probe5000
powershell -NoProfile -Command "try{$c=New-Object Net.Sockets.TcpClient;$c.Connect('127.0.0.1',5000);$c.Close();exit 0}catch{exit 1}"
exit /b

:probe3306
powershell -NoProfile -Command "try{$c=New-Object Net.Sockets.TcpClient;$c.Connect('127.0.0.1',3306);$c.Close();exit 0}catch{exit 1}"
exit /b
