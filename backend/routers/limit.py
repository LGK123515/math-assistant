# 高等数学辅助学习平台 - 极限计算路由

from fastapi import APIRouter, HTTPException
from models import ApiResponse, LimitRequest, MultiVariableLimitRequest
from services.limit_service import calculate_limit, calculate_multivariable_limit

router = APIRouter(prefix="/api", tags=["极限计算"])


@router.post("/limit", response_model=ApiResponse)
async def limit_endpoint(req: LimitRequest):
    """计算一元函数极限"""
    try:
        result = calculate_limit(
            expression=req.expression,
            variable=req.variable,
            point=req.point,
            direction=req.direction
        )
        return ApiResponse(success=True, data=result)
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"计算失败：{str(e)}")


@router.post("/multivariable-limit", response_model=ApiResponse)
async def multivariable_limit_endpoint(req: MultiVariableLimitRequest):
    """计算多元函数极限"""
    try:
        result = calculate_multivariable_limit(
            expression=req.expression,
            variables=req.variables,
            point=req.point
        )
        return ApiResponse(success=True, data=result)
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"计算失败：{str(e)}")
