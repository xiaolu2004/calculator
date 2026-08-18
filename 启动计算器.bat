@echo off
chcp 65001 >nul
title 简易计算器
cd /d "%~dp0"

where python >nul 2>&1
if errorlevel 1 (
    echo.
    echo   [错误] 找不到 Python。
    echo   请确认 Python 已安装，且安装时勾选了 Add to PATH。
    echo.
    pause
    exit /b 1
)

set PYTHONIOENCODING=utf-8
python calc.py

echo.
echo   ------------------------------
echo   程序已结束，按任意键关闭窗口。
pause >nul