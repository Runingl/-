import redis

def clear_news_cache():
    """清除所有新闻相关缓存"""
    try:
        # 连接Redis
        r = redis.Redis(host='localhost', port=6379, db=0, decode_responses=True)
        
        # 获取所有新闻相关的缓存键
        news_keys = r.keys('news_list:*')
        category_keys = r.keys('news:categories')
        
        all_keys = news_keys + category_keys
        
        if all_keys:
            print(f"找到 {len(all_keys)} 个缓存键:")
            for key in all_keys:
                print(f"  - {key}")
            
            # 删除所有缓存键
            r.delete(*all_keys)
            print(f"\n成功清除 {len(all_keys)} 个缓存键")
        else:
            print("未找到新闻相关缓存")
            
        r.close()
        
    except Exception as e:
        print(f"清除缓存失败: {e}")
        print("可能Redis未启动，缓存功能已自动禁用")

if __name__ == "__main__":
    clear_news_cache()
