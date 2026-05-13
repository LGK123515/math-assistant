# 高等数学辅助学习平台 - 函数绘图服务
# 核心功能：显函数/隐函数/参数方程/极坐标数据采样 + 关键点计算

import sympy as sp
import numpy as np
from typing import List, Dict, Any, Optional
from utils.sympy_utils import safe_sympify, to_latex


def generate_plot_data(expressions: List[str], x_range: List[float],
                       y_range: List[float], plot_type: str = "explicit",
                       param_range: Optional[List[float]] = None,
                       show_grid: bool = True) -> Dict[str, Any]:
    """
    生成绘图数据
    返回 {traces[{x[], y[], name, mode}], key_points[{x, y, label, type}]}
    """
    traces = []
    all_key_points = []
    num_samples = 500

    x_min, x_max = x_range
    y_min, y_max = y_range

    if plot_type == "explicit":
        for expr_str in expressions:
            trace, key_pts = _sample_explicit(expr_str, x_min, x_max, num_samples)
            traces.append(trace)
            all_key_points.extend(key_pts)

    elif plot_type == "implicit":
        for expr_str in expressions:
            trace, key_pts = _sample_implicit(expr_str, x_min, x_max, y_min, y_max)
            traces.append(trace)
            all_key_points.extend(key_pts)

    elif plot_type == "parametric":
        for expr_str in expressions:
            if param_range:
                t_min, t_max = param_range
            else:
                t_min, t_max = 0, 2 * np.pi
            trace, key_pts = _sample_parametric(expr_str, t_min, t_max, num_samples)
            traces.append(trace)
            all_key_points.extend(key_pts)

    elif plot_type == "polar":
        for expr_str in expressions:
            trace, key_pts = _sample_polar(expr_str, num_samples)
            traces.append(trace)
            all_key_points.extend(key_pts)

    return {
        "traces": traces,
        "key_points": all_key_points,
        "layout": {
            "xaxis": {"range": [x_min, x_max], "title": "x"},
            "yaxis": {"range": [y_min, y_max], "title": "y"},
            "showgrid": show_grid
        }
    }


def _sample_explicit(expr_str: str, x_min: float, x_max: float,
                     n: int) -> tuple:
    """对显函数 y=f(x) 采样"""
    var = sp.Symbol('x')
    expr = safe_sympify(expr_str)

    # 用 lambdify 转为 NumPy 函数
    try:
        f = sp.lambdify(var, expr, 'numpy')
        x_vals = np.linspace(x_min, x_max, n)
        y_vals = f(x_vals)

        # 处理无穷和NaN
        y_vals = np.where(np.isfinite(y_vals), y_vals, np.nan)
    except Exception:
        x_vals = np.linspace(x_min, x_max, n)
        y_vals = np.full_like(x_vals, np.nan)

    trace = {
        "x": x_vals.tolist(),
        "y": y_vals.tolist(),
        "name": f"y = {expr_str}",
        "mode": "lines",
        "type": "scatter",
        "line": {"width": 2}
    }

    # 计算关键点
    key_points = _find_key_points_explicit(expr, var, x_min, x_max, expr_str)

    return trace, key_points


def _sample_implicit(expr_str: str, x_min: float, x_max: float,
                     y_min: float, y_max: float) -> tuple:
    """对隐函数 F(x,y)=0 采样"""
    x = sp.Symbol('x')
    y = sp.Symbol('y')

    try:
        expr = safe_sympify(expr_str)

        # 创建网格
        grid_size = 200
        xs = np.linspace(x_min, x_max, grid_size)
        ys = np.linspace(y_min, y_max, grid_size)
        X, Y = np.meshgrid(xs, ys)

        f = sp.lambdify((x, y), expr, 'numpy')
        Z = f(X, Y)

        # 使用matplotlib的contour找零点线
        import matplotlib.pyplot as plt
        fig = plt.figure(figsize=(1, 1))
        cs = plt.contour(X, Y, Z, levels=[0], colors='k')
        plt.close(fig)

        paths = cs.collections[0].get_paths() if cs.collections else []
        all_x, all_y = [], []
        for path in paths:
            vertices = path.vertices
            all_x.extend(vertices[:, 0].tolist())
            all_y.extend(vertices[:, 1].tolist())
            all_x.append(None)  # 断开不同路径
            all_y.append(None)
    except Exception:
        # 降级处理：简单的网格采样
        all_x = []
        all_y = []

    trace = {
        "x": all_x if all_x else [0],
        "y": all_y if all_y else [0],
        "name": f"F(x,y) = {expr_str}",
        "mode": "lines",
        "type": "scatter",
        "line": {"width": 2}
    }

    return trace, []


