# 高等数学辅助学习平台 - 计算历史路由

from fastapi import APIRouter, HTTPException, Query
from models import ApiResponse
from database import get_db

router = APIRouter(prefix="/api", tags=["计算历史"])


@router.get("/history", response_model=ApiResponse)
async def get_history(category: str = Query(None),
                      page: int = Query(1, ge=1),
                      size: int = Query(50, ge=1, le=200)):
    """获取计算历史"""
    try:
        conn = get_db()
        cursor = conn.cursor()

        if category:
            cursor.execute(
                "SELECT * FROM calculation_history WHERE category = ? "
                "ORDER BY created_at DESC LIMIT ? OFFSET ?",
                (category, size, (page - 1) * size)
            )
        else:
            cursor.execute(
                "SELECT * FROM calculation_history "
                "ORDER BY created_at DESC LIMIT ? OFFSET ?",
                (size, (page - 1) * size)
            )

        rows = cursor.fetchall()
        items = [dict(row) for row in rows]

        # 统计总数
        if category:
            cursor.execute(
                "SELECT COUNT(*) FROM calculation_history WHERE category = ?",
                (category,)
            )
        else:
            cursor.execute("SELECT COUNT(*) FROM calculation_history")
        total = cursor.fetchone()[0]

        conn.close()

        return ApiResponse(success=True, data={
            "items": items,
            "total": total,
            "page": page,
            "size": size
        })
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.post("/history", response_model=ApiResponse)
async def create_history(req: dict):
    """保存一条计算记录"""
    try:
        conn = get_db()
        cursor = conn.cursor()
        cursor.execute(
            "INSERT INTO calculation_history "
            "(category, input_expression, input_params, output_result, output_steps) "
            "VALUES (?, ?, ?, ?, ?)",
            (req.get("category"), req.get("input_expression"),
             req.get("input_params"), req.get("output_result"),
             req.get("output_steps"))
        )
        conn.commit()
        record_id = cursor.lastrowid
        conn.close()

        return ApiResponse(success=True, data={"id": record_id})
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.delete("/history/{record_id}", response_model=ApiResponse)
async def delete_history(record_id: int):
    """删除单条计算记录"""
    try:
        conn = get_db()
        cursor = conn.cursor()
        cursor.execute("DELETE FROM calculation_history WHERE id = ?", (record_id,))
        conn.commit()
        conn.close()
        return ApiResponse(success=True, data={"deleted": True})
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.delete("/history", response_model=ApiResponse)
async def clear_history():
    """清空全部计算历史"""
    try:
        conn = get_db()
        cursor = conn.cursor()
        cursor.execute("DELETE FROM calculation_history")
        conn.commit()
        conn.close()
        return ApiResponse(success=True, data={"cleared": True})
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
