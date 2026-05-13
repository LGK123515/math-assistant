# 高等数学辅助学习平台 - 积分运算路由

from fastapi import APIRouter, HTTPException
from models import ApiResponse, IntegralRequest, DefiniteIntegralRequest
from models import ImproperIntegralRequest, DoubleIntegralRequest, TripleIntegralRequest
from models import IntegralApplicationRequest
from services.integral_service import (
    calculate_indefinite, calculate_definite, calculate_improper,
    calculate_double_integral, calculate_triple_integral,
    calculate_integral_application
)

router = APIRouter(prefix="/api", tags=["积分运算"])


@router.post("/integral/indefinite", response_model=ApiResponse)
async def indefinite_integral_endpoint(req: IntegralRequest):
    """计算不定积分"""
    try:
        result = calculate_indefinite(req.expression, req.variable)
        return ApiResponse(success=True, data=result)
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.post("/integral/definite", response_model=ApiResponse)
async def definite_integral_endpoint(req: DefiniteIntegralRequest):
    """计算定积分"""
    try:
        result = calculate_definite(
            req.expression, req.variable, req.lower, req.upper
        )
        return ApiResponse(success=True, data=result)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.post("/integral/improper", response_model=ApiResponse)
async def improper_integral_endpoint(req: ImproperIntegralRequest):
    """计算反常积分（含敛散性判断）"""
    try:
        result = calculate_improper(
            req.expression, req.variable, req.lower, req.upper
        )
        return ApiResponse(success=True, data=result)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.post("/integral/double", response_model=ApiResponse)
async def double_integral_endpoint(req: DoubleIntegralRequest):
    """计算二重积分"""
    try:
        result = calculate_double_integral(
            req.expression, req.var1, req.var1_lower, req.var1_upper,
            req.var2, req.var2_lower, req.var2_upper
        )
        return ApiResponse(success=True, data=result)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.post("/integral/triple", response_model=ApiResponse)
async def triple_integral_endpoint(req: TripleIntegralRequest):
    """计算三重积分"""
    try:
        result = calculate_triple_integral(
            req.expression, req.var1, req.var1_lower, req.var1_upper,
            req.var2, req.var2_lower, req.var2_upper,
            req.var3, req.var3_lower, req.var3_upper
        )
        return ApiResponse(success=True, data=result)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.post("/integral/application", response_model=ApiResponse)
async def integral_application_endpoint(req: IntegralApplicationRequest):
    """积分应用：面积、体积、弧长"""
    try:
        result = calculate_integral_application(
            req.expression, req.type, req.variable, req.lower, req.upper
        )
        return ApiResponse(success=True, data=result)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
