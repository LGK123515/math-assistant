# 高等数学辅助学习平台 - 公式手册路由

from fastapi import APIRouter, HTTPException, Query
from models import ApiResponse
from services.formula_service import load_formulas, get_all_categories
from database import get_db

router = APIRouter(prefix="/api", tags=["公式手册"])


@router.get("/formulas", response_model=ApiResponse)
async def get_formulas(category: str = Query(None),
                       search: str = Query(None),
                       page: int = Query(1, ge=1),
                       size: int = Query(20, ge=1, le=100)):
    """获取公式列表，支持分类筛选和关键词搜索"""
    try:
        result = load_formulas(category, search, page, size)
        return ApiResponse(success=True, data=result)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.get("/formulas/favorites", response_model=ApiResponse)
async def get_favorites():
    """获取收藏的公式ID列表"""
    try:
        conn = get_db()
        cursor = conn.cursor()
        cursor.execute("SELECT formula_id FROM formula_favorites ORDER BY created_at DESC")
        rows = cursor.fetchall()
        conn.close()
        fav_ids = [row["formula_id"] for row in rows]
        return ApiResponse(success=True, data={"favorites": fav_ids})
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.post("/formulas/favorites", response_model=ApiResponse)
async def add_favorite(req: dict):
    """添加公式到收藏"""
    try:
        conn = get_db()
        cursor = conn.cursor()
        cursor.execute(
            "INSERT OR IGNORE INTO formula_favorites (formula_id) VALUES (?)",
            (req.get("formula_id"),)
        )
        conn.commit()
        conn.close()
        return ApiResponse(success=True, data={"is_favorited": True})
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.delete("/formulas/favorites/{formula_id}", response_model=ApiResponse)
async def remove_favorite(formula_id: str):
    """取消收藏公式"""
    try:
        conn = get_db()
        cursor = conn.cursor()
        cursor.execute("DELETE FROM formula_favorites WHERE formula_id = ?", (formula_id,))
        conn.commit()
        conn.close()
        return ApiResponse(success=True, data={"success": True})
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.get("/formulas/categories", response_model=ApiResponse)
async def get_categories():
    """获取公式分类列表"""
    try:
        cats = get_all_categories()
        return ApiResponse(success=True, data=cats)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
