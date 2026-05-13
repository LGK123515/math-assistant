# 高等数学辅助学习平台 - 公式手册服务
# 核心功能：加载公式库、搜索、分页、收藏管理

import json
import os
from typing import Dict, Any, List, Optional
from config import FORMULAS_FILE


def load_formulas(category: Optional[str] = None,
                  search: Optional[str] = None,
                  page: int = 1,
                  size: int = 20) -> Dict[str, Any]:
    """
    加载公式库数据
    支持按类别筛选和关键词搜索
    """
    formulas_data = _read_formulas_file()

    all_formulas = formulas_data.get("formulas", [])
    categories = formulas_data.get("categories", [])

    # 按类别筛选
    if category and category != "all":
        all_formulas = [f for f in all_formulas if f.get("category") == category]

    # 按关键词搜索（搜索公式名称、LaTeX、描述、标签；双向匹配）
    if search:
        search_lower = search.lower().strip()
        all_formulas = [
            f for f in all_formulas
            if search_lower in f.get("name", "").lower()
            or search_lower in f.get("latex", "").lower()
            or search_lower in f.get("description", "").lower()
            or any(search_lower in tag.lower() or tag.lower() in search_lower
                   for tag in f.get("tags", []))
            # 也检查标签是否包含搜索词（反向匹配）
            or any(tag.lower() in search_lower for tag in f.get("tags", []))
        ]

    # 分页
    total = len(all_formulas)
    start = (page - 1) * size
    end = start + size
    page_items = all_formulas[start:end]

    return {
        "items": page_items,
        "total": total,
        "page": page,
        "size": size,
        "total_pages": (total + size - 1) // size if total > 0 else 0,
        "categories": categories
    }


def get_formula_by_id(formula_id: str) -> Optional[Dict]:
    """根据ID获取单条公式"""
    formulas_data = _read_formulas_file()
    for f in formulas_data.get("formulas", []):
        if f.get("id") == formula_id:
            return f
    return None


def get_all_categories() -> List[Dict[str, str]]:
    """获取所有分类"""
    formulas_data = _read_formulas_file()
    return formulas_data.get("categories", [])


def _read_formulas_file() -> Dict:
    """读取公式数据文件"""
    if not os.path.exists(FORMULAS_FILE):
        # 返回内置默认数据
        return _get_default_formulas()

    try:
        with open(FORMULAS_FILE, "r", encoding="utf-8") as f:
            return json.load(f)
    except Exception:
        return _get_default_formulas()


