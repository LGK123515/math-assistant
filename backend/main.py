# 高等数学辅助学习平台 - FastAPI 主入口
import os, sys, traceback

# === 最早期的错误捕获 ===
# 把启动日志写到exe同目录下，方便排查问题
def _log(msg):
    try:
        log_dir = os.path.dirname(sys.executable) if getattr(sys, 'frozen', False) else os.path.dirname(os.path.abspath(__file__))
        with open(os.path.join(log_dir, "startup.log"), "a", encoding="utf-8") as f:
            f.write(msg + "\n")
    except:
        pass

try:
    _log("=== 平台启动 ===")
    _log(f"frozen={getattr(sys, 'frozen', False)} cwd={os.getcwd()}")

    from fastapi import FastAPI
    from fastapi.middleware.cors import CORSMiddleware
    from fastapi.staticfiles import StaticFiles
    from fastapi.responses import FileResponse
    from starlette.middleware.base import BaseHTTPMiddleware
    import uvicorn
    import webbrowser

    IS_FROZEN = getattr(sys, 'frozen', False)

    if IS_FROZEN:
        BASE_DIR = sys._MEIPASS
        EXE_DIR = os.path.dirname(sys.executable)
        DB_PATH = os.path.join(EXE_DIR, "math_assistant.db")
    else:
        BASE_DIR = os.path.dirname(os.path.abspath(__file__))
        EXE_DIR = BASE_DIR
        DB_PATH = os.path.join(BASE_DIR, "math_assistant.db")

    PROJECT_ROOT = os.path.dirname(BASE_DIR) if not IS_FROZEN else BASE_DIR

    if IS_FROZEN:
        sys.path.insert(0, BASE_DIR)
        sys.path.insert(0, os.path.join(BASE_DIR, 'backend'))
    else:
        sys.path.insert(0, BASE_DIR)

    _log(f"BASE_DIR={BASE_DIR}")
    _log(f"EXE_DIR={EXE_DIR}")

    import config
    config.DATABASE_PATH = DB_PATH
    config.STATIC_DIR = os.path.join(BASE_DIR, "frontend") if IS_FROZEN else os.path.join(PROJECT_ROOT, "frontend")
    if IS_FROZEN:
        config.FORMULAS_FILE = os.path.join(BASE_DIR, "data", "formulas.json")

    HOST = "0.0.0.0"
    PORT = int(os.environ.get("PORT", 8000))  # 云平台会注入PORT环境变量

    _log("创建FastAPI应用...")
    app = FastAPI(title="高等数学辅助学习平台", version="1.0.0")

    app.add_middleware(CORSMiddleware, allow_origins=["*"], allow_credentials=True, allow_methods=["*"], allow_headers=["*"])

    class UTF8Middleware(BaseHTTPMiddleware):
        async def dispatch(self, request, call_next):
            response = await call_next(request)
            ct = response.headers.get("content-type", "")
            if "text/html" in ct or "application/json" in ct:
                if "charset" not in ct:
                    response.headers["content-type"] = ct + "; charset=utf-8"
            return response
    app.add_middleware(UTF8Middleware)

    @app.on_event("startup")
    async def startup():
        from database import init_db
        init_db()
        print("=" * 50)
        print("  高等数学辅助学习平台 启动成功！")
        print(f"  访问地址: http://localhost:{PORT}")
        print("  按 Ctrl+C 停止服务")
        print("=" * 50)
        try:
            webbrowser.open(f"http://localhost:{PORT}")
        except:
            pass

    @app.get("/api/health")
    async def health_check():
        return {"status": "ok"}

    _log("注册路由...")
    from routers.limit import router as limit_router
    from routers.derivative import router as derivative_router
    from routers.integral import router as integral_router
    from routers.series import router as series_router
    from routers.ode import router as ode_router
    from routers.plot import router as plot_router
    from routers.formula import router as formula_router
    from routers.history import router as history_router
    from routers.notebook import router as notebook_router
    from routers.settings import router as settings_router

    app.include_router(limit_router)
    app.include_router(derivative_router)
    app.include_router(integral_router)
    app.include_router(series_router)
    app.include_router(ode_router)
    app.include_router(plot_router)
    app.include_router(formula_router)
    app.include_router(history_router)
    app.include_router(notebook_router)
    app.include_router(settings_router)

    STATIC_DIR = config.STATIC_DIR
    _log(f"STATIC_DIR={STATIC_DIR} exists={os.path.exists(STATIC_DIR)}")

    if os.path.exists(STATIC_DIR):
        @app.get("/")
        async def root():
            return FileResponse(os.path.join(STATIC_DIR, "index.html"))
        app.mount("/css", StaticFiles(directory=os.path.join(STATIC_DIR, "css")), name="css")
        app.mount("/js", StaticFiles(directory=os.path.join(STATIC_DIR, "js")), name="js")
        data_dir = os.path.join(BASE_DIR if IS_FROZEN else PROJECT_ROOT, "data")
        if os.path.exists(data_dir):
            app.mount("/data", StaticFiles(directory=data_dir), name="data")

    _log("启动uvicorn...")
    print("\n正在启动高等数学辅助学习平台...")
    print(f"访问地址: http://localhost:{PORT}")
    print()

    uvicorn.run(app, host=HOST, port=PORT, log_level="info")

except Exception as e:
    _log(f"启动失败: {e}\n{traceback.format_exc()}")
    print(f"\n启动失败: {e}")
    print(f"详细信息已写入 startup.log")
    print()
    input("按回车键退出...")
