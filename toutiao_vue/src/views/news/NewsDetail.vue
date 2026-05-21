<script setup>
import { ref, onMounted, watch } from 'vue';
import { useRoute, useRouter } from 'vue-router';
import { getNewsDetail, updateNews, getCategories } from '@/api/news';
import { addHistory } from '@/api/history';
import { checkFavorite, addFavorite, removeFavorite } from '@/api/favorite';
import { getCurrentUser } from '@/api/user';
import { useNewsStore } from '@/store/news';
import { useUserStore } from '@/store/user';

const route = useRoute();
const router = useRouter();
const newsStore = useNewsStore();
const userStore = useUserStore();

const newsId = route.params.id;
const newsDetail = ref(null);
const relatedNews = ref([]);
const loading = ref(false);
const isFavorited = ref(false);

const isEditing = ref(false);
const editForm = ref({
  title: '',
  description: '',
  content: '',
  image: '',
  author: '',
  categoryId: 0
});
const categories = ref([]);

onMounted(async () => {
  await updateUserInfo();
  await loadNewsDetail();
  if (userStore.isLoggedIn) {
    await checkFavoriteStatus();
    await addHistoryRecord();
  }
});

async function updateUserInfo() {
  if (userStore.isLoggedIn && !userStore.userInfo) {
    const storedUserInfo = localStorage.getItem('userInfo');
    if (storedUserInfo) {
      const userInfo = JSON.parse(storedUserInfo);
      userStore.setUserInfo(userInfo);
    } else {
      try {
        const response = await getCurrentUser();
        const userInfo = response.data;
        userStore.setUserInfo(userInfo);
        localStorage.setItem('userInfo', JSON.stringify(userInfo));
      } catch (error) {
        console.error('Failed to get current user:', error);
      }
    }
  }
}

function isAuthor() {
  return userStore.isLoggedIn && userStore.username && newsDetail.value && newsDetail.value.author === userStore.username;
}

async function loadNewsDetail() {
  try {
    loading.value = true;
    const response = await getNewsDetail(newsId);
    newsDetail.value = response.data;
    relatedNews.value = response.data.relatedNews || [];
    newsStore.setCurrentNews(response.data);
    
    if (newsStore.newsList.length > 0) {
      newsStore.updateNewsInList(parseInt(newsId), { views: response.data.views });
    }
  } catch (error) {
    console.error('Failed to load news detail:', error);
  } finally {
    loading.value = false;
  }
}

async function checkFavoriteStatus() {
  try {
    const response = await checkFavorite(newsId);
    isFavorited.value = response.data.isFavorite;
  } catch (error) {
    console.error('Failed to check favorite status:', error);
  }
}

async function addHistoryRecord() {
  try {
    await addHistory(newsId);
  } catch (error) {
    console.error('Failed to add history record:', error);
  }
}

async function toggleFavorite() {
  if (!userStore.isLoggedIn) {
    router.push('/user/login');
    return;
  }
  
  try {
    if (isFavorited.value) {
      await removeFavorite(newsId);
    } else {
      await addFavorite(newsId);
    }
    isFavorited.value = !isFavorited.value;
  } catch (error) {
    console.error('Failed to toggle favorite:', error);
  }
}

function goToNewsDetail(id) {
  router.push(`/news/detail/${id}`);
}

async function loadCategories() {
  try {
    const response = await getCategories();
    categories.value = response.data;
  } catch (error) {
    console.error('Failed to load categories:', error);
  }
}

function openEditMode() {
  if (!newsDetail.value) return;
  
  editForm.value = {
    title: newsDetail.value.title || '',
    description: newsDetail.value.description || '',
    content: newsDetail.value.content || '',
    image: newsDetail.value.image || '',
    author: newsDetail.value.author || '',
    categoryId: newsDetail.value.categoryId || 0
  };
  
  loadCategories();
  isEditing.value = true;
}

function cancelEdit() {
  isEditing.value = false;
}

