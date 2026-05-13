# 高等数学辅助学习平台 - 错题本路由

from fastapi import APIRouter, HTTPException, Query
from models import ApiResponse
from database import get_db

router = APIRouter(prefix="/api", tags=["错题本"])


@router.get("/notebook", response_model=ApiResponse)
async def get_notebook(category: str = Query(None),
                       page: int = Query(1, ge=1),
                       size: int = Query(50, ge=1, le=200)):
    """获取错题本列表"""
    try:
        conn = get_db()
        cursor = conn.cursor()

        if category:
            cursor.execute(
                "SELECT * FROM error_notebook WHERE category = ? "
                "ORDER BY created_at DESC LIMIT ? OFFSET ?",
                (category, size, (page - 1) * size)
            )
        else:
            cursor.execute(
                "SELECT * FROM error_notebook "
                "ORDER BY created_at DESC LIMIT ? OFFSET ?",
                (size, (page - 1) * size)
            )

        rows = cursor.fetchall()
        items = [dict(row) for row in rows]

        cursor.execute("SELECT COUNT(*) FROM error_notebook"
                       + (f" WHERE category = '{category}'" if category else ""))
        total = cursor.fetchone()[0]
        conn.close()

        return ApiResponse(success=True, data={
            "items": items, "total": total, "page": page, "size": size
        })
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.post("/notebook", response_model=ApiResponse)
async def create_notebook_entry(req: dict):
    """手动添加错题"""
    try:
        conn = get_db()
        cursor = conn.cursor()
        cursor.execute(
            "INSERT INTO error_notebook "
            "(title, category, problem, error_reason, correct_solution, tags) "
            "VALUES (?, ?, ?, ?, ?, ?)",
            (req.get("title"), req.get("category"), req.get("problem"),
             req.get("error_reason", ""), req.get("correct_solution", ""),
             req.get("tags", "[]"))
        )
        conn.commit()
        record_id = cursor.lastrowid
        conn.close()
        return ApiResponse(success=True, data={"id": record_id})
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.put("/notebook/{record_id}", response_model=ApiResponse)
async def update_notebook_entry(record_id: int, req: dict):
    """更新错题"""
    try:
        conn = get_db()
        cursor = conn.cursor()
        updates = []
        params = []
        for field in ["title", "category", "problem", "error_reason",
                       "correct_solution", "tags"]:
            if field in req and req[field] is not None:
                updates.append(f"{field} = ?")
                params.append(req[field])
        if updates:
            params.append(record_id)
            cursor.execute(
                f"UPDATE error_notebook SET {', '.join(updates)} WHERE id = ?",
                params
            )
            conn.commit()
        conn.close()
        return ApiResponse(success=True, data={"updated": True})
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.delete("/notebook/{record_id}", response_model=ApiResponse)
async def delete_notebook_entry(record_id: int):
    """删除单条错题"""
    try:
        conn = get_db()
        cursor = conn.cursor()
        cursor.execute("DELETE FROM error_notebook WHERE id = ?", (record_id,))
        conn.commit()
        conn.close()
        return ApiResponse(success=True, data={"deleted": True})
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
