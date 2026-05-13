# 高等数学辅助学习平台 - 积分运算服务
# 核心功能：不定积分、定积分、反常积分、重积分、积分应用
# 使用 sympy.integrals.manualintegrate 获取分步

import sympy as sp
from typing import List, Dict, Any, Optional
from utils.sympy_utils import safe_sympify, to_latex


def calculate_indefinite(expression: str, variable: str = "x") -> Dict[str, Any]:
    """计算不定积分，含分步推导"""
    steps = []
    var = sp.Symbol(variable)
    expr = safe_sympify(expression)
    expr_latex = to_latex(expr, display=False)

    steps.append({
        "latex": f"\\int ({expr_latex}) \\, d{variable}",
        "description": f"计算不定积分"
    })

    # 尝试使用 manualintegrate 获取分步
    try:
        from sympy.integrals.manualintegrate import manualintegrate, integral_steps

        # 获取积分步骤
        try:
            step_result = integral_steps(expr, var)
            if step_result:
                # 递归提取步骤信息
                extracted = _extract_integral_steps(step_result, variable)
                steps.extend(extracted)
        except Exception:
            pass  # manualintegrate 不可用时跳过

        # 计算最终结果
        result = sp.integrate(expr, var)
        result_simplified = sp.simplify(result)
        result_latex = to_latex(result_simplified)

        steps.append({
            "latex": f"\\int ({expr_latex}) \\, d{variable} = {result_latex} + C",
            "description": "不定积分结果（加上积分常数 C）"
        })

        return {
            "result": result_latex,
            "steps": steps,
            "constant_reminder": "注意加上积分常数 C"
        }
    except ImportError:
        # manualintegrate 不可用，直接用 integrate
        result = sp.integrate(expr, var)
        result_latex = to_latex(sp.simplify(result))

        steps.append({
            "latex": f"\\int ({expr_latex}) \\, d{variable} = {result_latex} + C",
            "description": "SymPy 直接积分求解"
        })

        return {
            "result": result_latex,
            "steps": steps,
            "constant_reminder": "注意加上积分常数 C"
        }


def calculate_definite(expression: str, variable: str = "x",
                       lower: str = "0", upper: str = "1") -> Dict[str, Any]:
    """计算定积分"""
    steps = []
    var = sp.Symbol(variable)
    expr = safe_sympify(expression)
    expr_latex = to_latex(expr, display=False)

    lower_val = safe_sympify(lower)
    upper_val = safe_sympify(upper)

    steps.append({
        "latex": f"\\int_{{{lower}}}^{{{upper}}} ({expr_latex}) \\, d{variable}",
        "description": f"计算定积分，积分区间 [{lower}, {upper}]"
    })

    # 步骤1：求不定积分（原函数）
    antiderivative = sp.integrate(expr, var)
    antiderivative_latex = to_latex(antiderivative, display=False)
    steps.append({
        "latex": f"\\text{{原函数：}}\\quad F({variable}) = \\int ({expr_latex}) \\, d{variable} = {antiderivative_latex}",
        "description": "先求不定积分（原函数）"
    })

    # 步骤2：牛顿-莱布尼茨公式
    steps.append({
        "latex": f"\\text{{牛顿-莱布尼茨公式：}}\\quad \\int_{{a}}^{{b}} f(x)dx = F(b) - F(a)",
        "description": "应用牛顿-莱布尼茨公式"
    })

    # 步骤3：代入上下限
    F_upper = sp.simplify(antiderivative.subs(var, upper_val))
    F_lower = sp.simplify(antiderivative.subs(var, lower_val))
    steps.append({
        "latex": f"F({upper}) = {to_latex(F_upper, False)}, \\quad F({lower}) = {to_latex(F_lower, False)}",
        "description": f"代入上限 {upper} 和下限 {lower}"
    })

    # 步骤4：计算结果
    result = sp.simplify(F_upper - F_lower)
    result_latex = to_latex(result)
    steps.append({
        "latex": f"\\int_{{{lower}}}^{{{upper}}} ({expr_latex}) \\, d{variable} = {result_latex}",
        "description": f"定积分结果为 {result_latex}"
    })

    return {
        "result": result_latex,
        "antiderivative": antiderivative_latex,
        "steps": steps
    }