async function saveEdit() {
  try {
    loading.value = true;
    await updateNews(newsId, editForm.value);
    await loadNewsDetail();
    isEditing.value = false;
  } catch (error) {
    console.error('Failed to update news:', error);
  } finally {
    loading.value = false;
  }
}
</script>

<template>
  <div class="news-detail-container">
    <div v-if="loading" class="loading">
      <el-icon><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1024 1024"><path fill="currentColor" d="M512 64a448 448 0 1 1 0 896 448 448 0 0 1 0-896zm0 140.8a307.2 307.2 0 1 0 0 614.4 307.2 307.2 0 0 0 0-614.4z" opacity=".3"></path><path fill="currentColor" d="M685.44 757.44a307.2 307.2 0 0 1-435.2 0l-45.248-45.248a307.2 307.2 0 0 1 435.2-435.2l45.248 45.248a307.2 307.2 0 0 1 0 435.2z"></path></svg></el-icon>
      加载中...
    </div>
    
    <div v-else-if="newsDetail" class="news-detail">
      <h1 class="news-title">{{ newsDetail.title }}</h1>
      <div class="news-meta">
        <span class="news-author">{{ newsDetail.author }}</span>
        <span class="news-time">{{ newsDetail.publishTime }}</span>
        <span class="news-views">{{ newsDetail.views }} 阅读</span>
      </div>
      
      <div class="news-image" v-if="newsDetail.image">
        <img :src="newsDetail.image" :alt="newsDetail.title" />
      </div>
      
      <div class="news-content" v-html="newsDetail.content"></div>
      
      <div class="news-actions">
        <button 
          class="action-btn favorite-btn"
          :class="{ active: isFavorited }"
          @click="toggleFavorite"
        >
          <el-icon v-if="isFavorited"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1024 1024"><path fill="currentColor" d="M854.6 288.6c-14.8-10.6-34.8-10.6-49.6 0L512 511.9 219 288.6c-14.8-10.6-34.8-10.6-49.6 0s-10.6 34.8 0 49.6l316.8 226.3c10.6 7.6 24.8 7.6 35.4 0l316.8-226.3c10.6-7.6 10.6-24.8 0-35.4z"></path></svg></el-icon>
          <el-icon v-else><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1024 1024"><path fill="currentColor" d="M923 283.6c-13.4-10.2-30.6-10.2-43.9 0L545.4 559.2c-5.4 4-8.8 9.7-8.8 15.5v257.1c0 10.2 8.3 18.5 18.5 18.5h40c10.2 0 18.5-8.3 18.5-18.5V625.5l285.1-214c13.3-10.1 13.3-30.7 0-40.8z" opacity=".3"></path><path fill="currentColor" d="M512 655.8c-12.7 0-24.9 5.1-33.9 13.8L256.4 852.5c-26.2 26.2-26.2 68.6 0 94.8s68.6 26.2 94.8 0l159.6-159.6 159.6 159.6c26.2 26.2 68.6 26.2 94.8 0s26.2-68.6 0-94.8L545.9 669.6c-9-8.7-21.2-13.8-33.9-13.8z" opacity=".3"></path></svg></el-icon>
          {{ isFavorited ? '已收藏' : '收藏' }}
        </button>
        <button 
          v-if="isAuthor()" 
          class="action-btn edit-btn"
          @click="openEditMode"
        >
          <el-icon><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1024 1024"><path fill="currentColor" d="M512 64a448 448 0 1 1 0 896 448 448 0 0 1 0-896zm0 832a384 384 0 1 0 0-768 384 384 0 0 0 0 768z" opacity=".3"></path><path fill="currentColor" d="M812.8 307.2H512v-192h300.8v192z" opacity=".3"></path><path fill="currentColor" d="M710.4 358.4a32 32 0 0 1-44.8 0l-281.6-281.6a32 32 0 0 1 44.8-44.8l281.6 281.6a32 32 0 0 1 0 44.8z"></path><path fill="currentColor" d="M665.6 403.2H512v-153.6h153.6v153.6z" opacity=".3"></path><path fill="currentColor" d="M579.2 454.4a32 32 0 0 1-44.8 0l-153.6-153.6a32 32 0 0 1 44.8-44.8l153.6 153.6a32 32 0 0 1 0 44.8z"></path><path fill="currentColor" d="M614.4 499.2H512v-102.4h102.4v102.4z" opacity=".3"></path><path fill="currentColor" d="M531.2 550.4a32 32 0 0 1-44.8 0l-102.4-102.4a32 32 0 0 1 44.8-44.8l102.4 102.4a32 32 0 0 1 0 44.8z"></path></svg></el-icon>
          编辑
        </button>
      </div>
      
      <div class="related-news" v-if="relatedNews.length > 0">
        <h3 class="related-title">相关新闻</h3>
        <div class="related-list">
          <div 
            v-for="news in relatedNews" 
            :key="news.id"
            class="related-item"
            @click="goToNewsDetail(news.id)"
          >
            <h4 class="related-item-title">{{ news.title }}</h4>
            <div class="related-item-meta">
              <span class="related-item-author">{{ news.author }}</span>
              <span class="related-item-time">{{ news.publish_time }}</span>
            </div>
          </div>
        </div>
      </div>
    </div>
    
    <div v-else class="error">
      新闻未找到
    </div>
    
    <div v-if="isEditing" class="edit-form-container">
      <div class="edit-form">
        <h2>编辑新闻</h2>
        
        <div class="form-item">
          <label>标题</label>
          <input type="text" v-model="editForm.title" placeholder="请输入新闻标题" />
        </div>
        
        <div class="form-item">
          <label>描述</label>
          <textarea v-model="editForm.description" placeholder="请输入新闻描述" rows="3"></textarea>
        </div>
        
        <div class="form-item">
          <label>内容</label>
          <textarea v-model="editForm.content" placeholder="请输入新闻内容" rows="10"></textarea>
        </div>
        
        <div class="form-item">
          <label>封面图片</label>
          <input type="text" v-model="editForm.image" placeholder="请输入封面图片URL" />
        </div>
        
        <div class="form-item">
          <label>作者</label>
          <input type="text" v-model="editForm.author" placeholder="请输入作者" />
        </div>
        
        <div class="form-item">
          <label>分类</label>
          <select v-model="editForm.categoryId">
            <option value="0">请选择分类</option>
            <option v-for="category in categories" :key="category.id" :value="category.id">
              {{ category.name }}
            </option>
          </select>
        </div>
        
        <div class="form-actions">
          <button class="cancel-btn" @click="cancelEdit">取消</button>
          <button class="save-btn" @click="saveEdit">保存</button>
        </div>
      </div>
    </div>
  </div>
