<script setup>
import { ref, onMounted } from 'vue';
import { useRouter } from 'vue-router';
import { getFavoriteList, removeFavorite, clearFavorite } from '@/api/favorite';

const router = useRouter();

const favoriteList = ref([]);
const loading = ref(false);
const error = ref('');
const page = ref(1);
const pageSize = ref(10);
const hasMore = ref(true);

onMounted(async () => {
  await loadFavoriteList();
});

async function loadFavoriteList() {
  if (!hasMore.value) return;
  
  try {
    loading.value = true;
    const response = await getFavoriteList(page.value, pageSize.value);
    const data = response.data;
    
    if (page.value === 1) {
      favoriteList.value = data.list;
    } else {
      favoriteList.value = [...favoriteList.value, ...data.list];
    }
    
    hasMore.value = data.hasMore;
    page.value++;
  } catch (err) {
    error.value = '获取收藏列表失败';
  } finally {
    loading.value = false;
  }
}

async function handleRemoveFavorite(newsId) {
  try {
    await removeFavorite(newsId);
    favoriteList.value = favoriteList.value.filter(item => item.id !== newsId);
  } catch (err) {
    error.value = '取消收藏失败';
  }
}

async function handleClearFavorite() {
  if (confirm('确定要清空所有收藏吗？')) {
    try {
      await clearFavorite();
      favoriteList.value = [];
    } catch (err) {
      error.value = '清空收藏失败';
    }
  }
}

function goToNewsDetail(newsId) {
  router.push(`/news/detail/${newsId}`);
}

function handleScroll() {
  const scrollTop = document.documentElement.scrollTop || document.body.scrollTop;
  const scrollHeight = document.documentElement.scrollHeight || document.body.scrollHeight;
  const clientHeight = document.documentElement.clientHeight || window.innerHeight;
  
  if (scrollTop + clientHeight >= scrollHeight - 100 && !loading.value && hasMore.value) {
    loadFavoriteList();
  }
}

// 添加滚动事件监听器
window.addEventListener('scroll', handleScroll);
// 组件卸载时移除事件监听器
import { onUnmounted } from 'vue';
onUnmounted(() => {
  window.removeEventListener('scroll', handleScroll);
});
</script>

<template>
  <div class="favorite-container">
    <h2 class="page-title">我的收藏</h2>
    
    <div class="action-bar">
      <button class="clear-btn" @click="handleClearFavorite" v-if="favoriteList.length > 0">
        清空收藏
      </button>
    </div>
    
    <div v-if="error" class="error-message">
      {{ error }}
    </div>
    
    <div class="favorite-list">
      <div 
        v-for="item in favoriteList" 
        :key="item.id"
        class="favorite-item"
      >
        <div class="item-content" @click="goToNewsDetail(item.id)">
          <h3 class="item-title">{{ item.title }}</h3>
          <p class="item-description">{{ item.description }}</p>
          <div class="item-meta">
            <span class="item-author">{{ item.author }}</span>
            <span class="item-time">{{ item.publish_time }}</span>
            <span class="item-favorite-time">收藏于 {{ item.favorite_time }}</span>
          </div>
        </div>
        <div class="item-actions">
          <button class="remove-btn" @click.stop="handleRemoveFavorite(item.id)">
            <el-icon><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1024 1024"><path fill="currentColor" d="M352 144v736h320V144H352zm192 0-48 48h144l-48-48H544z" opacity=".3"></path><path fill="currentColor" d="M160 144v736a32 32 0 0 0 32 32h640a32 32 0 0 0 32-32V144a32 32 0 0 0-32-32H192a32 32 0 0 0-32 32zm48 0h608v736H208V144zM416 192l48 48H720l-48-48H416z"></path></svg></el-icon>
            取消收藏
          </button>
        </div>
      </div>
      
      <div v-if="loading" class="loading">
        <el-icon><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1024 1024"><path fill="currentColor" d="M512 64a448 448 0 1 1 0 896 448 448 0 0 1 0-896zm0 140.8a307.2 307.2 0 1 0 0 614.4 307.2 307.2 0 0 0 0-614.4z" opacity=".3"></path><path fill="currentColor" d="M685.44 757.44a307.2 307.2 0 0 1-435.2 0l-45.248-45.248a307.2 307.2 0 0 1 435.2-435.2l45.248 45.248a307.2 307.2 0 0 1 0 435.2z"></path></svg></el-icon>
          加载中...
        </div>
        
        <div v-if="!loading && favoriteList.length === 0" class="empty">
          暂无收藏内容
        </div>
        
        <div v-if="!loading && !hasMore && favoriteList.length > 0" class="no-more">
          没有更多收藏了
        </div>
    </div>
  </div>
