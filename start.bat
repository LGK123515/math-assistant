@echo off
chcp 65001 >nul
echo ========================================
echo   高等数学辅助学习平台 - 一键启动
echo ========================================
echo.

echo [1/3] 检查 Python 环境...
python --version >nul 2>&1
if errorlevel 1 (
    echo [错误] 未找到 Python，请先安装 Python 3.9+
    echo 下载地址: https://www.python.org/downloads/
    pause
    exit /b 1
)
python --version

echo.
echo [2/3] 安装依赖包...
pip install -r requirements.txt -i https://pypi.tuna.tsinghua.edu.cn/simple
if errorlevel 1 (
    echo [警告] 清华镜像安装失败，尝试默认源...
    pip install -r requirements.txt
)

echo.
echo [3/3] 启动服务...
echo.
echo ========================================
echo   服务启动中，请稍候...
echo   访问地址: http://localhost:8000
echo   API文档:  http://localhost:8000/api/docs
echo   按 Ctrl+C 停止服务
echo ========================================
echo.

start http://localhost:8000

cd /d "%~dp0"
python -m uvicorn backend.main:app --host 0.0.0.0 --port 8000 --reload

pause