def calculate_improper(expression: str, variable: str = "x",
                       lower: str = "-oo", upper: str = "oo") -> Dict[str, Any]:
    """计算反常积分"""
    steps = []
    var = sp.Symbol(variable)
    expr = safe_sympify(expression)
    expr_latex = to_latex(expr, display=False)

    lower_val = safe_sympify(lower)
    upper_val = safe_sympify(upper)

    steps.append({
        "latex": f"\\int_{{{lower}}}^{{{upper}}} ({expr_latex}) \\, d{variable}",
        "description": "计算反常积分（含无穷限或瑕点）"
    })

    has_inf = lower_val in [sp.oo, -sp.oo] or upper_val in [sp.oo, -sp.oo]

    if has_inf:
        steps.append({
            "latex": "\\text{含无穷积分限，需判断敛散性}",
            "description": "该积分为无穷限反常积分，先判断是否收敛"
        })

    # 尝试计算
    try:
        result = sp.integrate(expr, (var, lower_val, upper_val))
        result_simplified = sp.simplify(result)

        if result.has(sp.oo) or result.has(-sp.oo) or result.has(sp.nan):
            steps.append({
                "latex": f"\\text{{积分发散：}}\\quad {to_latex(result)}",
                "description": "该反常积分发散，不存在有限值"
            })
            return {
                "result": "发散",
                "convergence": False,
                "steps": steps
            }
        else:
            steps.append({
                "latex": f"\\int_{{{lower}}}^{{{upper}}} ({expr_latex}) \\, d{variable} = {to_latex(result_simplified)}",
                "description": f"反常积分收敛，结果为 {to_latex(result_simplified)}"
            })
            return {
                "result": to_latex(result_simplified),
                "convergence": True,
                "steps": steps
            }
    except Exception as e:
        return {
            "result": "发散或无法计算",
            "convergence": False,
            "steps": steps,
            "error": str(e)
        }


def calculate_double_integral(expression: str, var1: str, var1_lower: str,
                              var1_upper: str, var2: str, var2_lower: str,
                              var2_upper: str) -> Dict[str, Any]:
    """计算二重积分"""
    steps = []
    x = sp.Symbol(var1)
    y = sp.Symbol(var2)
    expr = safe_sympify(expression)
    expr_latex = to_latex(expr, display=False)

    x_lower = safe_sympify(var1_lower)
    x_upper = safe_sympify(var1_upper)
    y_lower = safe_sympify(var2_lower)
    y_upper = safe_sympify(var2_upper)

    steps.append({
        "latex": f"\\iint_D ({expr_latex}) \\, d{var1}d{var2}",
        "description": f"二重积分，积分区域：{var1}∈[{var1_lower},{var1_upper}]，{var2}∈[{var2_lower},{var2_upper}]"
    })

    # 先对 y 积分
    inner = sp.integrate(expr, (y, y_lower, y_upper))
    steps.append({
        "latex": f"\\text{{内层积分（对${var2}$）：}}\\quad "
                 f"\\int_{{{var2_lower}}}^{{{var2_upper}}} ({expr_latex}) \\, d{var2} = {to_latex(inner, False)}",
        "description": f"先对 {var2} 积分"
    })

    # 再对 x 积分
    result = sp.simplify(sp.integrate(inner, (x, x_lower, x_upper)))
    steps.append({
        "latex": f"\\text{{外层积分（对${var1}$）：}}\\quad "
                 f"\\int_{{{var1_lower}}}^{{{var1_upper}}} ({to_latex(inner, False)}) \\, d{var1} = {to_latex(result)}",
        "description": f"再对 {var1} 积分"
    })

    return {
        "result": to_latex(result),
        "steps": steps
    }


def calculate_triple_integral(expression: str, var1: str, var1_lower: str,
                              var1_upper: str, var2: str, var2_lower: str,
                              var2_upper: str, var3: str, var3_lower: str,
                              var3_upper: str) -> Dict[str, Any]:
    """计算三重积分"""
    steps = []
    x = sp.Symbol(var1)
    y = sp.Symbol(var2)
    z = sp.Symbol(var3)
    expr = safe_sympify(expression)
    expr_latex = to_latex(expr, display=False)

    x_l = safe_sympify(var1_lower)
    x_u = safe_sympify(var1_upper)
    y_l = safe_sympify(var2_lower)
    y_u = safe_sympify(var2_upper)
    z_l = safe_sympify(var3_lower)
    z_u = safe_sympify(var3_upper)

    steps.append({
        "latex": f"\\iiint_D ({expr_latex}) \\, d{var1}d{var2}d{var3}",
        "description": f"三重积分"
    })

    # 逐层积分
    inner1 = sp.integrate(expr, (z, z_l, z_u))
    steps.append({
        "latex": f"\\text{{第一层积分（对${var3}$）：}}\\quad {to_latex(inner1, False)}",
        "description": f"先对 {var3} 积分"
    })

    inner2 = sp.integrate(inner1, (y, y_l, y_u))
    steps.append({
        "latex": f"\\text{{第二层积分（对${var2}$）：}}\\quad {to_latex(inner2, False)}",
        "description": f"再对 {var2} 积分"
    })

    result = sp.simplify(sp.integrate(inner2, (x, x_l, x_u)))
    steps.append({
        "latex": f"\\text{{第三层积分（对${var1}$）：}}\\quad {to_latex(result)}",
        "description": f"最后对 {var1} 积分"
    })

    return {
        "result": to_latex(result),
        "steps": steps
    }