</template>

<style scoped>
.favorite-container {
  max-width: 800px;
  margin: 0 auto;
}

.page-title {
  margin-bottom: 24px;
  font-size: 24px;
  font-weight: 600;
  color: #333;
}

.action-bar {
  margin-bottom: 20px;
  text-align: right;
}

.clear-btn {
  padding: 8px 16px;
  background-color: #ff4d4f;
  border: none;
  border-radius: 4px;
  color: white;
  font-size: 14px;
  cursor: pointer;
  transition: all 0.3s;
}

.clear-btn:hover {
  background-color: #ff7875;
}

.error-message {
  margin-bottom: 16px;
  padding: 8px 12px;
  background-color: #fff1f0;
  border: 1px solid #ffccc7;
  border-radius: 4px;
  color: #ff4d4f;
  font-size: 14px;
}

.favorite-list {
  display: flex;
  flex-direction: column;
  gap: 16px;
}

.favorite-item {
  display: flex;
  gap: 16px;
  padding: 16px;
  background-color: white;
  border-radius: 8px;
  box-shadow: 0 2px 8px rgba(0, 0, 0, 0.09);
  transition: all 0.3s;
}

.favorite-item:hover {
  box-shadow: 0 4px 12px rgba(0, 0, 0, 0.15);
}

.item-content {
  flex: 1;
  cursor: pointer;
}

.item-title {
  font-size: 18px;
  font-weight: 600;
  margin: 0 0 8px 0;
  line-height: 1.4;
  color: #333;
  overflow: hidden;
  text-overflow: ellipsis;
  display: -webkit-box;
  -webkit-line-clamp: 2;
  -webkit-box-orient: vertical;
}

.item-description {
  font-size: 14px;
  color: #666;
  margin: 0 0 12px 0;
  line-height: 1.4;
  overflow: hidden;
  text-overflow: ellipsis;
  display: -webkit-box;
  -webkit-line-clamp: 2;
  -webkit-box-orient: vertical;
}

.item-meta {
  display: flex;
  gap: 16px;
  font-size: 12px;
  color: #999;
}

.item-actions {
  display: flex;
  align-items: flex-start;
}

.remove-btn {
  padding: 8px 12px;
  background-color: #fff1f0;
  border: 1px solid #ffccc7;
  border-radius: 4px;
  color: #ff4d4f;
  font-size: 14px;
  cursor: pointer;
  transition: all 0.3s;
  display: flex;
  align-items: center;
  gap: 4px;
}

.remove-btn:hover {
  background-color: #ff4d4f;
  color: white;
  border-color: #ff4d4f;
}

.loading {
  display: flex;
  align-items: center;
  justify-content: center;
  padding: 20px;
  color: #999;
}

.empty {
  display: flex;
  align-items: center;
  justify-content: center;
  height: 300px;
  color: #999;
  font-size: 18px;
}

.no-more {
  text-align: center;
  padding: 20px;
  color: #999;
  font-size: 14px;
}

@media (max-width: 768px) {
  .favorite-item {
    flex-direction: column;
  }
  
  .item-actions {
    margin-top: 12px;
    justify-content: flex-end;
  }
  
  .item-title {
    font-size: 16px;
  }
}
</style>