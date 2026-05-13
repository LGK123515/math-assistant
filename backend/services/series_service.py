# 高等数学辅助学习平台 - 无穷级数服务
# 核心功能：敛散性判断、幂级数收敛域/和函数、泰勒/麦克劳林/傅里叶展开

import sympy as sp
from typing import Dict, Any
from utils.sympy_utils import safe_sympify, to_latex


def check_convergence(general_term: str, index_var: str = "n",
                      test: str = "auto") -> Dict[str, Any]:
    """判断常数项级数的敛散性"""
    steps = []
    n = sp.Symbol(index_var, integer=True, positive=True)
    term = safe_sympify(general_term)
    term_latex = to_latex(term, display=False)

    steps.append({
        "latex": f"\\sum_{{{n}=1}}^{{\\infty}} \\left({term_latex}\\right)",
        "description": f"判断级数敛散性"
    })

    # 步骤1：必要性检查（通项是否趋于0）
    limit_n = sp.limit(term, n, sp.oo)
    steps.append({
        "latex": f"\\lim_{{{n}\\to\\infty}} a_n = {to_latex(limit_n)}",
        "description": "先检查通项极限是否为零（必要条件）"
    })

    if limit_n != 0 and not limit_n.has(sp.nan):
        steps.append({
            "latex": f"\\text{{级数发散！通项不趋于零}}",
            "description": "通项不趋于零，级数必定发散"
        })
        return {
            "converges": False,
            "test_name": "通项极限检验",
            "limit_value": to_latex(limit_n),
            "steps": steps
        }

    # 步骤2：选择合适的判别法
    if test == "auto" or test == "ratio":
        steps.append({"latex": "\\text{尝试比值判别法（达朗贝尔判别法）}", "description": "比值判别法"})
        try:
            ratio = sp.simplify(sp.limit(term.subs(n, n+1) / term, n, sp.oo))
            steps.append({
                "latex": f"\\lim_{{{n}\\to\\infty}} \\left|\\frac{{a_{{n+1}}}}{{a_n}}\\right| = {to_latex(ratio)}",
                "description": f"比值极限 = {to_latex(ratio)}"
            })
            if ratio.is_number:
                if ratio < 1:
                    return {"converges": True, "test_name": "比值判别法", "limit_value": to_latex(ratio), "steps": steps}
                elif ratio > 1:
                    return {"converges": False, "test_name": "比值判别法", "limit_value": to_latex(ratio), "steps": steps}
        except Exception:
            pass

    if test == "auto" or test == "root":
        steps.append({"latex": "\\text{尝试根值判别法（柯西判别法）}", "description": "根值判别法"})
        try:
            root = sp.simplify(sp.limit(term ** (1/n), n, sp.oo))
            steps.append({
                "latex": f"\\lim_{{{n}\\to\\infty}} \\sqrt[n]{{|a_n|}} = {to_latex(root)}",
                "description": f"根值极限 = {to_latex(root)}"
            })
            if root.is_number:
                if root < 1:
                    return {"converges": True, "test_name": "根值判别法", "limit_value": to_latex(root), "steps": steps}
                elif root > 1:
                    return {"converges": False, "test_name": "根值判别法", "limit_value": to_latex(root), "steps": steps}
        except Exception:
            pass

    # 比较判别法（p-级数比较）
    if test in ["auto", "comparison"]:
        steps.append({"latex": "\\text{尝试比较判别法}", "description": "与p-级数比较"})
        try:
            # 检查是否类似于 1/n^p
            simplified = sp.simplify(term * n)
            degree = sp.degree(simplified, n) if simplified.is_polynomial(n) else None
            if degree is not None:
                steps.append({
                    "latex": f"\\text{{通项阶数分析：}}a_n \\sim O(n^{{{degree}}})",
                    "description": f"通项与 1/n^{{-degree}} 同阶"
                })
        except Exception:
            pass

    steps.append({
        "latex": "\\text{无法自动判定敛散性，请尝试其他方法}",
        "description": "自动判别未得出明确结论"
    })

    return {
        "converges": None,
        "test_name": "自动判别（结果不明确）",
        "limit_value": None,
        "steps": steps
    }


