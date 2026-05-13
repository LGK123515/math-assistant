# 高等数学辅助学习平台 - Pydantic 数据模型
# 定义所有请求/响应的数据结构

from pydantic import BaseModel
from typing import Optional, List, Any


# ===== 统一响应模型 =====
class ApiResponse(BaseModel):
    success: bool
    data: Optional[Any] = None
    error: Optional[str] = None


# ===== 极限计算 =====
class LimitRequest(BaseModel):
    expression: str          # 表达式，如 "sin(x)/x"
    variable: str = "x"      # 变量
    point: str = "0"         # 趋近点，如 "0", "oo", "-oo"
    direction: str = "+"     # 方向："+" 双侧, "left" 左极限, "right" 右极限


class MultiVariableLimitRequest(BaseModel):
    expression: str
    variables: List[str] = ["x", "y"]
    point: List[float] = [0.0, 0.0]


# ===== 导数与微分 =====
class DerivativeRequest(BaseModel):
    expression: str
    variable: str = "x"
    order: int = 1           # 阶数，默认1阶


class ImplicitDerivativeRequest(BaseModel):
    equation: str            # 隐函数方程，如 "x**2 + y**2 - 1"
    dependent_var: str = "y"
    independent_var: str = "x"


class ParametricDerivativeRequest(BaseModel):
    x_expr: str
    y_expr: str
    parameter: str = "t"


class PartialDerivativeRequest(BaseModel):
    expression: str
    variables: List[str] = ["x", "y"]


class DirectionalDerivativeRequest(BaseModel):
    expression: str
    point: List[float]       # 求导点
    direction_vector: List[float]  # 方向向量


class TangentNormalRequest(BaseModel):
    expression: str
    variable: str = "x"
    x0: float                # 切点横坐标


# ===== 积分运算 =====
class IntegralRequest(BaseModel):
    expression: str
    variable: str = "x"


class DefiniteIntegralRequest(BaseModel):
    expression: str
    variable: str = "x"
    lower: str = "0"         # 下限
    upper: str = "1"         # 上限


class ImproperIntegralRequest(BaseModel):
    expression: str
    variable: str = "x"
    lower: str = "-oo"
    upper: str = "oo"


class DoubleIntegralRequest(BaseModel):
    expression: str
    var1: str = "x"
    var1_lower: str = "0"
    var1_upper: str = "1"
    var2: str = "y"
    var2_lower: str = "0"
    var2_upper: str = "1"


class TripleIntegralRequest(BaseModel):
    expression: str
    var1: str = "x"
    var1_lower: str = "0"
    var1_upper: str = "1"
    var2: str = "y"
    var2_lower: str = "0"
    var2_upper: str = "1"
    var3: str = "z"
    var3_lower: str = "0"
    var3_upper: str = "1"


class IntegralApplicationRequest(BaseModel):
    expression: str
    type: str                # "area", "volume", "arc_length"
    variable: str = "x"
    lower: str = "0"
    upper: str = "1"


# ===== 无穷级数 =====
class ConvergenceRequest(BaseModel):
    general_term: str        # 通项表达式
    index_var: str = "n"     # 指标变量
    test: str = "auto"       # 判别法：auto/ratio/root/comparison/leibniz


class PowerSeriesRequest(BaseModel):
    expression: str          # 幂级数表达式
    variable: str = "x"
    center: str = "0"        # 中心点


class SeriesExpandRequest(BaseModel):
    expression: str          # 要展开的函数
    variable: str = "x"
    point: str = "0"         # 展开点
    order: int = 6           # 展开阶数
    expand_type: str = "taylor"  # taylor/maclaurin/fourier


# ===== 微分方程 =====
class FirstOrderODERequest(BaseModel):
    equation: str            # 如 "Derivative(y(x), x) - y(x) - x"
    indep_var: str = "x"
    dep_var: str = "y"
    ode_type: str = "auto"   # separable/homogeneous/linear/auto


class HigherOrderODERequest(BaseModel):
    equation: str
    indep_var: str = "x"
    dep_var: str = "y"


# ===== 函数绘图 =====
class PlotRequest(BaseModel):
    expressions: List[str]   # 函数表达式列表
    x_range: List[float] = [-10, 10]
    y_range: List[float] = [-10, 10]
    plot_type: str = "explicit"  # explicit/implicit/parametric/polar
    param_range: Optional[List[float]] = None  # 参数范围
    show_grid: bool = True


# ===== 公式手册 =====
class FormulaSearchRequest(BaseModel):
    category: Optional[str] = None
    search: Optional[str] = None
    page: int = 1
    size: int = 20


class FavoriteRequest(BaseModel):
    formula_id: str


# ===== 计算历史 =====
class HistoryCreateRequest(BaseModel):
    category: str
    input_expression: str
    input_params: Optional[str] = None
    output_result: str
    output_steps: Optional[str] = None


class HistorySearchRequest(BaseModel):
    category: Optional[str] = None
    page: int = 1
    size: int = 20


# ===== 错题本 =====
class NotebookCreateRequest(BaseModel):
    title: str
    category: str
    problem: str
    error_reason: Optional[str] = None
    correct_solution: Optional[str] = None
    tags: Optional[str] = "[]"


class NotebookUpdateRequest(BaseModel):
    title: Optional[str] = None
    category: Optional[str] = None
    problem: Optional[str] = None
    error_reason: Optional[str] = None
    correct_solution: Optional[str] = None
    tags: Optional[str] = None


# ===== 设置 =====
class SettingsUpdateRequest(BaseModel):
    theme: Optional[str] = None
    font_size: Optional[str] = None
    formula_font_size: Optional[str] = None
