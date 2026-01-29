import sys
import os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from app.core.database import db_connection, fetch_one

def test_database_connection():
    try:
        with db_connection() as conn:
            print("数据库连接成功！")
            print(f"数据库版本: {conn.server_version}")
            
        result = fetch_one("SELECT COUNT(*) as count FROM users")
        print(f"users 表记录数: {result['count']}")
        
        result = fetch_one("SELECT COUNT(*) as count FROM projects")
        print(f"projects 表记录数: {result['count']}")
        
        print("\n数据库验证完成！")
        
    except Exception as e:
        print(f"数据库连接失败: {e}")
        raise

if __name__ == "__main__":
    test_database_connection()
