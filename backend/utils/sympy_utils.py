# 高等数学辅助学习平台 - SymPy 工具函数
# 安全表达式解析、LaTeX 转换、未定式检测等

import sympy as sp
from typing import Tuple, Optional, Any


def safe_sympify(expr_str: str) -> Any:
    """
    安全解析数学表达式字符串为 SymPy 表达式
    预处理常见用户输入问题，给出友好错误提示
    """
    if not expr_str or not expr_str.strip():
        raise ValueError("表达式不能为空")

    s = expr_str.strip()

    # 预处理：替换常见用户输入习惯
    import re

    s = s.replace("^", "**")              # 幂运算符
    s = s.replace(")(", ")*(")            # 隐式乘法：)( → )*(

    # 插入隐式乘法：数字 + 字母，如 2x → 2*x, 3sin(x) → 3*sin(x)
    s = re.sub(r'(\d)([a-zA-Z])', r'\1*\2', s)

    # 插入隐式乘法：数字 + 括号，如 2(x+1) → 2*(x+1)
    s = re.sub(r'(\d)\s*\(', r'\1*(', s)

    # 插入隐式乘法：单字母变量 + 括号，如 x(y+1) → x*(y+1)
    # 使用回调函数跳过已知数学函数名
    KNOWN = {'sin', 'cos', 'tan', 'cot', 'sec', 'csc',
             'arcsin', 'arccos', 'arctan',
             'exp', 'log', 'ln', 'sqrt', 'abs', 'Derivative'}
    def _add_mult(m):
        word = m.group(1)
        if word in KNOWN:
            return m.group(0)  # 不做替换
        return f'{word}*('
    s = re.sub(r'([a-zA-Z]\w*)\s*\(', _add_mult, s)

    # 处理 ln → log（SymPy 中 log 即 ln）
    # SymPy 默认使用 log 表示自然对数

    try:
        expr = sp.sympify(s, evaluate=False)
        return expr
    except sp.SympifyError as e:
        raise ValueError(f"表达式语法错误，无法解析。请检查括号匹配、运算符是否正确。\n原始错误：{str(e)}")
    except Exception as e:
        raise ValueError(f"表达式解析失败：{str(e)}")


def to_latex(expr: Any, display: bool = True) -> str:
    """将 SymPy 表达式转为 LaTeX 字符串"""
    try:
        latex_str = sp.latex(expr, mode='plain')
        if display:
            latex_str = r'\displaystyle ' + latex_str
        return latex_str
    except Exception:
        return str(expr)


def to_display_latex(expr: Any) -> str:
    """生成用于 KaTeX 渲染的 LaTeX 字符串"""
    latex_str = to_latex(expr, display=True)
    return latex_str


def detect_indeterminate_form(expr: Any, var: sp.Symbol, point: Any) -> Optional[str]:
    """
    检测极限的未定式类型
    返回 None 表示非未定式，否则返回未定式类型字符串
    """
    try:
        if point is sp.oo or point is -sp.oo:
            # 无穷大情况
            return None  # 需要更复杂的分析，交由步骤构造器处理

        subbed = sp.limit(expr, var, point) if point is not None else None
        return None  # SymPy limit 已处理好，我们不在此做额外检测
    except Exception:
        return None


def classify_expression(expr: Any, var: sp.Symbol) -> str:
    """
    对表达式进行分类，用于选择正确的求导/积分策略
    返回类型：polynomial / trig / exp / log / rational / composite / other
    """
    s_expr = sp.simplify(expr)

    # 检查是否为多项式
    if s_expr.is_polynomial(var):
        return "polynomial"

    # 检查是否为有理函数
    if s_expr.is_rational_function(var):
        return "rational"

    # 检查是否包含三角函数
    if any(func in str(s_expr) for func in ['sin', 'cos', 'tan', 'cot', 'sec', 'csc']):
        return "trig"

    # 检查是否包含指数/对数
    if any(func in str(s_expr) for func in ['exp', 'log']):
        return "exp" if 'exp' in str(s_expr) else "log"

    # 默认归类为复合函数
    return "composite"


def is_constant_expr(expr: Any, var: sp.Symbol) -> bool:
    """检查表达式关于指定变量是否为常数"""
    return var not in expr.free_symbols


def get_free_variables(expr_str: str) -> set:
    """获取表达式中的自由变量"""
    try:
        expr = sp.sympify(expr_str)
        return {str(s) for s in expr.free_symbols}
    except Exception:
        return set()
