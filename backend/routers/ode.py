# 高等数学辅助学习平台 - 微分方程路由

from fastapi import APIRouter, HTTPException
from models import ApiResponse, FirstOrderODERequest, HigherOrderODERequest
from services.ode_service import solve_first_order_ode, solve_higher_order_ode

router = APIRouter(prefix="/api", tags=["微分方程"])


@router.post("/ode/first-order", response_model=ApiResponse)
async def first_order_ode_endpoint(req: FirstOrderODERequest):
    """求解一阶微分方程"""
    try:
        result = solve_first_order_ode(
            req.equation, req.indep_var, req.dep_var, req.ode_type
        )
        return ApiResponse(success=True, data=result)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.post("/ode/higher-order", response_model=ApiResponse)
async def higher_order_ode_endpoint(req: HigherOrderODERequest):
    """求解高阶微分方程"""
    try:
        result = solve_higher_order_ode(
            req.equation, req.indep_var, req.dep_var
        )
        return ApiResponse(success=True, data=result)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
