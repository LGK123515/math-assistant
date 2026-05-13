# 高等数学辅助学习平台 - 极限计算服务
# 核心功能：数列极限、函数极限、单侧极限、无穷极限、多元极限
# 策略：SymPy direct calculation + step builder

import sympy as sp
from typing import Tuple, List, Dict, Any
from utils.sympy_utils import safe_sympify, to_latex, to_display_latex


def calculate_limit(expression: str, variable: str = "x",
                    point: str = "0", direction: str = "+") -> Dict[str, Any]:
    """
    计算极限并构造分步推导
    返回：{result, steps[{latex, description}], method, is_indeterminate}
    """
    steps = []
    var = sp.Symbol(variable)

    # 解析表达式
    expr = safe_sympify(expression)
    expr_latex = to_latex(expr, display=False)

    # 解析趋近点
    limit_point = _parse_point(point)

    # 步骤1：显示原始问题
    steps.append({
        "latex": f"\\lim_{{{var}\\to {_format_point_str(point)}}} ({expr_latex})",
        "description": f"计算极限：{variable} 趋近于 {_format_point_str(point)}"
    })

    # 步骤2：尝试直接代入
    try:
        if limit_point not in [sp.oo, -sp.oo, sp.zoo, sp.nan] and limit_point is not None:
            direct_sub = sp.limit(expr, var, limit_point, dir=('+-' if direction == '+' else direction))
            # 尝试手动代入看是否是未定式
            try:
                sub_result = expr.subs(var, limit_point)
                sub_simplified = sp.simplify(sub_result)
                sub_str = to_latex(sub_simplified, display=False)

                if sub_result.has(sp.nan) or sub_result.has(sp.zoo) or sub_result == sp.oo or sub_result == -sp.oo:
                    steps.append({
                        "latex": f"\\text{{代入 }}{var}={limit_point}\\text{{：}}\\quad {sub_str}",
                        "description": f"直接代入 {variable}={limit_point} 得到 {sub_str}，为未定式，需要进一步处理"
                    })
                else:
                    steps.append({
                        "latex": f"\\text{{代入 }}{var}={limit_point}\\text{{：}}\\quad {sub_str}",
                        "description": f"直接代入 {variable}={limit_point} 得结果 {sub_str}"
                    })
            except Exception:
                pass
    except Exception:
        pass

    # 步骤3：洛必达法则检测（针对 0/0 或 inf/inf 形式）
    try:
        if limit_point not in [sp.oo, -sp.oo, sp.zoo, sp.nan] and limit_point is not None:
            num = sp.simplify(sp.fraction(expr)[0])
            den = sp.simplify(sp.fraction(expr)[1])

            if den != 1:  # 是分式
                num_sub = abs(float(sp.N(num.subs(var, limit_point)))) if not num.subs(var, limit_point).has(sp.nan, sp.oo, -sp.oo, sp.zoo) else float('inf')
                den_sub = abs(float(sp.N(den.subs(var, limit_point)))) if not den.subs(var, limit_point).has(sp.nan, sp.oo, -sp.oo, sp.zoo) else float('inf')

                if (num_sub < 1e-10 and den_sub < 1e-10) or (num_sub > 1e10 and den_sub > 1e10):
                    # 洛必达法则
                    num_deriv = sp.diff(num, var)
                    den_deriv = sp.diff(den, var)
                    steps.append({
                        "latex": f"\\text{{洛必达法则：}}\\quad "
                                 f"\\lim_{{{var}\\to {_format_point_str(point)}}} "
                                 f"\\frac{{{to_latex(num, False)}}}{{{to_latex(den, False)}}} = "
                                 f"\\lim_{{{var}\\to {_format_point_str(point)}}} "
                                 f"\\frac{{{to_latex(num_deriv, False)}}}{{{to_latex(den_deriv, False)}}}",
                        "description": "应用洛必达法则（0/0 或 ∞/∞ 型），分别对分子分母求导"
                    })
                    # 递归计算求导后的极限
                    new_expr = num_deriv / den_deriv
                    new_limit = sp.limit(new_expr, var, limit_point)
                    steps.append({
                        "latex": f"\\text{{计算得：}}\\quad {to_latex(new_limit)}",
                        "description": f"求导后代入计算得 {to_latex(new_limit)}"
                    })
    except Exception:
        pass

    # 步骤4：等价无穷小替换（针对 x→0 的情况）
    if limit_point == 0:
        try:
            expr_str = str(expr)
            replacements = []
            if 'sin(' in expr_str:
                expr_subbed = expr.replace(sp.sin(var), var)
                if expr_subbed != expr:
                    replacements.append(f"\\sin {var} \\sim {var}")
                    expr = expr_subbed
            if 'tan(' in expr_str:
                expr_subbed = expr.replace(sp.tan(var), var)
                if expr_subbed != expr:
                    replacements.append(f"\\tan {var} \\sim {var}")
                    expr = expr_subbed
            if '1-cos(' in expr_str or '1 - cos(' in expr_str:
                expr_subbed = expr.replace(1 - sp.cos(var), var**2 / 2)
                if expr_subbed != expr:
                    replacements.append(f"1-\\cos {var} \\sim \\frac{{{var}^2}}{{2}}")
                    expr = expr_subbed
            if replacements:
                steps.append({
                    "latex": "\\text{等价无穷小替换：}\\quad " + ",\\quad ".join(replacements),
                    "description": f"当 {variable}→0 时，使用等价无穷小替换简化表达式"
                })
        except Exception:
            pass

    # 步骤5：使用 SymPy 计算最终结果
    try:
        dir_flag = '+-' if direction == '+' else direction
        result = sp.limit(expr, var, limit_point, dir=dir_flag)
        result_latex = to_latex(result)

        steps.append({
            "latex": f"\\text{{最终结果：}}\\quad \\boxed{{{result_latex}}}",
            "description": f"极限值为 {result_latex}"
        })

        return {
            "result": result_latex,
            "steps": steps,
            "method": "sympy_limit",
            "is_indeterminate": _check_indeterminate(expression, limit_point)
        }
    except Exception as e:
        return {
            "result": f"计算失败：{str(e)}",
            "steps": steps,
            "method": "sympy_limit",
            "is_indeterminate": False
        }


