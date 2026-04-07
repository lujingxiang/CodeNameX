import os
import sqlite3

def connect():
    # 连接上一级路径下，DB/CodeNameX.db，这是SQLite数据库
    db_path = 'D:/App_data/CodeNameX/backend/DB/CodeNameX.db'
    conn = sqlite3.connect(db_path)
    return conn

# 数据格式为 (ID, Chinese_Name, English_Name)
# ID 主键自动增长
# Chinese_Name 中文名
# English_Name 英文名
def insert(chinese_name, english_name):
    conn = connect()
    c = conn.cursor()

    # 查询是否已有该英文名
    c.execute("SELECT 1 FROM Chinese_English_Library WHERE English_Name = ?", (english_name,))
    exists = c.fetchone()

    if not exists:
        c.execute(
            "INSERT INTO Chinese_English_Library (Chinese_Name, English_Name) VALUES (?, ?)",
            (chinese_name, english_name)
        )
        conn.commit()
        print(f"英文名 '{english_name}' 插入成功。")
    else:
        print(f"英文名 '{english_name}' 已存在，未插入。")

    conn.close()


def fetch_english_name(chinese_name):
    conn = connect()
    c = conn.cursor()

    # 查询对应的英文名
    c.execute("SELECT English_Name FROM Chinese_English_Library WHERE Chinese_Name = ?", (chinese_name,))
    result = c.fetchone()

    conn.close()

    if result:
        return result[0]
    else:
        return ""
