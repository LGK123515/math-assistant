# 高等数学辅助学习平台 - 导数与微分计算服务
# 核心功能：各类求导、偏导、全微分、方向导数、梯度、切线法线

import sympy as sp
from typing import List, Dict, Any
from utils.sympy_utils import safe_sympify, to_latex, to_display_latex, classify_expression


def calculate_derivative(expression: str, variable: str = "x",
                         order: int = 1) -> Dict[str, Any]:
    """计算一阶/高阶导数，含分步推导"""
    steps = []
    var = sp.Symbol(variable)
    expr = safe_sympify(expression)
    expr_latex = to_latex(expr, display=False)

    # 步骤1：显示原函数
    order_str = f"{order}" if order <= 3 else f"{order}"
    if order == 1:
        title = f"\\frac{{d}}{{d{variable}}}({expr_latex})"
    elif order == 2:
        title = f"\\frac{{d^2}}{{d{variable}^2}}({expr_latex})"
    else:
        title = f"\\frac{{d^{order_str}}}{{d{variable}^{order_str}}}({expr_latex})"

    steps.append({
        "latex": title,
        "description": f"计算 {variable} 的 {order} 阶导数"
    })

    # 步骤2：分类并应用求导法则
    expr_type = classify_expression(expr, var)
    steps.append({
        "latex": f"\\text{{函数类型：}}{expr_type}",
        "description": f"识别表达式类型为 {expr_type}，选择对应求导策略"
    })

    # 步骤3：递归展示高阶导数过程
    current = expr
    for i in range(1, order + 1):
        deriv_result = sp.diff(current, var)
        deriv_simplified = sp.simplify(deriv_result)
        if order <= 3 or i == order:  # 只展示低阶的中间步骤
            steps.append({
                "latex": f"\\frac{{d^{i}}}{{d{variable}^{i}}}({expr_latex}) = {to_latex(deriv_simplified, display=False)}" if i > 1 else
                         f"\\frac{{d}}{{d{variable}}}({expr_latex}) = {to_latex(deriv_simplified, display=False)}",
                "description": f"第 {i} 阶导数结果" if i > 1 else "一阶导数结果"
            })
        current = deriv_simplified

    result = sp.diff(expr, var, order)
    result_simplified = sp.simplify(result)
    result_latex = to_latex(result_simplified)

    steps.append({
        "latex": f"\\text{{最终结果：}}\\quad \\boxed{{{result_latex}}}",
        "description": f"{order} 阶导数为 {result_latex}"
    })

    return {
        "result": result_latex,
        "derivative_latex": result_latex,
        "steps": steps
    }


def calculate_implicit_derivative(equation: str, dependent_var: str = "y",
                                  independent_var: str = "x") -> Dict[str, Any]:
    """隐函数求导"""
    steps = []
    x = sp.Symbol(independent_var)
    y = sp.Function(dependent_var)(x)
    y_sym = sp.Symbol(dependent_var)

    eq = safe_sympify(equation.replace(dependent_var, "y_sym"))
    # 将 y 视为 x 的函数进行隐函数求导
    # 使用 idiff 方法
    eq_sym = safe_sympify(equation)
    x_sym = sp.Symbol(independent_var)
    y_sym2 = sp.Symbol(dependent_var)

    steps.append({
        "latex": f"\\text{{隐函数方程：}}\\quad {to_latex(eq_sym, display=False)} = 0",
        "description": f"对隐函数方程关于 {independent_var} 求导"
    })

    # 使用 SymPy 的 idiff
    dy_dx = sp.idiff(eq_sym, y_sym2, x_sym)
    dy_dx_simplified = sp.simplify(dy_dx)
    dy_dx_latex = to_latex(dy_dx_simplified)

    steps.append({
        "latex": f"\\frac{{d{dependent_var}}}{{d{independent_var}}} = {dy_dx_latex}",
        "description": f"隐函数求导结果"
    })

    # 尝试求二阶导
    try:
        # 对 dy/dx 再次求导，将 y 视为 x 的函数
        d2y_dx2 = sp.diff(dy_dx, x_sym)
        # 用 dy/dx 替换
        d2y_dx2 = d2y_dx2.subs(sp.Derivative(y_sym2, x_sym), dy_dx)
        d2y_dx2_simplified = sp.simplify(d2y_dx2)
        steps.append({
            "latex": f"\\frac{{d^2{dependent_var}}}{{d{independent_var}^2}} = {to_latex(d2y_dx2_simplified)}",
            "description": "二阶导数结果"
        })
    except Exception:
        d2y_dx2_simplified = None

    return {
        "result": dy_dx_latex,
        "second_derivative": to_latex(d2y_dx2_simplified) if d2y_dx2_simplified else None,
        "steps": steps
    }


def calculate_parametric_derivative(x_expr: str, y_expr: str,
                                    parameter: str = "t") -> Dict[str, Any]:
    """参数方程求导"""
    steps = []
    t = sp.Symbol(parameter)

    x = safe_sympify(x_expr)
    y = safe_sympify(y_expr)

    steps.append({
        "latex": f"\\begin{{cases}} x = {to_latex(x, False)} \\\\ y = {to_latex(y, False)} \\end{{cases}}",
        "description": f"参数方程，参数为 {parameter}"
    })

    dx_dt = sp.diff(x, t)
    dy_dt = sp.diff(y, t)

    steps.append({
        "latex": f"\\frac{{dx}}{{d{parameter}}} = {to_latex(dx_dt, False)},\\quad "
                 f"\\frac{{dy}}{{d{parameter}}} = {to_latex(dy_dt, False)}",
        "description": "分别对参数求导"
    })

    dy_dx = sp.simplify(dy_dt / dx_dt)
    steps.append({
        "latex": f"\\frac{{dy}}{{dx}} = \\frac{{dy/d{parameter}}}{{dx/d{parameter}}} = {to_latex(dy_dx)}",
        "description": "一阶导数：dy/dx = (dy/dt)/(dx/dt)"
    })

    # 二阶导数
    d2y_dx2 = sp.simplify(sp.diff(dy_dx, t) / dx_dt)
    steps.append({
        "latex": f"\\frac{{d^2y}}{{dx^2}} = \\frac{{d(dy/dx)/d{parameter}}}{{dx/d{parameter}}} = {to_latex(d2y_dx2)}",
        "description": "二阶导数"
    })

    return {
        "dy_dx": to_latex(dy_dx),
        "d2y_dx2": to_latex(d2y_dx2),
        "steps": steps
    }


