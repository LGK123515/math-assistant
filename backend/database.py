# 高等数学辅助学习平台 - SQLite 数据库初始化
# 使用 sqlite3 标准库，零额外依赖

import sqlite3
import os
import config


def _get_db_path():
    return config.DATABASE_PATH


def get_db() -> sqlite3.Connection:
    """获取数据库连接，开启行工厂模式"""
    db_path = config.DATABASE_PATH
    os.makedirs(os.path.dirname(db_path), exist_ok=True)
    conn = sqlite3.connect(db_path)
    conn.row_factory = sqlite3.Row
    conn.execute("PRAGMA journal_mode=WAL")  # 提升并发读取性能
    conn.execute("PRAGMA foreign_keys=ON")
    return conn


def init_db():
    """初始化数据库表结构，首次运行时自动创建"""
    conn = get_db()
    cursor = conn.cursor()

    # 表1: 计算历史（自动保存所有计算记录）
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS calculation_history (
            id              INTEGER PRIMARY KEY AUTOINCREMENT,
            category        TEXT    NOT NULL,
            input_expression TEXT   NOT NULL,
            input_params    TEXT,
            output_result   TEXT    NOT NULL,
            output_steps    TEXT,
            is_error        INTEGER DEFAULT 0,
            created_at      TEXT    DEFAULT (datetime('now','localtime'))
        )
    """)
    cursor.execute(
        "CREATE INDEX IF NOT EXISTS idx_history_category ON calculation_history(category)"
    )
    cursor.execute(
        "CREATE INDEX IF NOT EXISTS idx_history_created ON calculation_history(created_at DESC)"
    )

    # 表2: 错题本（手动添加，含错误原因和正确解法）
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS error_notebook (
            id              INTEGER PRIMARY KEY AUTOINCREMENT,
            title           TEXT    NOT NULL,
            category        TEXT    NOT NULL,
            problem         TEXT    NOT NULL,
            error_reason    TEXT,
            correct_solution TEXT,
            tags            TEXT    DEFAULT '[]',
            created_at      TEXT    DEFAULT (datetime('now','localtime'))
        )
    """)

    # 表3: 公式收藏
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS formula_favorites (
            id          INTEGER PRIMARY KEY AUTOINCREMENT,
            formula_id  TEXT    NOT NULL UNIQUE,
            created_at  TEXT    DEFAULT (datetime('now','localtime'))
        )
    """)

    # 表4: 用户设置（单行记录，应用层保证只操作 id=1）
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS user_settings (
            id                  INTEGER PRIMARY KEY AUTOINCREMENT,
            theme               TEXT    DEFAULT 'light',
            font_size           TEXT    DEFAULT 'medium',
            formula_font_size   TEXT    DEFAULT 'medium',
            updated_at          TEXT    DEFAULT (datetime('now','localtime'))
        )
    """)
    cursor.execute(
        "INSERT OR IGNORE INTO user_settings (id, theme, font_size, formula_font_size) "
        "VALUES (1, 'light', 'medium', 'medium')"
    )

    conn.commit()
    conn.close()