</template>

<style scoped>
.news-detail-container {
  max-width: 800px;
  margin: 0 auto;
}

.loading {
  display: flex;
  align-items: center;
  justify-content: center;
  height: 400px;
  color: #999;
}

.error {
  display: flex;
  align-items: center;
  justify-content: center;
  height: 400px;
  color: #ff4d4f;
  font-size: 18px;
}

.news-detail {
  display: flex;
  flex-direction: column;
  gap: 20px;
}

.news-title {
  font-size: 24px;
  font-weight: 600;
  line-height: 1.3;
  margin: 0;
  color: #333;
}

.news-meta {
  display: flex;
  gap: 20px;
  font-size: 14px;
  color: #999;
  padding-bottom: 16px;
  border-bottom: 1px solid #f0f0f0;
}

.news-image {
  width: 100%;
  max-height: 400px;
  overflow: hidden;
  border-radius: 8px;
}

.news-image img {
  width: 100%;
  height: auto;
  object-fit: cover;
}

.news-content {
  font-size: 16px;
  line-height: 1.6;
  color: #333;
  padding: 20px 0;
  border-bottom: 1px solid #f0f0f0;
}

.news-content p {
  margin-bottom: 16px;
}

.news-actions {
  display: flex;
  gap: 16px;
  padding: 20px 0;
  border-bottom: 1px solid #f0f0f0;
}