def calculate_partial_derivative(expression: str,
                                 variables: List[str]) -> Dict[str, Any]:
    """计算偏导数与全微分"""
    steps = []
    syms = [sp.Symbol(v) for v in variables]
    expr = safe_sympify(expression)
    expr_latex = to_latex(expr, display=False)

    steps.append({
        "latex": f"f({', '.join(variables)}) = {expr_latex}",
        "description": "多元函数"
    })

    partials = {}
    for sym in syms:
        partial = sp.simplify(sp.diff(expr, sym))
        partials[str(sym)] = to_latex(partial)
        steps.append({
            "latex": f"\\frac{{\\partial f}}{{\\partial {sym}}} = {to_latex(partial)}",
            "description": f"对 {sym} 求偏导数"
        })

    # 全微分
    total_diff_terms = []
    for sym in syms:
        partial = sp.diff(expr, sym)
        total_diff_terms.append(
            f"{to_latex(partial, False)} \\, d{sym}"
        )
    total_diff_str = " + ".join(total_diff_terms)
    steps.append({
        "latex": f"df = {total_diff_str}",
        "description": "全微分"
    })

    return {
        "partials": partials,
        "total_diff": total_diff_str,
        "steps": steps
    }


def calculate_directional_derivative(expression: str, point: List[float],
                                     direction_vector: List[float]) -> Dict[str, Any]:
    """计算方向导数与梯度"""
    steps = []
    syms = [sp.Symbol(f"x{i+1}") for i in range(len(point))]
    expr = safe_sympify(expression)

    # 计算梯度
    grad = []
    grad_components = []
    for sym in syms:
        partial = sp.diff(expr, sym)
        val = float(sp.N(partial.subs(dict(zip(syms, point)))))
        grad.append(val)
        grad_components.append(to_latex(partial, display=False))

    grad_str = ", ".join(grad_components)
    steps.append({
        "latex": f"\\nabla f = \\left({grad_str}\\right)",
        "description": "计算梯度向量"
    })

    # 归一化方向向量
    import math
    norm = math.sqrt(sum(d*d for d in direction_vector))
    unit_dir = [d / norm for d in direction_vector]

    # 方向导数 = 梯度 · 单位方向向量
    dir_deriv = sum(g * d for g, d in zip(grad, unit_dir))
    steps.append({
        "latex": f"D_{{\\vec{{u}}}}f|_{{\\text{{点}}}} = \\nabla f \\cdot "
                 f"\\vec{{u}} = {dir_deriv:.6f}",
        "description": f"方向导数 = 梯度 · 单位方向向量 = {dir_deriv:.6f}"
    })

    return {
        "result": f"{dir_deriv:.6f}",
        "gradient": {str(sym): grad[i] for i, sym in enumerate(syms)},
        "steps": steps
    }


def calculate_tangent_normal(expression: str, variable: str = "x",
                             x0: float = 0) -> Dict[str, Any]:
    """计算切线和法线方程"""
    steps = []
    var = sp.Symbol(variable)
    expr = safe_sympify(expression)

    # 计算函数值和导数
    y0 = float(sp.N(expr.subs(var, x0)))
    deriv = sp.diff(expr, var)
    slope = float(sp.N(deriv.subs(var, x0)))

    steps.append({
        "latex": f"f({x0}) = {y0:.4f}, \\quad f'({x0}) = {slope:.4f}",
        "description": f"计算切点坐标 ({x0}, {y0:.4f}) 和斜率 {slope:.4f}"
    })

    # 切线方程：y - y0 = f'(x0) * (x - x0)
    tangent = f"y = {slope:.4f}(x - {x0}) + {y0:.4f}"
    steps.append({
        "latex": f"\\text{{切线方程：}}\\quad y - {y0:.4f} = {slope:.4f}(x - {x0})",
        "description": f"切线方程：{tangent}"
    })

    # 法线方程：y - y0 = -1/f'(x0) * (x - x0)
    if abs(slope) > 1e-12:
        normal_slope = -1 / slope
        normal = f"y = {normal_slope:.4f}(x - {x0}) + {y0:.4f}"
        steps.append({
            "latex": f"\\text{{法线方程：}}\\quad y - {y0:.4f} = {normal_slope:.4f}(x - {x0})",
            "description": f"法线方程：{normal}（法线斜率 = -1/切线斜率）"
        })
    else:
        normal = f"x = {x0}"
        normal_slope = None
        steps.append({
            "latex": f"\\text{{法线方程：}}\\quad x = {x0}",
            "description": "斜率为0时，法线为竖直线"
        })

    return {
        "tangent_eq": tangent,
        "normal_eq": normal,
        "point": {"x": x0, "y": y0},
        "slope": slope,
        "normal_slope": normal_slope,
        "steps": steps
    }
