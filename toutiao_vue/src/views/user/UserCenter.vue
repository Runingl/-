<script setup>
import { ref, onMounted } from 'vue';
import { useRouter } from 'vue-router';
import { getCurrentUser, updateUser } from '@/api/user';
import { getFavoriteList, clearFavorite } from '@/api/favorite';
import { getHistoryList, clearHistory } from '@/api/history';
import { useUserStore } from '@/store/user';

const router = useRouter();
const userStore = useUserStore();

const activeTab = ref('profile');
const userInfo = ref({});
const favorites = ref([]);
const histories = ref([]);
const loading = ref(false);

const editForm = ref({
  username: '',
  email: '',
  bio: ''
});

const isEditing = ref(false);

onMounted(async () => {
  if (!userStore.isLoggedIn) {
    router.push('/user/login');
    return;
  }
  
  await loadUserInfo();
});

async function loadUserInfo() {
  try {
    loading.value = true;
    const response = await getCurrentUser();
    userInfo.value = response.data;
    editForm.value = {
      username: response.data.username,
      email: response.data.email,
      bio: response.data.bio || ''
    };
  } catch (error) {
    console.error('Failed to load user info:', error);
  } finally {
    loading.value = false;
  }
}

async function loadFavorites() {
  try {
    loading.value = true;
    const response = await getFavoriteList();
    favorites.value = response.data.list || [];
  } catch (error) {
    console.error('Failed to load favorites:', error);
  } finally {
    loading.value = false;
  }
}

async function loadHistories() {
  try {
    loading.value = true;
    const response = await getHistoryList();
    histories.value = response.data.list || [];
  } catch (error) {
    console.error('Failed to load histories:', error);
  } finally {
    loading.value = false;
  }
}

function switchTab(tab) {
  activeTab.value = tab;
  if (tab === 'favorites') {
    loadFavorites();
  } else if (tab === 'history') {
    loadHistories();
  }
}

function openEditMode() {
  isEditing.value = true;
}

function cancelEdit() {
  isEditing.value = false;
  editForm.value = {
    username: userInfo.value.username,
    email: userInfo.value.email,
    bio: userInfo.value.bio || ''
  };
}

async function saveEdit() {
  try {
    loading.value = true;
    await updateUser(editForm.value);
    await loadUserInfo();
    isEditing.value = false;
  } catch (error) {
    console.error('Failed to update user info:', error);
  } finally {
    loading.value = false;
  }
}

async function handleClearFavorite() {
  if (!confirm('确定要清空所有收藏吗？')) return;
  
  try {
    await clearFavorite();
    favorites.value = [];
  } catch (error) {
    console.error('Failed to clear favorites:', error);
  }
}

async function handleClearHistory() {
  if (!confirm('确定要清空所有浏览历史吗？')) return;
  
  try {
    await clearHistory();
    histories.value = [];
  } catch (error) {
    console.error('Failed to clear history:', error);
  }
}

function goToNewsDetail(newsId) {
  router.push(`/news/detail/${newsId}`);
}

function handleLogout() {
  userStore.logout();
  localStorage.removeItem('token');
  localStorage.removeItem('userInfo');
  router.push('/news');
}
</script>

