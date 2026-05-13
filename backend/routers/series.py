# 高等数学辅助学习平台 - 无穷级数路由

from fastapi import APIRouter, HTTPException
from models import ApiResponse, ConvergenceRequest, PowerSeriesRequest, SeriesExpandRequest
from services.series_service import check_convergence, power_series, series_expand

router = APIRouter(prefix="/api", tags=["无穷级数"])


@router.post("/series/convergence", response_model=ApiResponse)
async def convergence_endpoint(req: ConvergenceRequest):
    """判断常数项级数敛散性"""
    try:
        result = check_convergence(req.general_term, req.index_var, req.test)
        return ApiResponse(success=True, data=result)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.post("/series/power", response_model=ApiResponse)
async def power_series_endpoint(req: PowerSeriesRequest):
    """幂级数收敛域与和函数"""
    try:
        result = power_series(req.expression, req.variable, req.center)
        return ApiResponse(success=True, data=result)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.post("/series/expand", response_model=ApiResponse)
async def series_expand_endpoint(req: SeriesExpandRequest):
    """泰勒/麦克劳林/傅里叶级数展开"""
    try:
        result = series_expand(
            req.expression, req.variable, req.point, req.order, req.expand_type
        )
        return ApiResponse(success=True, data=result)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