def power_series(expression: str, variable: str = "x",
                 center: str = "0") -> Dict[str, Any]:
    """求幂级数的收敛域与和函数"""
    steps = []
    x = sp.Symbol(variable)
    n = sp.Symbol('n', integer=True, positive=True)
    center_val = safe_sympify(center)

    expr = safe_sympify(expression)
    expr_latex = to_latex(expr, display=False)

    steps.append({
        "latex": f"\\sum_{{n=1}}^{{\\infty}} a_n (x - {center})^{{n}}",
        "description": f"幂级数，中心点 = {center}"
    })

    # 尝试提取系数
    try:
        # 假设表达式是 a_n * (x-center)^n 的形式
        coeff = sp.simplify(expr / (x - center_val) ** n) if (x - center_val) ** n != 0 else expr
        steps.append({
            "latex": f"a_n = {to_latex(coeff, False)}",
            "description": "系数通项"
        })

        # 计算收敛半径
        ratio_limit = sp.limit(sp.Abs(coeff.subs(n, n+1) / coeff), n, sp.oo)
        if ratio_limit.is_number and ratio_limit != 0:
            radius = 1 / ratio_limit
            steps.append({
                "latex": f"R = \\frac{{1}}{{\\lim|a_{{n+1}}/a_n|}} = {to_latex(radius)}",
                "description": f"收敛半径 = {to_latex(radius)}"
            })
        else:
            radius = sp.oo
            steps.append({
                "latex": "R = \\infty",
                "description": "收敛半径为无穷大"
            })
    except Exception:
        radius = "无法确定"
        steps.append({
            "latex": "\\text{无法自动确定收敛半径}",
            "description": "请手动计算"
        })

    # 尝试求和函数
    try:
        sum_func = sp.summation(expr, (n, 1, sp.oo))
        if sum_func:
            steps.append({
                "latex": f"S(x) = \\sum a_n(x-c)^n = {to_latex(sp.simplify(sum_func))}",
                "description": "和函数"
            })
        else:
            sum_func = "无法求解"
    except Exception:
        sum_func = "无法求解"

    return {
        "radius": to_latex(radius) if not isinstance(radius, str) else radius,
        "domain": f"|x - {center}| < {to_latex(radius) if not isinstance(radius, str) else radius}",
        "sum_function": to_latex(sum_func) if not isinstance(sum_func, str) else sum_func,
        "steps": steps
    }


def series_expand(expression: str, variable: str = "x", point: str = "0",
                  order: int = 6, expand_type: str = "taylor") -> Dict[str, Any]:
    """泰勒/麦克劳林/傅里叶级数展开"""
    steps = []
    var = sp.Symbol(variable)
    expr = safe_sympify(expression)
    point_val = safe_sympify(point)
    expr_latex = to_latex(expr, display=False)

    type_name = "泰勒" if point != "0" else "麦克劳林" if expand_type != "fourier" else "傅里叶"
    if expand_type == "fourier":
        steps.append({
            "latex": f"\\text{{傅里叶级数展开：}}f({variable}) = {expr_latex}",
            "description": f"对函数进行傅里叶级数展开"
        })

        # 傅里叶系数计算 (在 [-pi, pi] 上)
        a0 = sp.integrate(expr, (var, -sp.pi, sp.pi)) / sp.pi
        steps.append({
            "latex": "a_0 = \\frac{1}{\\pi}\\int_{-\\pi}^{\\pi} f(x)dx = " + to_latex(sp.simplify(a0)),
            "description": "计算 a_0 系数"
        })

        # 展示前几个系数
        fourier_terms = [f"\\frac{{{to_latex(sp.simplify(a0), False)}}}{{2}}"]
        for k in range(1, min(order + 1, 5)):
            n_sym = sp.Symbol('n')
            ak = sp.simplify(sp.integrate(expr * sp.cos(k * var), (var, -sp.pi, sp.pi)) / sp.pi)
            bk = sp.simplify(sp.integrate(expr * sp.sin(k * var), (var, -sp.pi, sp.pi)) / sp.pi)
            fourier_terms.append(f"{to_latex(ak, False)}\\cos({k}x)")
            fourier_terms.append(f"{to_latex(bk, False)}\\sin({k}x)")

        expansion = " + ".join(fourier_terms) + " + \\cdots"
        steps.append({
            "latex": f"f(x) \\approx {expansion}",
            "description": f"傅里叶级数展开（前 {order} 项）"
        })

        return {
            "expansion": expansion,
            "remainder": "R_n(x) 趋于0（狄利克雷条件）",
            "steps": steps
        }

    # 泰勒/麦克劳林展开
    series_result = sp.series(expr, var, point_val, order + 1)
    # 去掉 O(x^n) 项
    series_no_O = series_result.removeO() if hasattr(series_result, 'removeO') else series_result
    series_latex = to_latex(series_no_O, display=False)

    steps.append({
        "latex": f"\\text{{{type_name}级数展开式：}}\\quad {expr_latex} = {series_latex} + O({variable}^{{{order+1}}})",
        "description": f"{type_name}级数展开到 {order} 阶"
    })

    # 展示逐阶展开过程
    for i in range(order + 1):
        deriv_i = sp.diff(expr, var, i)
        deriv_at_point = sp.simplify(deriv_i.subs(var, point_val))
        coeff = sp.simplify(deriv_at_point / sp.factorial(i))
        if i <= 3:  # 只展示前几阶的详细过程
            order_i = f"f^{{({i})}}({point})"
            steps.append({
                "latex": f"\\frac{{{order_i}}}{{{i}!}} = "
                         f"\\frac{{{to_latex(deriv_at_point, False)}}}{{{sp.factorial(i)}}} = {to_latex(coeff, False)}",
                "description": f"第 {i} 项系数"
            })

    return {
        "expansion": series_latex,
        "remainder": f"O({variable}^{order+1})",
        "steps": steps
    }
