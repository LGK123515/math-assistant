# 高等数学辅助学习平台

大学高等数学 / 数学分析全功能辅助学习工具 —— 分步解题、函数可视化、公式手册、错题管理。

## 技术栈

| 层次 | 技术 |
|------|------|
| 前端框架 | Vue 3 (CDN，无构建步骤) |
| UI 框架 | Tailwind CSS (CDN) |
| 公式渲染 | KaTeX |
| 函数绘图 | Plotly.js |
| 后端框架 | Python FastAPI |
| 符号计算 | SymPy |
| 数值计算 | NumPy |
| 数据存储 | SQLite |

## 功能模块

- **极限计算** — 数列极限、函数极限、单侧极限、无穷极限、多元极限，含存在性判断
- **导数与微分** — 一阶/高阶导、隐函数/参数方程求导、偏导数、全微分、方向导数、梯度、切线法线
- **积分运算** — 不定/定/反常积分、二重/三重积分、积分应用（面积/体积/弧长）
- **无穷级数** — 敛散性判断、幂级数、泰勒/麦克劳林/傅里叶展开
- **微分方程** — 一阶/高阶ODE求解，通解/特解推导
- **函数绘图** — 显函数/隐函数/参数方程/极坐标，多函数对比，关键点标注
- **公式手册** — 6大类公式，搜索、LaTeX复制、收藏
- **错题本** — 自动保存计算历史，手动管理错题
- **主题切换** — 亮色/暗黑护眼模式

## 快速开始

### 环境要求

- Python 3.9+
- 现代浏览器（Chrome / Edge / Firefox）

### 一键启动

**Windows:** 双击 `start.bat`

**Linux/Mac:** 终端运行 `bash start.sh`

启动后访问: **http://localhost:8000**

### 手动启动

```bash
# 1. 安装依赖
pip install -r requirements.txt

# 2. 启动服务
python -m uvicorn backend.main:app --host 0.0.0.0 --port 8000 --reload

# 3. 浏览器访问 http://localhost:8000
```

### API 文档

启动后访问:
- Swagger UI: http://localhost:8000/api/docs
- ReDoc: http://localhost:8000/api/redoc

## 项目结构

```
advanced-math/
├── README.md                 # 项目说明
├── requirements.txt          # Python 依赖
├── start.bat / start.sh      # 一键启动脚本
├── backend/                  # 后端
│   ├── main.py               # FastAPI 入口
│   ├── config.py             # 配置文件
│   ├── database.py           # SQLite 数据库初始化
│   ├── models.py             # Pydantic 数据模型
│   ├── routers/              # API 路由层
│   │   ├── limit.py          # 极限计算
│   │   ├── derivative.py     # 导数与微分
│   │   ├── integral.py       # 积分运算
│   │   ├── series.py         # 无穷级数
│   │   ├── ode.py            # 微分方程
│   │   ├── plot.py           # 函数绘图
│   │   ├── formula.py        # 公式手册
│   │   ├── history.py        # 计算历史
│   │   ├── notebook.py       # 错题本
│   │   └── settings.py       # 设置
│   ├── services/             # 业务逻辑层
│   │   ├── limit_service.py
│   │   ├── derivative_service.py
│   │   ├── integral_service.py
│   │   ├── series_service.py
│   │   ├── ode_service.py
│   │   ├── plot_service.py
│   │   └── formula_service.py
│   └── utils/                # 工具函数
├── frontend/                 # 前端
│   ├── index.html            # SPA 入口
│   ├── css/style.css         # 全局样式（深蓝主题）
│   └── js/
│       ├── app.js            # Vue 应用初始化
│       ├── router.js         # 路由配置
│       ├── store.js          # 全局状态管理
│       ├── api.js            # API 请求封装
│       ├── utils.js          # 工具函数
│       ├── components/       # 可复用组件
│       │   ├── NavBar.js     # 导航栏
│       │   ├── Footer.js     # 底部
│       │   ├── FormulaInput.js  # 公式输入框
│       │   ├── StepDisplay.js   # 分步结果展示
│       │   ├── PlotViewer.js    # 函数图像
│       │   ├── LoadingSpinner.js
│       │   ├── Toast.js
│       │   └── Modal.js
│       └── pages/            # 页面组件
│           ├── HomePage.js
│           ├── LimitPage.js
│           ├── DerivativePage.js
│           ├── IntegralPage.js
│           ├── SeriesPage.js
│           ├── ODEPage.js
│           ├── PlotPage.js
│           ├── FormulaPage.js
│           ├── NotebookPage.js
│           └── SettingsPage.js
└── data/
    └── formulas.json         # 预置公式库（可选）
```

## 使用指南

### 输入表达式语法

- **基本运算:** `+` `-` `*` `/` `**` (幂)
- **三角函数:** `sin(x)`, `cos(x)`, `tan(x)`
- **指数对数:** `exp(x)`, `log(x)` (自然对数)
- **根号:** `sqrt(x)`
- **常数:** `pi`, `E`
- **无穷大:** `oo` (正无穷), `-oo` (负无穷)
- **导数表示:** `Derivative(y(x), x)` 或 `y'`
- **积分:** 直接输入被积函数

### 支持的数学运算

1. **极限:** `sin(x)/x` 当 `x → 0`
2. **求导:** `x^3 + 2*x^2` 一阶/二阶/高阶
3. **积分:** `x*sin(x)` 不定/定/反常积分
4. **级数:** `exp(x)` 泰勒展开到6阶
5. **微分方程:** `Derivative(y(x), x) - y(x) = 0`

## 常见问题

**Q: 启动时提示端口被占用？**
A: 修改 `backend/config.py` 中的 `PORT` 为其他值（如 8080）。

**Q: 公式显示异常？**
A: 确保浏览器能访问 CDN（KaTeX、Plotly等）。国内网络可能需要代理。

**Q: 计算结果不准确？**
A: 所有计算基于 SymPy 符号引擎，结果仅供参考学习，请以教材为准。

**Q: 如何添加新公式？**
A: 编辑 `data/formulas.json` 或在 `backend/services/formula_service.py` 的 `_get_default_formulas()` 中添加。

## License

仅供学习交流使用
