<script setup>
import { ref, reactive, onMounted } from 'vue';
import { useRouter } from 'vue-router';
import { getCurrentUser, updateUserInfo, changePassword } from '@/api/user';
import { useUserStore } from '@/store/user';

const router = useRouter();
const userStore = useUserStore();

const userInfo = ref(null);
const loading = ref(false);
const error = ref('');
const success = ref('');

const activeTab = ref('info');

const updateForm = reactive({
  username: '',
  email: '',
  phone: ''
});

const passwordForm = reactive({
  oldPassword: '',
  newPassword: '',
  confirmPassword: ''
});

onMounted(async () => {
  await loadUserInfo();
});

async function loadUserInfo() {
  try {
    loading.value = true;
    const response = await getCurrentUser();
    userInfo.value = response.data;
    updateForm.username = userInfo.value.username;
    updateForm.email = userInfo.value.email || '';
    updateForm.phone = userInfo.value.phone || '';
  } catch (err) {
    error.value = '获取用户信息失败';
  } finally {
    loading.value = false;
  }
}

async function handleUpdate() {
  try {
    loading.value = true;
    error.value = '';
    success.value = '';
    
    await updateUserInfo(updateForm);
    success.value = '更新成功';
    await loadUserInfo();
  } catch (err) {
    error.value = err.response?.data?.message || '更新失败';
  } finally {
    loading.value = false;
  }
}

async function handleChangePassword() {
  if (passwordForm.newPassword !== passwordForm.confirmPassword) {
    error.value = '两次输入的密码不一致';
    return;
  }
  
  try {
    loading.value = true;
    error.value = '';
    success.value = '';
    
    await changePassword(passwordForm.oldPassword, passwordForm.newPassword);
    success.value = '密码修改成功';
    passwordForm.oldPassword = '';
    passwordForm.newPassword = '';
    passwordForm.confirmPassword = '';
  } catch (err) {
    error.value = err.response?.data?.message || '密码修改失败';
  } finally {
    loading.value = false;
  }
}

function logout() {
  userStore.logout();
  router.push('/user/login');
}

// 当切换标签页时
function handleTabChange(tab) {
  activeTab.value = tab;
}
</script>

<template>
  <div class="profile-container">
    <h2 class="page-title">个人中心</h2>
    
    <div v-if="loading" class="loading">
      <el-icon><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1024 1024"><path fill="currentColor" d="M512 64a448 448 0 1 1 0 896 448 448 0 0 1 0-896zm0 140.8a307.2 307.2 0 1 0 0 614.4 307.2 307.2 0 0 0 0-614.4z" opacity=".3"></path><path fill="currentColor" d="M685.44 757.44a307.2 307.2 0 0 1-435.2 0l-45.248-45.248a307.2 307.2 0 0 1 435.2-435.2l45.248 45.248a307.2 307.2 0 0 1 0 435.2z"></path></svg></el-icon>
        加载中...
      </div>
      
    <div v-else-if="userInfo" class="profile-content">
      <div class="tabs">
        <div 
          class="tab-item" 
          :class="{ active: activeTab === 'info' }"
          @click="handleTabChange('info')"
        >
          个人信息
        </div>
        <div 
          class="tab-item" 
          :class="{ active: activeTab === 'password' }"
          @click="handleTabChange('password')"
        >
          修改密码
        </div>
      </div>
      
      <div class="tab-content">
        <div v-if="activeTab === 'info'" class="info-form">
          <div class="form-group">
            <label for="username">用户名</label>
            <input 
              type="text" 
              id="username" 
              v-model="updateForm.username" 
              class="form-input"
            />
          </div>
          
          <div class="form-group">
            <label for="email">邮箱</label>
            <input 
              type="email" 
              id="email" 
              v-model="updateForm.email" 
              class="form-input"
              placeholder="请输入邮箱"
            />
          </div>
          
          <div class="form-group">
            <label for="phone">手机号</label>
            <input 
              type="tel" 
              id="phone" 
              v-model="updateForm.phone" 
              class="form-input"
              placeholder="请输入手机号"
            />
          </div>
          
          <div v-if="error" class="error-message">
            {{ error }}
          </div>
          
          <div v-if="success" class="success-message">
            {{ success }}
          </div>
          
          <button 
            class="update-btn" 
            @click="handleUpdate"
            :disabled="loading"
          >
            <span v-if="loading">更新中...</span>
            <span v-else>更新信息</span>
          </button>
        </div>
        
        <div v-else-if="activeTab === 'password'" class="password-form">
          <div class="form-group">
            <label for="oldPassword">旧密码</label>
            <input 
              type="password" 
              id="oldPassword" 
              v-model="passwordForm.oldPassword" 
              class="form-input"
              placeholder="请输入旧密码"
            />
          </div>
          
          <div class="form-group">
            <label for="newPassword">新密码</label>
            <input 
              type="password" 
              id="newPassword" 
              v-model="passwordForm.newPassword" 
              class="form-input"
              placeholder="请输入新密码"
            />
          </div>
          
          <div class="form-group">
            <label for="confirmPassword">确认新密码</label>
            <input 
              type="password" 
              id="confirmPassword" 
              v-model="passwordForm.confirmPassword" 
              class="form-input"
              placeholder="请再次输入新密码"
            />
          </div>
          
          <div v-if="error" class="error-message">
            {{ error }}
          </div>
          
          <div v-if="success" class="success-message">
            {{ success }}
          </div>
          
          <button 
            class="update-btn" 
            @click="handleChangePassword"
            :disabled="loading"
          >
            <span v-if="loading">修改中...</span>
            <span v-else>修改密码</span>
          </button>
        </div>
      </div>
      
      <div class="logout-section">
        <button class="logout-btn" @click="logout">退出登录</button>
      </div>
    </div>
    
    <div v-else class="error">
      加载失败，请刷新页面重试
    </div>
  </div>