.action-btn {
  display: flex;
  align-items: center;
  gap: 8px;
  padding: 8px 16px;
  border: 1px solid #d9d9d9;
  border-radius: 4px;
  background-color: white;
  cursor: pointer;
  transition: all 0.3s;
  font-size: 14px;
}

.action-btn:hover {
  border-color: #1890ff;
  color: #1890ff;
}

.favorite-btn.active {
  border-color: #ff4d4f;
  color: #ff4d4f;
  background-color: #fff1f0;
}

.related-news {
  margin-top: 20px;
}

.related-title {
  font-size: 18px;
  font-weight: 600;
  margin-bottom: 16px;
  color: #333;
}

.related-list {
  display: flex;
  flex-direction: column;
  gap: 12px;
}

.related-item {
  padding: 12px;
  border-radius: 8px;
  background-color: #f9f9f9;
  cursor: pointer;
  transition: all 0.3s;
}

.related-item:hover {
  background-color: #f0f0f0;
}

.related-item-title {
  font-size: 16px;
  font-weight: 500;
  margin: 0 0 8px 0;
  color: #333;
  overflow: hidden;
  text-overflow: ellipsis;
  display: -webkit-box;
  -webkit-line-clamp: 2;
  -webkit-box-orient: vertical;
}

.related-item-meta {
  font-size: 12px;
  color: #999;
  display: flex;
  gap: 12px;
}

.edit-btn {
  border-color: #1890ff;
  color: #1890ff;
}

.edit-btn:hover {
  background-color: #e6f7ff;
  border-color: #40a9ff;
}

.edit-form-container {
  margin-top: 20px;
  padding: 20px;
  background-color: #f9f9f9;
  border-radius: 8px;
  border: 1px solid #f0f0f0;
}

.edit-form h2 {
  margin: 0 0 20px 0;
  font-size: 20px;
  font-weight: 600;
  color: #333;
}

.form-item {
  margin-bottom: 16px;
}

.form-item label {
  display: block;
  margin-bottom: 8px;
  font-size: 14px;
  font-weight: 500;
  color: #333;
}

.form-item input,
.form-item textarea,
.form-item select {
  width: 100%;
  padding: 8px 12px;
  border: 1px solid #d9d9d9;
  border-radius: 4px;
  font-size: 14px;
  transition: all 0.3s;
}

.form-item input:focus,
.form-item textarea:focus,
.form-item select:focus {
  outline: none;
  border-color: #1890ff;
  box-shadow: 0 0 0 2px rgba(24, 144, 255, 0.2);
}

.form-item textarea {
  resize: vertical;
}

.form-actions {
  display: flex;
  gap: 12px;
  justify-content: flex-end;
  margin-top: 24px;
}

.cancel-btn {
  padding: 8px 16px;
  border: 1px solid #d9d9d9;
  border-radius: 4px;
  background-color: white;
  color: #333;
  cursor: pointer;
  transition: all 0.3s;
  font-size: 14px;
}

.cancel-btn:hover {
  border-color: #1890ff;
  color: #1890ff;
}

.save-btn {
  padding: 8px 16px;
  border: 1px solid #1890ff;
  border-radius: 4px;
  background-color: #1890ff;
  color: white;
  cursor: pointer;
  transition: all 0.3s;
  font-size: 14px;
}

.save-btn:hover {
  background-color: #40a9ff;
  border-color: #40a9ff;
}

@media (max-width: 768px) {
  .news-title {
    font-size: 20px;
  }
  
  .news-content {
    font-size: 14px;
  }
  
  .related-item-title {
    font-size: 14px;
  }
  
  .edit-form-container {
    padding: 16px;
  }
  
  .form-actions {
    flex-direction: column;
  }
  
  .cancel-btn,
  .save-btn {
    width: 100%;
  }
}
</style>