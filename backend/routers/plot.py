# 高等数学辅助学习平台 - 函数绘图路由

from fastapi import APIRouter, HTTPException
from models import ApiResponse, PlotRequest
from services.plot_service import generate_plot_data

router = APIRouter(prefix="/api", tags=["函数绘图"])


@router.post("/plot/data", response_model=ApiResponse)
async def plot_data_endpoint(req: PlotRequest):
    """生成函数图像数据"""
    try:
        param_range = req.param_range if req.param_range else None
        result = generate_plot_data(
            expressions=req.expressions,
            x_range=req.x_range,
            y_range=req.y_range,
            plot_type=req.plot_type,
            param_range=param_range,
            show_grid=req.show_grid
        )
        return ApiResponse(success=True, data=result)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
