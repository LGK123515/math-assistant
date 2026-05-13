#!/bin/bash
echo "========================================"
echo "  高等数学辅助学习平台 - 一键启动"
echo "========================================"
echo ""

echo "[1/3] 检查 Python 环境..."
python3 --version || python --version || {
    echo "[错误] 未找到 Python，请先安装 Python 3.9+"
    exit 1
}

echo ""
echo "[2/3] 安装依赖包..."
pip install -r requirements.txt

echo ""
echo "[3/3] 启动服务..."
echo ""
echo "========================================"
echo "  服务启动中，请稍候..."
echo "  访问地址: http://localhost:8000"
echo "  API文档:  http://localhost:8000/api/docs"
echo "  按 Ctrl+C 停止服务"
echo "========================================"
echo ""

# 根据操作系统打开浏览器
command -v xdg-open >/dev/null 2>&1 && xdg-open http://localhost:8000 &
command -v open >/dev/null 2>&1 && open http://localhost:8000 &

cd "$(dirname "$0")"
python -m uvicorn backend.main:app --host 0.0.0.0 --port 8000 --reload
