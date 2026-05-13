# 高等数学辅助学习平台 - 导数与微分路由

from fastapi import APIRouter, HTTPException
from models import ApiResponse, DerivativeRequest, ImplicitDerivativeRequest
from models import ParametricDerivativeRequest, PartialDerivativeRequest
from models import DirectionalDerivativeRequest, TangentNormalRequest
from services.derivative_service import (
    calculate_derivative, calculate_implicit_derivative,
    calculate_parametric_derivative, calculate_partial_derivative,
    calculate_directional_derivative, calculate_tangent_normal
)

router = APIRouter(prefix="/api", tags=["导数与微分"])


@router.post("/derivative", response_model=ApiResponse)
async def derivative_endpoint(req: DerivativeRequest):
    """求函数的n阶导数"""
    try:
        result = calculate_derivative(req.expression, req.variable, req.order)
        return ApiResponse(success=True, data=result)
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.post("/derivative/implicit", response_model=ApiResponse)
async def implicit_derivative_endpoint(req: ImplicitDerivativeRequest):
    """隐函数求导"""
    try:
        result = calculate_implicit_derivative(
            req.equation, req.dependent_var, req.independent_var
        )
        return ApiResponse(success=True, data=result)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.post("/derivative/parametric", response_model=ApiResponse)
async def parametric_derivative_endpoint(req: ParametricDerivativeRequest):
    """参数方程求导"""
    try:
        result = calculate_parametric_derivative(
            req.x_expr, req.y_expr, req.parameter
        )
        return ApiResponse(success=True, data=result)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.post("/derivative/partial", response_model=ApiResponse)
async def partial_derivative_endpoint(req: PartialDerivativeRequest):
    """偏导数与全微分"""
    try:
        result = calculate_partial_derivative(req.expression, req.variables)
        return ApiResponse(success=True, data=result)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.post("/derivative/directional", response_model=ApiResponse)
async def directional_derivative_endpoint(req: DirectionalDerivativeRequest):
    """方向导数与梯度"""
    try:
        result = calculate_directional_derivative(
            req.expression, req.point, req.direction_vector
        )
        return ApiResponse(success=True, data=result)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.post("/tangent-normal", response_model=ApiResponse)
async def tangent_normal_endpoint(req: TangentNormalRequest):
    """求切线方程和法线方程"""
    try:
        result = calculate_tangent_normal(req.expression, req.variable, req.x0)
        return ApiResponse(success=True, data=result)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