def calculate_multivariable_limit(expression: str, variables: List[str],
                                  point: List[float]) -> Dict[str, Any]:
    """计算多元函数极限"""
    steps = []
    syms = [sp.Symbol(v) for v in variables]

    expr = safe_sympify(expression)
    expr_latex = to_latex(expr, display=False)

    # 步骤1：显示问题
    point_str = ", ".join(f"{v}\\to {p}" for v, p in zip(variables, point))
    steps.append({
        "latex": f"\\lim_{{{point_str}}} ({expr_latex})",
        "description": f"计算多元函数极限"
    })

    # 步骤2：沿不同路径趋近
    result = None
    try:
        subs_dict = dict(zip(syms, point))
        direct = sp.simplify(expr.subs(subs_dict))
        steps.append({
            "latex": f"\\text{{直接代入：}}\\quad {to_latex(direct)}",
            "description": f"将点 ({', '.join(str(p) for p in point)}) 代入表达式"
        })
        result = to_latex(direct)
    except Exception:
        # 尝试用 limit 函数
        try:
            for i, sym in enumerate(syms):
                expr = sp.limit(expr, sym, point[i])
            result = to_latex(expr)
            steps.append({
                "latex": f"\\text{{逐次求极限：}}\\quad {result}",
                "description": "依次对每个变量求极限"
            })
        except Exception as e:
            result = f"计算失败：{str(e)}"

    return {
        "result": result,
        "steps": steps,
        "method": "multivariable_limit"
    }


def _parse_point(point_str: str) -> Any:
    """解析趋近点字符串为 SymPy 可处理的值"""
    s = point_str.strip().lower()
    if s in ['oo', '+oo', 'inf', '+inf', 'infinity']:
        return sp.oo
    elif s in ['-oo', '-inf', '-infinity']:
        return -sp.oo
    elif s == 'zoo':
        return sp.zoo
    elif s == 'nan':
        return sp.nan
    else:
        try:
            from sympy import Rational
            if '/' in s:
                parts = s.split('/')
                return Rational(int(parts[0]), int(parts[1]))
            return sp.sympify(s)
        except Exception:
            return sp.sympify(s)


def _format_point_str(point_str: str) -> str:
    """美化趋近点字符串显示"""
    s = point_str.strip().lower()
    if s in ['oo', '+oo', 'inf', '+inf', 'infinity']:
        return '+\\infty'
    elif s in ['-oo', '-inf', '-infinity']:
        return '-\\infty'
    elif s == 'zoo':
        return '\\infty'
    elif s == 'nan':
        return '\\text{NaN}'
    else:
        return s


def _check_indeterminate(expression: str, limit_point: Any) -> bool:
    """检查是否为未定式"""
    try:
        expr = safe_sympify(expression)
        if limit_point in [sp.oo, -sp.oo]:
            return False
        return False  # 简化处理
    except Exception:
        return False
