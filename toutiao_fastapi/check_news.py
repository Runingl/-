import pymysql

def check_all_news():
    """查看所有新闻"""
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
        
        cursor.execute('SELECT id, title, author FROM news ORDER BY id LIMIT 10')
        rows = cursor.fetchall()
        
        print("前10条新闻：")
        for row in rows:
            news_id, title, author = row
            print(f"ID: {news_id}, 标题: {title}, 作者: {author}")
            
    except Exception as e:
        print(f"操作失败: {e}")
    finally:
        if connection:
            connection.close()

if __name__ == "__main__":
    check_all_news()
