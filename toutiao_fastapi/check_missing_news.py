import pymysql

def check_missing_news():
    """检查ID=1和ID=2的新闻是否存在"""
    db_config = {
        'host': 'localhost',
        'user': 'root',
        'password': '123456',
        'database': 'news_app',
        'charset': 'utf8mb4'
    }
    
    connection = None
    try:
        connection = pymysql.connect(**db_config)
        cursor = connection.cursor()
        
        # 检查ID=1和ID=2
        for news_id in [1, 2]:
            cursor.execute(f'SELECT id, title FROM news WHERE id = {news_id}')
            row = cursor.fetchone()
            if row:
                print(f"ID={news_id} 存在: {row[1]}")
            else:
                print(f"ID={news_id} 不存在")
        
        # 检查所有新闻ID是否连续
        cursor.execute('SELECT id FROM news ORDER BY id')
        rows = cursor.fetchall()
        ids = [row[0] for row in rows]
        
        print("\n新闻ID列表（前20个）:")
        print(ids[:20])
        
        # 查找可能的间隙
        expected = 1
        for news_id in sorted(ids):
            if news_id != expected:
                print(f"发现ID间隙: 期望 {expected}, 实际 {news_id}")
                expected = news_id
            expected += 1
            
    except Exception as e:
        print("Error:", str(e))
    finally:
        if connection:
            connection.close()

if __name__ == "__main__":
    check_missing_news()