<template>
  <div class="user-center-container">
    <div v-if="loading" class="loading">
      加载中...
    </div>
    
    <div v-else class="user-center">
      <div class="tabs">
        <button 
          class="tab-btn" 
          :class="{ active: activeTab === 'profile' }"
          @click="switchTab('profile')"
        >
          个人资料
        </button>
        <button 
          class="tab-btn" 
          :class="{ active: activeTab === 'favorites' }"
          @click="switchTab('favorites')"
        >
          我的收藏
        </button>
        <button 
          class="tab-btn" 
          :class="{ active: activeTab === 'history' }"
          @click="switchTab('history')"
        >
          浏览历史
        </button>
        <button class="logout-btn" @click="handleLogout">退出登录</button>
      </div>
      
      <div class="content">
        <div v-if="activeTab === 'profile'" class="profile-content">
          <div v-if="!isEditing" class="profile-info">
            <h3 class="profile-title">个人资料</h3>
            <div class="profile-item">
              <span class="profile-label">用户名</span>
              <span class="profile-value">{{ userInfo.username }}</span>
            </div>
            <div class="profile-item">
              <span class="profile-label">邮箱</span>
              <span class="profile-value">{{ userInfo.email }}</span>
            </div>
            <div class="profile-item">
              <span class="profile-label">简介</span>
              <span class="profile-value">{{ userInfo.bio || '暂无简介' }}</span>
            </div>
            <button class="edit-btn" @click="openEditMode">编辑资料</button>
          </div>
          
          <div v-else class="edit-profile">
            <h3 class="edit-title">编辑资料</h3>
            
            <div class="form-item">
              <label>用户名</label>
              <input type="text" v-model="editForm.username" />
            </div>
            
            <div class="form-item">
              <label>邮箱</label>
              <input type="email" v-model="editForm.email" />
            </div>
            
            <div class="form-item">
              <label>简介</label>
              <textarea v-model="editForm.bio" rows="3"></textarea>
            </div>
            
            <div class="form-actions">
              <button class="cancel-btn" @click="cancelEdit">取消</button>
              <button class="save-btn" @click="saveEdit">保存</button>
            </div>
          </div>
        </div>
        
        <div v-if="activeTab === 'favorites'" class="favorites-content">
          <div class="content-header">
            <h3 class="content-title">我的收藏</h3>
            <button v-if="favorites.length > 0" class="clear-btn" @click="handleClearFavorite">清空收藏</button>
          </div>
          
          <div v-if="favorites.length === 0" class="empty-state">
            暂无收藏内容
          </div>
          
          <div v-else class="item-list">
            <div 
              v-for="item in favorites" 
              :key="item.id"
              class="item"
              @click="goToNewsDetail(item.newsId)"
            >
              <div class="item-content">
                <h4 class="item-title">{{ item.title }}</h4>
                <div class="item-meta">
                  <span>{{ item.author }}</span>
                  <span>{{ item.publishTime }}</span>
                </div>
              </div>
            </div>
          </div>
        </div>
        
        <div v-if="activeTab === 'history'" class="history-content">
          <div class="content-header">
            <h3 class="content-title">浏览历史</h3>
            <button v-if="histories.length > 0" class="clear-btn" @click="handleClearHistory">清空历史</button>
          </div>
          
          <div v-if="histories.length === 0" class="empty-state">
            暂无浏览历史
          </div>
          
          <div v-else class="item-list">
            <div 
              v-for="item in histories" 
              :key="item.id"
              class="item"
              @click="goToNewsDetail(item.newsId)"
            >
              <div class="item-content">
                <h4 class="item-title">{{ item.title }}</h4>
                <div class="item-meta">
                  <span>{{ item.author }}</span>
                  <span>{{ item.viewTime }}</span>
                </div>
              </div>
            </div>
          </div>
        </div>
      </div>
    </div>
  </div>
</template>

<style scoped>
.user-center-container {
  max-width: 800px;
  margin: 0 auto;
}

.loading {
  display: flex;
  align-items: center;
  justify-content: center;
  height: 300px;
  color: #999;
}

.user-center {
  display: flex;
  flex-direction: column;
  gap: 20px;
}

.tabs {
  display: flex;
  gap: 10px;
  padding-bottom: 16px;
  border-bottom: 1px solid #f0f0f0;
}

.tab-btn {
  padding: 8px 16px;
  border: none;
  background-color: transparent;
  font-size: 14px;
  cursor: pointer;
  transition: all 0.3s;
  border-radius: 4px;
}

.tab-btn:hover {
  background-color: #f5f5f5;
}

.tab-btn.active {
  background-color: #1890ff;
  color: white;
}

.logout-btn {
  margin-left: auto;
  padding: 8px 16px;
  border: 1px solid #ff4d4f;
  background-color: white;
  color: #ff4d4f;
  font-size: 14px;
  cursor: pointer;
  transition: all 0.3s;
  border-radius: 4px;
}

