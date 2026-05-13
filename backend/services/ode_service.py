# 高等数学辅助学习平台 - 微分方程求解服务
# 核心功能：一阶/高阶ODE求解，通解/特解推导

import sympy as sp
from typing import Dict, Any
from utils.sympy_utils import safe_sympify, to_latex


def solve_first_order_ode(equation: str, indep_var: str = "x",
                          dep_var: str = "y",
                          ode_type: str = "auto") -> Dict[str, Any]:
    """求解一阶微分方程"""
    steps = []
    x = sp.Symbol(indep_var)
    y = sp.Function(dep_var)(x)
    y_sym = sp.Symbol(dep_var)

    # 将方程解析为 SymPy 表达式
    eq_str = equation

    # 处理 dy/dx 的表示
    # 支持 f(x) 或 y 两种表示
    eq_str = eq_str.replace(f"Derivative({dep_var}({indep_var}), {indep_var})",
                            f"Derivative({dep_var}({indep_var}), {indep_var})")

    steps.append({
        "latex": f"\\text{{一阶微分方程：}}\\quad {eq_str}",
        "description": f"求解一阶微分方程"
    })

    # 使用 SymPy dsolve
    try:
        # 尝试多种方式解析方程
        eq_formatted = eq_str
        # 将 y' 转为 Derivative(y(x), x)
        eq_formatted = eq_formatted.replace(f"{dep_var}'",
                                            f"Derivative({dep_var}({indep_var}), {indep_var})")

        orig_eq = sp.sympify(eq_formatted)

        # 为 dsolve 准备方程：将所有表达式移到一侧 = 0
        if isinstance(orig_eq, sp.Equality):
            eq_for_solve = orig_eq.lhs - orig_eq.rhs
        else:
            eq_for_solve = orig_eq

        # 分类方程
        classification = sp.classify_ode(eq_for_solve, y)
        steps.append({
            "latex": f"\\text{{方程分类：}}{', '.join(list(classification)[:3])}",
            "description": f"SymPy 识别的方程类型"
        })

        # 根据分类展示求解策略
        if "separable" in classification:
            steps.append({
                "latex": "\\text{可分离变量型：分离变量后分别积分}",
                "description": "分离变量法"
            })
        elif "1st_linear" in classification:
            steps.append({
                "latex": "\\text{一阶线性型：使用积分因子法} \\quad \\mu(x) = e^{\\int P(x)dx}",
                "description": "一阶线性微分方程，使用积分因子法"
            })
        elif "homogeneous" in classification:
            steps.append({
                "latex": "\\text{齐次型：令 } u = \\frac{y}{x}",
                "description": "齐次方程，通过变量替换转化为可分离变量型"
            })

        # 求解
        solution = sp.dsolve(eq_for_solve, y)
        steps.append({
            "latex": f"\\text{{通解：}}\\quad {to_latex(solution)}",
            "description": "一阶微分方程通解"
        })

        # 提取解的具体形式
        if hasattr(solution, 'rhs'):
            sol_expr = solution.rhs
        else:
            sol_expr = solution

        return {
            "general_solution": to_latex(solution),
            "particular_solution": None,
            "classification": list(classification)[:5] if classification else [],
            "steps": steps
        }

    except Exception as e:
        # 备用方案：手动尝试可分离变量
        steps.append({
            "latex": f"\\text{{SymPy直接求解失败，尝试手动方法...}}",
            "description": "尝试手动分离变量"
        })
        try:
            # 简单可分离情况: dy/dx = f(x) * g(y)
            # 这里做简化处理
            y = sp.Symbol(dep_var)
            x = sp.Symbol(indep_var)
            eq = safe_sympify(equation)

            solution = sp.dsolve(sp.Eq(sp.Derivative(y, x), eq), y)
            return {
                "general_solution": to_latex(solution),
                "particular_solution": None,
                "classification": ["manual_separable"],
                "steps": steps
            }
        except Exception as e2:
            return {
                "general_solution": f"求解失败：{str(e)}",
                "particular_solution": None,
                "classification": [],
                "steps": steps,
                "error": str(e)
            }


def solve_higher_order_ode(equation: str, indep_var: str = "x",
                           dep_var: str = "y") -> Dict[str, Any]:
    """求解高阶（二阶及以上）常系数线性微分方程"""
    steps = []
    x = sp.Symbol(indep_var)
    y = sp.Function(dep_var)(x)

    steps.append({
        "latex": f"\\text{{高阶微分方程：}}\\quad {equation}",
        "description": "求解高阶微分方程"
    })

    try:
        # 处理方程格式
        eq_formatted = equation
        eq_formatted = eq_formatted.replace(f"{dep_var}''",
                                            f"Derivative({dep_var}({indep_var}), {indep_var}, 2)")
        eq_formatted = eq_formatted.replace(f"{dep_var}'",
                                            f"Derivative({dep_var}({indep_var}), {indep_var})")

        orig_eq = sp.sympify(eq_formatted)
        if isinstance(orig_eq, sp.Equality):
            eq_for_solve = orig_eq.lhs - orig_eq.rhs
        else:
            eq_for_solve = orig_eq

        # 分类
        classification = sp.classify_ode(eq_for_solve, y)

        # 检测是否为常系数线性方程
        if "nth_linear_constant_coeff_homogeneous" in classification:
            steps.append({
                "latex": "\\text{常系数齐次线性微分方程}",
                "description": "二阶常系数齐次线性方程，使用特征方程法"
            })
            steps.append({
                "latex": "\\text{特征方程：}\\quad r^2 + pr + q = 0",
                "description": "设 y = e^{rx}，代入得特征方程"
            })

        elif "nth_linear_constant_coeff_undetermined_coefficients" in classification:
            steps.append({
                "latex": "\\text{常系数非齐次线性微分方程}",
                "description": "先求齐次通解，再求非齐次特解（待定系数法）"
            })

        # 求解
        solution = sp.dsolve(eq_for_solve, y)

        if hasattr(solution, 'rhs'):
            sol_expr = solution.rhs
        else:
            sol_expr = solution

        steps.append({
            "latex": f"\\text{{通解：}}\\quad {to_latex(solution)}",
            "description": "微分方程通解"
        })

        # 尝试提取特征方程信息
        char_eq_info = ""
        try:
            # 对于常系数方程，尝试提取特征方程根
            if "nth_linear_constant_coeff_homogeneous" in classification:
                ode_obj = sp.ode.classify_ode(eq_for_solve)[0] if classification else None
        except Exception:
            pass

        return {
            "general_solution": to_latex(solution),
            "particular_solution": None,
            "characteristic_eq": char_eq_info if char_eq_info else "见步骤",
            "classification": list(classification)[:5] if classification else [],
            "steps": steps
        }

    except Exception as e:
        return {
            "general_solution": f"求解失败：{str(e)}",
            "particular_solution": None,
            "characteristic_eq": "",
            "classification": [],
            "steps": steps,
            "error": str(e)
        }
