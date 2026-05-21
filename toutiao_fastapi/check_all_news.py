import pymysql

def check_all_news():
    """查看所有新闻并检查乱码"""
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
        
        cursor.execute('SELECT id, title, author FROM news ORDER BY id')
        rows = cursor.fetchall()
        
        print("Total news:", len(rows))
        print("=" * 60)
        
        garbage_ids = []
        for row in rows:
            news_id, title, author = row
            # 检查乱码（连续问号）
            if '??????' in title:
                garbage_ids.append(news_id)
                print("Garbage - ID:", news_id, ", Title:", title)
        
        print("=" * 60)
        print("Garbage count:", len(garbage_ids))
        
        if garbage_ids:
            print("Garbage IDs:", garbage_ids)
            
    except Exception as e:
        print("Error:", str(e))
    finally:
        if connection:
            connection.close()

if __name__ == "__main__":
    check_all_news()