def _get_default_formulas() -> Dict:
    """返回内置默认公式库"""
    return {
        "categories": [
            {"id": "limit", "name": "极限公式", "icon": "limit"},
            {"id": "derivative", "name": "求导公式", "icon": "derivative"},
            {"id": "integral", "name": "积分公式", "icon": "integral"},
            {"id": "infinitesimal", "name": "等价无穷小", "icon": "approx"},
            {"id": "series", "name": "级数公式", "icon": "series"},
            {"id": "ode", "name": "微分方程公式", "icon": "ode"}
        ],
        "formulas": [
            # 极限公式
            {"id": "lim_001", "category": "limit", "name": "重要极限(e)",
             "latex": "\\lim_{x\\to\\infty}\\left(1+\\frac{1}{x}\\right)^x = e",
             "description": "自然常数e的定义", "tags": ["重要极限", "e"]},
            {"id": "lim_002", "category": "limit", "name": "重要极限(sin)",
             "latex": "\\lim_{x\\to 0}\\frac{\\sin x}{x} = 1",
             "description": "正弦函数的极限，最常用的极限之一", "tags": ["重要极限", "三角函数"]},
            {"id": "lim_003", "category": "limit", "name": "洛必达法则条件",
             "latex": "\\lim_{x\\to a}\\frac{f(x)}{g(x)} = \\lim_{x\\to a}\\frac{f'(x)}{g'(x)}",
             "description": "当极限为0/0或∞/∞未定式时可应用", "tags": ["洛必达", "未定式"]},

            # 求导公式
            {"id": "der_001", "category": "derivative", "name": "幂函数求导",
             "latex": "\\frac{d}{dx}(x^n) = nx^{n-1}", "description": "幂函数求导公式", "tags": ["基本公式", "幂函数"]},
            {"id": "der_002", "category": "derivative", "name": "指数函数求导",
             "latex": "\\frac{d}{dx}(e^x) = e^x", "description": "指数函数求导等于自身", "tags": ["基本公式", "指数"]},
            {"id": "der_003", "category": "derivative", "name": "对数函数求导",
             "latex": "\\frac{d}{dx}(\\ln x) = \\frac{1}{x}", "description": "自然对数求导", "tags": ["基本公式", "对数"]},
            {"id": "der_004", "category": "derivative", "name": "正弦求导",
             "latex": "\\frac{d}{dx}(\\sin x) = \\cos x", "description": "正弦函数求导", "tags": ["基本公式", "三角函数"]},
            {"id": "der_005", "category": "derivative", "name": "余弦求导",
             "latex": "\\frac{d}{dx}(\\cos x) = -\\sin x", "description": "余弦函数求导", "tags": ["基本公式", "三角函数"]},
            {"id": "der_006", "category": "derivative", "name": "正切求导",
             "latex": "\\frac{d}{dx}(\\tan x) = \\sec^2 x", "description": "正切函数求导", "tags": ["基本公式", "三角函数"]},
            {"id": "der_007", "category": "derivative", "name": "乘积法则",
             "latex": "\\frac{d}{dx}(uv) = u'v + uv'", "description": "两个函数乘积的导数", "tags": ["求导法则"]},
            {"id": "der_008", "category": "derivative", "name": "商法则",
             "latex": "\\frac{d}{dx}\\left(\\frac{u}{v}\\right) = \\frac{u'v - uv'}{v^2}",
             "description": "两个函数商的导数", "tags": ["求导法则"]},
            {"id": "der_009", "category": "derivative", "name": "链式法则",
             "latex": "\\frac{d}{dx}[f(g(x))] = f'(g(x)) \\cdot g'(x)",
             "description": "复合函数求导的外层乘以内层导数", "tags": ["求导法则", "复合函数"]},

            # 积分公式
            {"id": "int_001", "category": "integral", "name": "幂函数积分",
             "latex": "\\int x^n dx = \\frac{x^{n+1}}{n+1} + C \\quad (n \\neq -1)",
             "description": "幂函数不定积分", "tags": ["基本公式", "不定积分"]},
            {"id": "int_002", "category": "integral", "name": "指数函数积分",
             "latex": "\\int e^x dx = e^x + C", "description": "指数函数积分", "tags": ["基本公式", "不定积分"]},
            {"id": "int_003", "category": "integral", "name": "1/x积分",
             "latex": "\\int \\frac{1}{x} dx = \\ln|x| + C", "description": "倒数函数积分", "tags": ["基本公式", "不定积分"]},
            {"id": "int_004", "category": "integral", "name": "正弦积分",
             "latex": "\\int \\sin x dx = -\\cos x + C", "description": "正弦函数积分", "tags": ["基本公式", "三角函数"]},
            {"id": "int_005", "category": "integral", "name": "余弦积分",
             "latex": "\\int \\cos x dx = \\sin x + C", "description": "余弦函数积分", "tags": ["基本公式", "三角函数"]},
            {"id": "int_006", "category": "integral", "name": "分部积分公式",
             "latex": "\\int u dv = uv - \\int v du", "description": "分部积分法", "tags": ["积分方法"]},
            {"id": "int_007", "category": "integral", "name": "牛顿-莱布尼茨公式",
             "latex": "\\int_a^b f(x)dx = F(b) - F(a)",
             "description": "定积分 = 原函数在上限的值 - 原函数在下限的值", "tags": ["定积分", "基本定理"]},

            # 等价无穷小
            {"id": "inf_001", "category": "infinitesimal", "name": "sin x ~ x",
             "latex": "\\sin x \\sim x \\quad (x\\to 0)", "description": "正弦的等价无穷小", "tags": ["三角函数"]},
            {"id": "inf_002", "category": "infinitesimal", "name": "tan x ~ x",
             "latex": "\\tan x \\sim x \\quad (x\\to 0)", "description": "正切的等价无穷小", "tags": ["三角函数"]},
            {"id": "inf_003", "category": "infinitesimal", "name": "1-cos x ~ x²/2",
             "latex": "1 - \\cos x \\sim \\frac{x^2}{2} \\quad (x\\to 0)",
             "description": "余弦的等价无穷小", "tags": ["三角函数"]},
            {"id": "inf_004", "category": "infinitesimal", "name": "ln(1+x) ~ x",
             "latex": "\\ln(1+x) \\sim x \\quad (x\\to 0)", "description": "对数的等价无穷小", "tags": ["对数"]},
            {"id": "inf_005", "category": "infinitesimal", "name": "e^x - 1 ~ x",
             "latex": "e^x - 1 \\sim x \\quad (x\\to 0)", "description": "指数的等价无穷小", "tags": ["指数"]},
            {"id": "inf_006", "category": "infinitesimal", "name": "arcsin x ~ x",
             "latex": "\\arcsin x \\sim x \\quad (x\\to 0)", "description": "反正弦的等价无穷小", "tags": ["反三角函数"]},
            {"id": "inf_007", "category": "infinitesimal", "name": "arctan x ~ x",
             "latex": "\\arctan x \\sim x \\quad (x\\to 0)", "description": "反正切的等价无穷小", "tags": ["反三角函数"]},

            # 级数公式
            {"id": "ser_001", "category": "series", "name": "几何级数",
             "latex": "\\sum_{n=0}^{\\infty} ar^n = \\frac{a}{1-r} \\quad (|r| < 1)",
             "description": "几何级数（等比级数）求和公式", "tags": ["幂级数", "求和"]},
            {"id": "ser_002", "category": "series", "name": "p-级数收敛条件",
             "latex": "\\sum_{n=1}^{\\infty} \\frac{1}{n^p} \\text{ 收敛当 } p > 1",
             "description": "p-级数判别法", "tags": ["敛散性", "比较判别法"]},
            {"id": "ser_003", "category": "series", "name": "e^x的幂级数展开",
             "latex": "e^x = \\sum_{n=0}^{\\infty} \\frac{x^n}{n!} = 1 + x + \\frac{x^2}{2!} + \\cdots",
             "description": "指数函数的麦克劳林级数", "tags": ["泰勒展开", "麦克劳林"]},
            {"id": "ser_004", "category": "series", "name": "sin x的泰勒展开式",
             "latex": "\\sin x = \\sum_{n=0}^{\\infty} \\frac{(-1)^n x^{2n+1}}{(2n+1)!} = x - \\frac{x^3}{3!} + \\frac{x^5}{5!} - \\cdots",
             "description": "正弦函数的麦克劳林级数（泰勒展开特例）", "tags": ["泰勒展开", "泰勒展开式", "麦克劳林", "三角函数"]},
            {"id": "ser_005", "category": "series", "name": "cos x的泰勒展开式",
             "latex": "\\cos x = \\sum_{n=0}^{\\infty} \\frac{(-1)^n x^{2n}}{(2n)!} = 1 - \\frac{x^2}{2!} + \\frac{x^4}{4!} - \\cdots",
             "description": "余弦函数的麦克劳林级数", "tags": ["泰勒展开", "泰勒展开式", "麦克劳林", "三角函数"]},
            {"id": "ser_006", "category": "series", "name": "ln(1+x)的泰勒展开式",
             "latex": "\\ln(1+x) = \\sum_{n=1}^{\\infty} \\frac{(-1)^{n-1} x^n}{n} = x - \\frac{x^2}{2} + \\frac{x^3}{3} - \\cdots \\quad (|x|<1)",
             "description": "对数函数的麦克劳林级数，收敛域|x|<1", "tags": ["泰勒展开", "泰勒展开式", "麦克劳林", "对数"]},
            {"id": "ser_007", "category": "series", "name": "1/(1-x)的泰勒展开式",
             "latex": "\\frac{1}{1-x} = \\sum_{n=0}^{\\infty} x^n = 1 + x + x^2 + x^3 + \\cdots \\quad (|x|<1)",
             "description": "几何级数的泰勒展开，收敛域|x|<1", "tags": ["泰勒展开", "泰勒展开式", "幂级数", "几何级数"]},
            {"id": "ser_008", "category": "series", "name": "arctan x的泰勒展开式",
             "latex": "\\arctan x = \\sum_{n=0}^{\\infty} \\frac{(-1)^n x^{2n+1}}{2n+1} = x - \\frac{x^3}{3} + \\frac{x^5}{5} - \\cdots",
             "description": "反正切函数的麦克劳林级数", "tags": ["泰勒展开", "泰勒展开式", "麦克劳林", "反三角函数"]},
            {"id": "ser_009", "category": "series", "name": "(1+x)^α的泰勒展开式",
             "latex": "(1+x)^\\alpha = \\sum_{n=0}^{\\infty} \\binom{\\alpha}{n} x^n = 1 + \\alpha x + \\frac{\\alpha(\\alpha-1)}{2!}x^2 + \\cdots",
             "description": "二项式级数（广义二项式定理），|x|<1", "tags": ["泰勒展开", "泰勒展开式", "二项式定理", "幂级数"]},
            {"id": "ser_010", "category": "series", "name": "泰勒公式（带拉格朗日余项）",
             "latex": "f(x) = \\sum_{k=0}^{n} \\frac{f^{(k)}(x_0)}{k!}(x-x_0)^k + R_n(x)",
             "description": "泰勒公式的一般形式，Rn(x)为拉格朗日余项", "tags": ["泰勒展开", "泰勒公式", "拉格朗日余项"]},

            # 微分方程
            {"id": "ode_001", "category": "ode", "name": "可分离变量型",
             "latex": "\\frac{dy}{dx} = f(x)g(y) \\Rightarrow \\int \\frac{dy}{g(y)} = \\int f(x)dx",
             "description": "可分离变量的一阶微分方程解法", "tags": ["一阶", "分离变量"]},
            {"id": "ode_002", "category": "ode", "name": "一阶线性方程解",
             "latex": "y = e^{-\\int Pdx}\\left(\\int Q e^{\\int Pdx}dx + C\\right)",
             "description": "一阶线性微分方程 y'+Py=Q 的通解公式", "tags": ["一阶", "线性"]},
            {"id": "ode_003", "category": "ode", "name": "二阶常系数齐次特征方程",
             "latex": "y'' + py' + qy = 0 \\Rightarrow r^2 + pr + q = 0",
             "description": "二阶常系数齐次线性方程的特征方程", "tags": ["二阶", "常系数", "齐次"]},
        ]
    }
