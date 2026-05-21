import pymysql

def find_and_delete_garbage_news():
    """查找并删除乱码新闻"""
    # 数据库连接配置
    db_config = {
        'host': 'localhost',
        'user': 'root',
        'password': '123456',
        'database': 'news_app',
        'charset': 'utf8mb4'
    }
    
    connection = None
    try:
        # 连接数据库
        connection = pymysql.connect(**db_config)
        cursor = connection.cursor()
        
        # 查询所有新闻
        cursor.execute('SELECT id, title FROM news')
        rows = cursor.fetchall()
        
        garbage_ids = []
        for row in rows:
            news_id, title = row
            # 检查是否包含乱码字符（连续多个问号）
            if '??????' in title or '????????' in title:
                garbage_ids.append(news_id)
                print(f"找到乱码新闻: id={news_id}, title={title}")
        
        if garbage_ids:
            print(f"\n共找到 {len(garbage_ids)} 条乱码新闻，准备删除...")
            
            for news_id in garbage_ids:
                cursor.execute(f'DELETE FROM news WHERE id = {news_id}')
                print(f"已删除乱码新闻: id={news_id}")
            
            connection.commit()
            print(f"\n删除完成！")
        else:
            print("未找到乱码新闻")
            
    except Exception as e:
        print(f"操作失败: {e}")
        if connection:
            connection.rollback()
    finally:
        if connection:
            connection.close()

if __name__ == "__main__":
    find_and_delete_garbage_news()
