# 高等数学辅助学习平台 - 设置路由

from fastapi import APIRouter, HTTPException
from models import ApiResponse
from database import get_db

router = APIRouter(prefix="/api", tags=["设置"])


@router.get("/settings", response_model=ApiResponse)
async def get_settings():
    """获取用户设置"""
    try:
        conn = get_db()
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM user_settings WHERE id = 1")
        row = cursor.fetchone()
        conn.close()

        if row:
            return ApiResponse(success=True, data=dict(row))
        else:
            defaults = {
                "theme": "light",
                "font_size": "medium",
                "formula_font_size": "medium"
            }
            return ApiResponse(success=True, data=defaults)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.put("/settings", response_model=ApiResponse)
async def update_settings(req: dict):
    """更新用户设置"""
    try:
        conn = get_db()
        cursor = conn.cursor()

        updates = []
        params = []
        for field in ["theme", "font_size", "formula_font_size"]:
            if field in req and req[field] is not None:
                updates.append(f"{field} = ?")
                params.append(req[field])

        if updates:
            params.append(1)
            cursor.execute(
                "UPDATE user_settings SET "
                + ", ".join(updates)
                + ", updated_at = datetime('now','localtime') WHERE id = ?",
                params
            )
            conn.commit()

        conn.close()
        return ApiResponse(success=True, data={"updated": True})
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