.logout-btn:hover {
  background-color: #fff1f0;
}

.content {
  padding: 20px;
  background-color: white;
  border-radius: 8px;
  box-shadow: 0 2px 8px rgba(0, 0, 0, 0.09);
}

.profile-content {
  display: flex;
  flex-direction: column;
  gap: 16px;
}

.profile-title,
.edit-title {
  font-size: 18px;
  font-weight: 600;
  margin: 0;
  color: #333;
}

.profile-item {
  display: flex;
  justify-content: space-between;
  padding: 12px 0;
  border-bottom: 1px solid #f0f0f0;
}

.profile-label {
  font-size: 14px;
  color: #666;
}

.profile-value {
  font-size: 14px;
  color: #333;
}

.edit-btn {
  align-self: flex-start;
  padding: 8px 16px;
  border: 1px solid #1890ff;
  background-color: white;
  color: #1890ff;
  font-size: 14px;
  cursor: pointer;
  transition: all 0.3s;
  border-radius: 4px;
}

.edit-btn:hover {
  background-color: #e6f7ff;
}

.edit-profile {
  display: flex;
  flex-direction: column;
  gap: 16px;
}

.form-item {
  display: flex;
  flex-direction: column;
  gap: 8px;
}

.form-item label {
  font-size: 14px;
  font-weight: 500;
  color: #333;
}

.form-item input,
.form-item textarea {
  padding: 12px;
  border: 1px solid #d9d9d9;
  border-radius: 4px;
  font-size: 14px;
}

.form-item input:focus,
.form-item textarea:focus {
  outline: none;
  border-color: #1890ff;
  box-shadow: 0 0 0 2px rgba(24, 144, 255, 0.2);
}

.form-actions {
  display: flex;
  gap: 12px;
  justify-content: flex-end;
}

.cancel-btn {
  padding: 8px 16px;
  border: 1px solid #d9d9d9;
  background-color: white;
  color: #333;
  font-size: 14px;
  cursor: pointer;
  transition: all 0.3s;
  border-radius: 4px;
}

.cancel-btn:hover {
  border-color: #1890ff;
  color: #1890ff;
}

.save-btn {
  padding: 8px 16px;
  border: 1px solid #1890ff;
  background-color: #1890ff;
  color: white;
  font-size: 14px;
  cursor: pointer;
  transition: all 0.3s;
  border-radius: 4px;
}

.save-btn:hover {
  background-color: #40a9ff;
}

.content-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: 16px;
}

.content-title {
  font-size: 18px;
  font-weight: 600;
  margin: 0;
  color: #333;
}

.clear-btn {
  padding: 6px 12px;
  border: 1px solid #d9d9d9;
  background-color: white;
  color: #666;
  font-size: 12px;
  cursor: pointer;
  transition: all 0.3s;
  border-radius: 4px;
}

.clear-btn:hover {
  border-color: #ff4d4f;
  color: #ff4d4f;
}

.empty-state {
  text-align: center;
  padding: 40px;
  color: #999;
  font-size: 14px;
}

.item-list {
  display: flex;
  flex-direction: column;
  gap: 12px;
}

.item {
  padding: 12px;
  border-radius: 8px;
  background-color: #f9f9f9;
  cursor: pointer;
  transition: all 0.3s;
}

.item:hover {
  background-color: #f0f0f0;
}

.item-content {
  display: flex;
  flex-direction: column;
  gap: 8px;
}

.item-title {
  font-size: 16px;
  font-weight: 500;
  margin: 0;
  color: #333;
  overflow: hidden;
  text-overflow: ellipsis;
  display: -webkit-box;
  -webkit-line-clamp: 2;
  -webkit-box-orient: vertical;
}

.item-meta {
  font-size: 12px;
  color: #999;
  display: flex;
  gap: 12px;
}

@media (max-width: 768px) {
  .tabs {
    flex-wrap: wrap;
  }
  
  .logout-btn {
    margin-left: 0;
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