def _sample_parametric(expr_str: str, t_min: float, t_max: float,
                       n: int) -> tuple:
    """对参数方程采样（expr_str 格式：x(t);y(t)）"""
    t = sp.Symbol('t')
    parts = expr_str.split(';')
    x_expr = safe_sympify(parts[0]) if len(parts) > 0 else t
    y_expr = safe_sympify(parts[1]) if len(parts) > 1 else t

    try:
        fx = sp.lambdify(t, x_expr, 'numpy')
        fy = sp.lambdify(t, y_expr, 'numpy')
        t_vals = np.linspace(t_min, t_max, n)
        x_vals = fx(t_vals)
        y_vals = fy(t_vals)
    except Exception:
        t_vals = np.linspace(t_min, t_max, n)
        x_vals = np.zeros(n)
        y_vals = np.zeros(n)

    trace = {
        "x": x_vals.tolist(),
        "y": y_vals.tolist(),
        "name": f"x(t), y(t)",
        "mode": "lines",
        "type": "scatter",
        "line": {"width": 2}
    }

    return trace, []


def _sample_polar(expr_str: str, n: int) -> tuple:
    """对极坐标 r=f(theta) 采样"""
    theta = sp.Symbol('theta')
    expr = safe_sympify(expr_str)

    try:
        f = sp.lambdify(theta, expr, 'numpy')
        theta_vals = np.linspace(0, 2 * np.pi, n)
        r_vals = f(theta_vals)
        r_vals = np.where(np.isfinite(r_vals), r_vals, 0)
        x_vals = r_vals * np.cos(theta_vals)
        y_vals = r_vals * np.sin(theta_vals)
    except Exception:
        theta_vals = np.linspace(0, 2 * np.pi, n)
        x_vals = np.zeros(n)
        y_vals = np.zeros(n)

    trace = {
        "x": x_vals.tolist(),
        "y": y_vals.tolist(),
        "name": f"r = {expr_str}",
        "mode": "lines",
        "type": "scatter",
        "line": {"width": 2}
    }

    return trace, []


def _find_key_points_explicit(expr: Any, var: sp.Symbol,
                              x_min: float, x_max: float,
                              expr_str: str) -> List[Dict]:
    """查找显函数的关键点：极值点、拐点、渐近线"""
    key_points = []

    try:
        # 极值点（一阶导=0）
        deriv1 = sp.diff(expr, var)
        critical = sp.solve(deriv1, var)

        for cp in critical:
            if cp.is_real:
                cp_float = float(sp.N(cp))
                if x_min <= cp_float <= x_max:
                    y_val = float(sp.N(expr.subs(var, cp)))
                    deriv2 = sp.diff(expr, var, 2)
                    d2 = float(sp.N(deriv2.subs(var, cp)))
                    pt_type = "极小值" if d2 > 0 else "极大值" if d2 < 0 else "拐点候选"

                    key_points.append({
                        "x": cp_float,
                        "y": y_val,
                        "label": f"{pt_type}: ({cp_float:.2f}, {y_val:.2f})",
                        "type": pt_type,
                        "marker": "circle"
                    })

        # 拐点（二阶导=0）
        deriv2 = sp.diff(expr, var, 2)
        inflection = sp.solve(deriv2, var)
        for ip in inflection:
            if ip.is_real:
                ip_float = float(sp.N(ip))
                if x_min <= ip_float <= x_max:
                    # 排除已经在极值点中的
                    already = any(abs(kp["x"] - ip_float) < 1e-6 for kp in key_points)
                    if not already:
                        y_val = float(sp.N(expr.subs(var, ip)))
                        key_points.append({
                            "x": ip_float,
                            "y": y_val,
                            "label": f"拐点: ({ip_float:.2f}, {y_val:.2f})",
                            "type": "拐点",
                            "marker": "triangle-up"
                        })

        # 渐近线检测
        # 水平渐近线
        try:
            h_asymp = sp.limit(expr, var, sp.oo)
            if h_asymp.is_finite:
                key_points.append({
                    "x": x_max,
                    "y": float(sp.N(h_asymp)),
                    "label": f"水平渐近线: y = {float(sp.N(h_asymp)):.4f}",
                    "type": "渐近线",
                    "marker": "line"
                })
        except Exception:
            pass

    except Exception:
        pass

    return key_points
