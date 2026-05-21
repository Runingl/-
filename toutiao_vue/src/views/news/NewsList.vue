<script setup>
import { ref, onMounted, computed, watch } from 'vue';
import { useRouter } from 'vue-router';
import { getCategories, getNewsList, deleteNews, searchNews } from '@/api/news';
import { getCurrentUser } from '@/api/user';
import { useNewsStore } from '@/store/news';
import { useUserStore } from '@/store/user';

const router = useRouter();
const newsStore = useNewsStore();
const userStore = useUserStore();

const categories = ref([]);
const newsList = ref([]);
const currentCategory = ref(null);
const loading = ref(false);
const page = ref(1);
const pageSize = ref(10);
const total = ref(0);
const totalPages = ref(0);
const showDeleteDialog = ref(false);
const newsToDelete = ref(null);

const searchKeyword = ref('');
const searchCategoryId = ref(0);
const isSearching = ref(false);

const selectedCategory = computed(() => currentCategory.value);

onMounted(async () => {
  await updateUserInfo();
  await loadCategories();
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

function isAuthor(news) {
  return userStore.isLoggedIn && userStore.username && news.author === userStore.username;
}

async function loadCategories() {
  try {
    loading.value = true;
    const response = await getCategories();
    categories.value = response.data;
    newsStore.setCategories(response.data);
    
    if (categories.value.length > 0) {
      currentCategory.value = categories.value[0];
      newsStore.setCurrentCategory(categories.value[0]);
      await loadNewsList();
    }
  } catch (error) {
    console.error('Failed to load categories:', error);
  } finally {
    loading.value = false;
  }
}

async function loadNewsList() {
  if (!currentCategory.value && !isSearching.value) return;
  
  try {
    loading.value = true;
    let response;
    
    if (isSearching.value) {
      response = await searchNews({ keyword: searchKeyword.value, categoryId: searchCategoryId.value || currentCategory.value?.id, page: page.value, pageSize: pageSize.value });
    } else {
      response = await getNewsList({ categoryId: currentCategory.value.id, page: page.value, pageSize: pageSize.value });
    }
    
    const data = response.data;
    newsList.value = data.list;
    total.value = data.total;
    totalPages.value = Math.ceil(data.total / pageSize.value);
    newsStore.setNewsList(newsList.value);
  } catch (error) {
    console.error('Failed to load news list:', error);
  } finally {
    loading.value = false;
  }
}

function handleSearch() {
  isSearching.value = true;
  page.value = 1;
  loadNewsList();
}

function resetSearch() {
  searchKeyword.value = '';
  searchCategoryId.value = 0;
  isSearching.value = false;
  page.value = 1;
  loadNewsList();
}

function selectCategory(category) {
  currentCategory.value = category;
  newsStore.setCurrentCategory(category);
  page.value = 1;
  loadNewsList();
}

function goToNewsDetail(newsId) {
  router.push(`/news/detail/${newsId}`);
}

function changePage(newPage) {
  if (newPage < 1 || newPage > totalPages.value) return;
  page.value = newPage;
  loadNewsList();
}

function prevPage() {
  if (page.value > 1) {
    page.value--;
    loadNewsList();
  }
}

function nextPage() {
  if (page.value < totalPages.value) {
    page.value++;
    loadNewsList();
  }
}

function openDeleteDialog(news) {
  newsToDelete.value = news;
  showDeleteDialog.value = true;
}

function cancelDelete() {
  showDeleteDialog.value = false;
  newsToDelete.value = null;
}

async function confirmDelete() {
  if (!newsToDelete.value) return;
  
  try {
    loading.value = true;
    await deleteNews(newsToDelete.value.id);
    await loadNewsList();
    showDeleteDialog.value = false;
    newsToDelete.value = null;
  } catch (error) {
    console.error('Failed to delete news:', error);
  } finally {
    loading.value = false;
  }
}
</script>

<template>
  <div class="news-list-container">
    <div class="categories">
      <div 
        v-for="category in categories" 
        :key="category.id"
        class="category-item"
        :class="{ active: selectedCategory && selectedCategory.id === category.id }"
        @click="selectCategory(category)"
      >
        {{ category.name }}
      </div>
    </div>
    
    <div class="search-container">
      <div class="search-form">
        <input 
          type="text" 
          v-model="searchKeyword" 
          placeholder="请输入关键词" 
          class="search-input"
          @keyup.enter="handleSearch"
        />
        <select v-model="searchCategoryId" class="search-select">
          <option value="0">全部分类</option>
          <option v-for="category in categories" :key="category.id" :value="category.id">
            {{ category.name }}
          </option>
        </select>
        <button class="search-btn" @click="handleSearch">搜索</button>
        <button v-if="isSearching" class="reset-btn" @click="resetSearch">重置</button>
      </div>
    </div>
    
    <div class="news-list">
      <div 
        v-for="news in newsList" 
        :key="news.id"
        class="news-item"
        @click="goToNewsDetail(news.id)"
      >
        <div class="news-content">
          <h3 class="news-title">{{ news.title }}</h3>
          <p class="news-description">{{ news.description }}</p>
          <div class="news-meta">
            <span class="news-author">{{ news.author }}</span>
            <span class="news-time">{{ news.publish_time }}</span>
            <span class="news-views">{{ news.views }} 阅读</span>
            <span class="news-actions" v-if="isAuthor(news)">
              <button class="delete-btn" @click.stop="openDeleteDialog(news)">删除</button>
            </span>
          </div>
        </div>
        <div class="news-image" v-if="news.image">
          <img :src="news.image" :alt="news.title" />
        </div>
      </div>
      
      <div v-if="loading" class="loading">
        加载中...
      </div>
      
      <div v-if="!loading && newsList.length === 0" class="no-more">
        暂无数据
      </div>
    </div>
    
    <div v-if="total > 0" class="pagination">
      <button class="pagination-btn" @click="prevPage" :disabled="page === 1">上一页</button>
      <div class="pagination-numbers">
        <button 
          v-for="i in totalPages" 
          :key="i"
          class="pagination-number"
          :class="{ active: i === page }"
          @click="changePage(i)"
        >
          {{ i }}
        </button>
      </div>
      <button class="pagination-btn" @click="nextPage" :disabled="page === totalPages">下一页</button>
      <div class="pagination-info">
        共 {{ total }} 条数据，{{ totalPages }} 页
      </div>
    </div>
    
    <div v-if="showDeleteDialog" class="delete-dialog">
      <div class="delete-dialog-content">
        <h3>确认删除</h3>
        <p>您确定要删除新闻 "{{ newsToDelete?.title }}" 吗？</p>
        <div class="delete-dialog-buttons">
          <button class="cancel-btn" @click="cancelDelete">取消</button>
          <button class="confirm-btn" @click="confirmDelete">确认</button>
        </div>
      </div>
    </div>
  </div>
</template>

<style scoped>
.news-list-container {
  display: flex;
  flex-direction: column;
  gap: 20px;
}

.categories {
  display: flex;
  gap: 10px;
  overflow-x: auto;
  padding: 10px 0;
  border-bottom: 1px solid #f0f0f0;
}

.search-container {
  padding: 16px 0;
  border-bottom: 1px solid #f0f0f0;
}

.search-form {
  display: flex;
  gap: 10px;
  align-items: center;
}

.search-input {
  flex: 1;
  padding: 8px 12px;
  border: 1px solid #d9d9d9;
  border-radius: 4px;
  font-size: 14px;
  transition: all 0.3s;
}

.search-input:focus {
  outline: none;
  border-color: #1890ff;
  box-shadow: 0 0 0 2px rgba(24, 144, 255, 0.2);
}

.search-select {
  padding: 8px 12px;
  border: 1px solid #d9d9d9;
  border-radius: 4px;
  font-size: 14px;
  transition: all 0.3s;
  min-width: 120px;
}

.search-select:focus {
  outline: none;
  border-color: #1890ff;
  box-shadow: 0 0 0 2px rgba(24, 144, 255, 0.2);
}

.search-btn {
  padding: 8px 16px;
  border: 1px solid #1890ff;
  border-radius: 4px;
  background-color: #1890ff;
  color: white;
  cursor: pointer;
  transition: all 0.3s;
  font-size: 14px;
}

.search-btn:hover {
  background-color: #40a9ff;
  border-color: #40a9ff;
}

.reset-btn {
  padding: 8px 16px;
  border: 1px solid #d9d9d9;
  border-radius: 4px;
  background-color: white;
  color: #333;
  cursor: pointer;
  transition: all 0.3s;
  font-size: 14px;
}

.reset-btn:hover {
  border-color: #1890ff;
  color: #1890ff;
}

@media (max-width: 768px) {
  .search-form {
    flex-direction: column;
    align-items: stretch;
  }
  
  .search-input,
  .search-select {
    width: 100%;
  }
  
  .search-btn,
  .reset-btn {
    width: 100%;
  }
}

.category-item {
  padding: 8px 16px;
  border-radius: 20px;
  background-color: #f5f5f5;
  cursor: pointer;
  white-space: nowrap;
  transition: all 0.3s;
}

.category-item:hover {
  background-color: #e6f7ff;
}

.category-item.active {
  background-color: #1890ff;
  color: white;
}

.news-list {
  display: flex;
  flex-direction: column;
  gap: 16px;
}

.news-item {
  display: flex;
  gap: 16px;
  padding: 16px;
  background-color: white;
  border-radius: 8px;
  box-shadow: 0 2px 8px rgba(0, 0, 0, 0.09);
  cursor: pointer;
  transition: all 0.3s;
}

.news-item:hover {
  box-shadow: 0 4px 12px rgba(0, 0, 0, 0.15);
  transform: translateY(-2px);
}

.news-content {
  flex: 1;
  display: flex;
  flex-direction: column;
  gap: 8px;
}

.news-title {
  font-size: 18px;
  font-weight: 600;
  margin: 0;
  line-height: 1.4;
  color: #333;
  overflow: hidden;
  text-overflow: ellipsis;
  display: -webkit-box;
  -webkit-line-clamp: 2;
  -webkit-box-orient: vertical;
}

.news-description {
  font-size: 14px;
  color: #666;
  margin: 0;
  line-height: 1.4;
  overflow: hidden;
  text-overflow: ellipsis;
  display: -webkit-box;
  -webkit-line-clamp: 2;
  -webkit-box-orient: vertical;
}

.news-meta {
  display: flex;
  gap: 16px;
  font-size: 12px;
  color: #999;
  margin-top: auto;
}

.news-image {
  width: 120px;
  height: 90px;
  flex-shrink: 0;
}

.news-image img {
  width: 100%;
  height: 100%;
  object-fit: cover;
  border-radius: 4px;
}

.loading {
  display: flex;
  align-items: center;
  justify-content: center;
  padding: 20px;
  color: #999;
}

.no-more {
  text-align: center;
  padding: 20px;
  color: #999;
  font-size: 14px;
}

@media (max-width: 768px) {
  .news-item {
    flex-direction: column;
  }
  
  .news-image {
    width: 100%;
    height: 180px;
  }
  
  .news-title {
    font-size: 16px;
  }
}

.pagination {
  display: flex;
  align-items: center;
  justify-content: center;
  gap: 10px;
  margin-top: 20px;
  padding: 10px;
  border-top: 1px solid #f0f0f0;
}

.pagination-btn {
  padding: 6px 12px;
  border: 1px solid #d9d9d9;
  border-radius: 4px;
  background-color: white;
  cursor: pointer;
  transition: all 0.3s;
  font-size: 14px;
}

.pagination-btn:hover {
  border-color: #1890ff;
  color: #1890ff;
}

.pagination-btn:disabled {
  border-color: #d9d9d9;
  color: #d9d9d9;
  cursor: not-allowed;
}

.pagination-numbers {
  display: flex;
  gap: 5px;
}

.pagination-number {
  padding: 6px 10px;
  border: 1px solid #d9d9d9;
  border-radius: 4px;
  background-color: white;
  cursor: pointer;
  transition: all 0.3s;
  font-size: 14px;
  min-width: 32px;
  text-align: center;
}

.pagination-number:hover {
  border-color: #1890ff;
  color: #1890ff;
}

.pagination-number.active {
  background-color: #1890ff;
  border-color: #1890ff;
  color: white;
}

.pagination-info {
  margin-left: 10px;
  font-size: 14px;
  color: #666;
}

@media (max-width: 768px) {
  .pagination {
    flex-wrap: wrap;
    gap: 5px;
  }
  
  .pagination-btn {
    padding: 4px 8px;
    font-size: 12px;
  }
  
  .pagination-number {
    padding: 4px 8px;
    font-size: 12px;
    min-width: 28px;
  }
  
  .pagination-info {
    margin-left: 0;
    margin-top: 10px;
    width: 100%;
    text-align: center;
  }
}

.news-actions {
  margin-left: auto;
  display: flex;
  gap: 8px;
}

.delete-btn {
  padding: 4px 8px;
  border: 1px solid #ff4d4f;
  border-radius: 4px;
  background-color: white;
  color: #ff4d4f;
  cursor: pointer;
  transition: all 0.3s;
  font-size: 12px;
}

.delete-btn:hover {
  background-color: #fff1f0;
  border-color: #ff7875;
}

.delete-dialog {
  position: fixed;
  top: 0;
  left: 0;
  right: 0;
  bottom: 0;
  background-color: rgba(0, 0, 0, 0.5);
  display: flex;
  align-items: center;
  justify-content: center;
  z-index: 1000;
}

.delete-dialog-content {
  background-color: white;
  border-radius: 8px;
  padding: 24px;
  width: 400px;
  max-width: 90%;
  box-shadow: 0 4px 12px rgba(0, 0, 0, 0.15);
}

.delete-dialog-content h3 {
  margin: 0 0 16px 0;
  font-size: 18px;
  font-weight: 600;
  color: #333;
}

.delete-dialog-content p {
  margin: 0 0 24px 0;
  font-size: 14px;
  color: #666;
}

.delete-dialog-buttons {
  display: flex;
  gap: 12px;
  justify-content: flex-end;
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

.confirm-btn {
  padding: 8px 16px;
  border: 1px solid #ff4d4f;
  border-radius: 4px;
  background-color: #ff4d4f;
  color: white;
  cursor: pointer;
  transition: all 0.3s;
  font-size: 14px;
}

.confirm-btn:hover {
  background-color: #ff7875;
  border-color: #ff7875;
}

@media (max-width: 768px) {
  .news-actions {
    margin-left: 0;
    margin-top: 8px;
  }
  
  .delete-dialog-content {
    width: 90%;
    padding: 16px;
  }
  
  .delete-dialog-buttons {
    flex-direction: column;
  }
  
  .cancel-btn,
  .confirm-btn {
    width: 100%;
  }
}
</style>