def calculate_integral_application(expression: str, app_type: str,
                                   variable: str = "x", lower: str = "0",
                                   upper: str = "1") -> Dict[str, Any]:
    """积分应用：面积、体积、弧长"""
    steps = []
    var = sp.Symbol(variable)
    expr = safe_sympify(expression)
    expr_latex = to_latex(expr, display=False)

    a = safe_sympify(lower)
    b = safe_sympify(upper)

    if app_type == "area":
        steps.append({
            "latex": f"\\text{{面积公式：}}\\quad S = \\int_{a}^{b} |f(x)| \\, dx",
            "description": "计算曲线与坐标轴围成的面积"
        })
        area = sp.integrate(sp.Abs(expr), (var, a, b))
        result = sp.simplify(area)
        formula = "S = \\int_a^b |f(x)| dx"

    elif app_type == "volume":
        steps.append({
            "latex": f"\\text{{体积公式（旋转体）：}}\\quad V = \\pi \\int_{a}^{b} [f(x)]^2 \\, dx",
            "description": "计算旋转体体积"
        })
        volume = sp.integrate(sp.pi * expr**2, (var, a, b))
        result = sp.simplify(volume)
        formula = "V = \\pi \\int_a^b [f(x)]^2 dx"

    elif app_type == "arc_length":
        deriv = sp.diff(expr, var)
        steps.append({
            "latex": f"\\text{{弧长公式：}}\\quad L = \\int_{a}^{b} \\sqrt{{1 + [f'(x)]^2}} \\, dx",
            "description": "计算曲线弧长"
        })
        arc = sp.integrate(sp.sqrt(1 + deriv**2), (var, a, b))
        result = sp.simplify(arc)
        formula = "L = \\int_a^b \\sqrt{1 + [f'(x)]^2} dx"

    else:
        result = sp.integrate(expr, (var, a, b))
        formula = "\\int_a^b f(x) dx"

    steps.append({
        "latex": f"\\text{{结果：}}\\quad \\boxed{{{to_latex(result)}}}",
        "description": f"计算完成"
    })

    return {
        "result": to_latex(result),
        "formula_used": formula,
        "steps": steps
    }


def _extract_integral_steps(step_obj: Any, variable: str) -> List[Dict[str, str]]:
    """递归从 manualintegrate 步骤对象中提取步骤"""
    steps = []
    rule_name = type(step_obj).__name__

    rule_descriptions = {
        "URule": "换元积分法",
        "PartsRule": "分部积分法",
        "PartialFractionsRule": "部分分式分解",
        "RewriteRule": "表达式重写",
        "ConstantTimesRule": "常数提取",
        "PowerRule": "幂函数积分",
        "TrigRule": "三角函数积分",
        "ExpRule": "指数函数积分",
        "LogRule": "对数函数积分",
        "ArctanRule": "反正切积分",
        "AlternativeRule": "多次尝试积分",
        "DontChangeRule": "保持表达式不变",
    }

    desc = rule_descriptions.get(rule_name, f"积分步骤：{rule_name}")

    try:
        if hasattr(step_obj, 'integrand'):
            integrand_latex = to_latex(step_obj.integrand, display=False)
            steps.append({
                "latex": f"\\text{{{desc}：}}\\quad {integrand_latex}",
                "description": desc
            })
    except Exception:
        steps.append({
            "latex": f"\\text{{{desc}}}",
            "description": desc
        })

    # 递归处理子步骤
    try:
        if hasattr(step_obj, 'substep') and step_obj.substep:
            steps.extend(_extract_integral_steps(step_obj.substep, variable))
    except Exception:
        pass

    # 多个子步骤
    for attr in ['substeps', '_alternatives']:
        try:
            if hasattr(step_obj, attr):
                sub = getattr(step_obj, attr)
                if isinstance(sub, list):
                    for s in sub:
                        steps.extend(_extract_integral_steps(s, variable))
        except Exception:
            pass

    return steps