</template>

<style scoped>
.profile-container {
  max-width: 800px;
  margin: 0 auto;
}

.page-title {
  margin-bottom: 24px;
  font-size: 24px;
  font-weight: 600;
  color: #333;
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

.profile-content {
  background-color: white;
  border-radius: 8px;
  box-shadow: 0 2px 8px rgba(0, 0, 0, 0.09);
  padding: 24px;
}

.tabs {
  display: flex;
  border-bottom: 1px solid #f0f0f0;
  margin-bottom: 24px;
}

.tab-item {
  padding: 12px 24px;
  cursor: pointer;
  font-size: 16px;
  font-weight: 500;
  color: #666;
  border-bottom: 2px solid transparent;
  transition: all 0.3s;
}

.tab-item:hover {
  color: #1890ff;
}

.tab-item.active {
  color: #1890ff;
  border-bottom-color: #1890ff;
}

.tab-content {
  min-height: 300px;
}

.form-group {
  margin-bottom: 20px;
}

.form-group label {
  display: block;
  margin-bottom: 8px;
  font-size: 14px;
  font-weight: 500;
  color: #333;
}

.form-input {
  width: 100%;
  padding: 12px;
  border: 1px solid #d9d9d9;
  border-radius: 4px;
  font-size: 14px;
  transition: all 0.3s;
}

.form-input:focus {
  outline: none;
  border-color: #1890ff;
  box-shadow: 0 0 0 2px rgba(24, 144, 255, 0.2);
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

.success-message {
  margin-bottom: 16px;
  padding: 8px 12px;
  background-color: #f6ffed;
  border: 1px solid #b7eb8f;
  border-radius: 4px;
  color: #52c41a;
  font-size: 14px;
}

.update-btn {
  padding: 10px 24px;
  background-color: #1890ff;
  border: none;
  border-radius: 4px;
  color: white;
  font-size: 14px;
  font-weight: 500;
  cursor: pointer;
  transition: all 0.3s;
}

.update-btn:hover {
  background-color: #40a9ff;
}

.update-btn:disabled {
  background-color: #d9d9d9;
  cursor: not-allowed;
}

.logout-section {
  margin-top: 32px;
  text-align: right;
  border-top: 1px solid #f0f0f0;
  padding-top: 24px;
}

.logout-btn {
  padding: 10px 24px;
  background-color: #ff4d4f;
  border: none;
  border-radius: 4px;
  color: white;
  font-size: 14px;
  font-weight: 500;
  cursor: pointer;
  transition: all 0.3s;
}

.logout-btn:hover {
  background-color: #ff7875;
}

@media (max-width: 768px) {
  .profile-content {
    padding: 16px;
  }
  
  .tab-item {
    padding: 10px 16px;
    font-size: 14px;
  }
  
  .page-title {
    font-size: 20px;
  }
}
</style>