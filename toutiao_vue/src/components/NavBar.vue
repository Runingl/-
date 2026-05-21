<script setup>
import { ref, onMounted, watch } from 'vue';
import { useRouter, useRoute } from 'vue-router';
import { useUserStore } from '@/store/user';

const router = useRouter();
const route = useRoute();
const userStore = useUserStore();

const isMenuOpen = ref(false);

const navItems = [
  { path: '/news', label: '首页' },
  { path: '/news/publish', label: '发布新闻' },
  { path: '/ai/chat', label: 'AI助手' }
];

onMounted(() => {
  const token = localStorage.getItem('token');
  if (token) {
    userStore.setToken(token);
    const userInfo = localStorage.getItem('userInfo');
    if (userInfo) {
      userStore.setUserInfo(JSON.parse(userInfo));
    }
  }
});

function handleNavClick(path) {
  router.push(path);
  isMenuOpen.value = false;
}

function goToLogin() {
  router.push('/user/login');
}

function goToUserCenter() {
  router.push('/user/center');
  isMenuOpen.value = false;
}

function handleLogout() {
  userStore.logout();
  localStorage.removeItem('token');
  localStorage.removeItem('userInfo');
  router.push('/news');
  isMenuOpen.value = false;
}

function toggleMenu() {
  isMenuOpen.value = !isMenuOpen.value;
}
</script>

<template>
  <nav class="navbar">
    <div class="navbar-container">
      <div class="navbar-brand" @click="handleNavClick('/news')">
        <h1>头条新闻</h1>
      </div>
      
      <div class="navbar-links">
        <button 
          v-for="item in navItems" 
          :key="item.path"
          class="nav-link"
          :class="{ active: route.path === item.path }"
          @click="handleNavClick(item.path)"
        >
          {{ item.label }}
        </button>
      </div>
      
      <div class="navbar-user">
        <div v-if="userStore.isLoggedIn" class="user-menu">
          <button class="user-btn" @click="isMenuOpen = !isMenuOpen">
            <el-icon><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1024 1024"><path fill="currentColor" d="M512 64a448 448 0 1 1 0 896 448 448 0 0 1 0-896zm0 140.8a307.2 307.2 0 1 0 0 614.4 307.2 307.2 0 0 0 0-614.4z" opacity=".3"></path><path fill="currentColor" d="M512 384c-70.4 0-128 57.6-128 128s57.6 128 128 128 128-57.6 128-128-57.6-128-128-128z" opacity=".3"></path><path fill="currentColor" d="M800 320H224c-17.6 0-32 14.4-32 32v544c0 17.6 14.4 32 32 32h576c17.6 0 32-14.4 32-32V352c0-17.6-14.4-32-32-32zM512 704c-70.4 0-128-57.6-128-128s57.6-128 128-128 128 57.6 128 128-57.6 128-128 128z"></path></svg></el-icon>
            <span>{{ userStore.username }}</span>
          </button>
          
          <div v-if="isMenuOpen" class="dropdown-menu">
            <button class="dropdown-item" @click="goToUserCenter">个人中心</button>
            <button class="dropdown-item logout" @click="handleLogout">退出登录</button>
          </div>
        </div>
        
        <button v-else class="login-btn" @click="goToLogin">登录</button>
      </div>
      
      <button class="mobile-menu-btn" @click="toggleMenu">
        <el-icon><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1024 1024"><path fill="currentColor" d="M128 256h768c17.6 0 32-14.4 32-32s-14.4-32-32-32H128c-17.6 0-32 14.4-32 32s14.4 32 32 32zm0 256h768c17.6 0 32-14.4 32-32s-14.4-32-32-32H128c-17.6 0-32 14.4-32 32s14.4 32 32 32zm0 256h768c17.6 0 32-14.4 32-32s-14.4-32-32-32H128c-17.6 0-32 14.4-32 32s14.4 32 32 32z"></path></svg></el-icon>
      </button>
    </div>
    
    <div v-if="isMenuOpen" class="mobile-menu">
      <button 
        v-for="item in navItems" 
        :key="item.path"
        class="mobile-nav-link"
        :class="{ active: route.path === item.path }"
        @click="handleNavClick(item.path)"
      >
        {{ item.label }}
      </button>
      
      <div class="mobile-user">
        <button v-if="userStore.isLoggedIn" class="mobile-user-btn" @click="goToUserCenter">
          {{ userStore.username }} - 个人中心
        </button>
        <button v-else class="mobile-login-btn" @click="goToLogin">登录</button>
      </div>
    </div>
  </nav>
</template>

<style scoped>
.navbar {
  background-color: #fff;
  box-shadow: 0 2px 8px rgba(0, 0, 0, 0.09);
  position: sticky;
  top: 0;
  z-index: 100;
}

.navbar-container {
  max-width: 1200px;
  margin: 0 auto;
  padding: 0 20px;
  display: flex;
  align-items: center;
  justify-content: space-between;
  height: 64px;
}

.navbar-brand h1 {
  margin: 0;
  font-size: 20px;
  font-weight: 600;
  color: #1890ff;
  cursor: pointer;
}

.navbar-links {
  display: flex;
  gap: 20px;
}

.nav-link {
  padding: 8px 16px;
  border: none;
  background-color: transparent;
  font-size: 14px;
  color: #333;
  cursor: pointer;
  transition: all 0.3s;
  border-radius: 4px;
}

.nav-link:hover {
  background-color: #f5f5f5;
}

.nav-link.active {
  color: #1890ff;
  font-weight: 500;
}

.navbar-user {
  display: flex;
  align-items: center;
}

.user-menu {
  position: relative;
}

.user-btn {
  display: flex;
  align-items: center;
  gap: 8px;
  padding: 8px 12px;
  border: none;
  background-color: #f5f5f5;
  border-radius: 4px;
  font-size: 14px;
  cursor: pointer;
  transition: all 0.3s;
}

.user-btn:hover {
  background-color: #e6f7ff;
}

.dropdown-menu {
  position: absolute;
  right: 0;
  top: 100%;
  margin-top: 8px;
  background-color: white;
  border-radius: 4px;
  box-shadow: 0 4px 12px rgba(0, 0, 0, 0.15);
  padding: 8px 0;
  min-width: 140px;
}

.dropdown-item {
  display: block;
  width: 100%;
  padding: 8px 16px;
  border: none;
  background-color: transparent;
  font-size: 14px;
  color: #333;
  cursor: pointer;
  text-align: left;
  transition: all 0.3s;
}

.dropdown-item:hover {
  background-color: #f5f5f5;
}

.dropdown-item.logout {
  color: #ff4d4f;
}

.login-btn {
  padding: 8px 16px;
  border: 1px solid #1890ff;
  background-color: white;
  color: #1890ff;
  font-size: 14px;
  cursor: pointer;
  transition: all 0.3s;
  border-radius: 4px;
}

.login-btn:hover {
  background-color: #e6f7ff;
}

.mobile-menu-btn {
  display: none;
  padding: 8px;
  border: none;
  background-color: transparent;
  cursor: pointer;
}

.mobile-menu {
  display: none;
  padding: 16px 20px;
  background-color: #fff;
  border-top: 1px solid #f0f0f0;
}

.mobile-nav-link {
  display: block;
  width: 100%;
  padding: 12px 0;
  border: none;
  background-color: transparent;
  font-size: 16px;
  color: #333;
  cursor: pointer;
  text-align: left;
  transition: all 0.3s;
  border-bottom: 1px solid #f0f0f0;
}

.mobile-nav-link:last-of-type {
  border-bottom: none;
}

.mobile-nav-link:hover {
  color: #1890ff;
}

.mobile-nav-link.active {
  color: #1890ff;
  font-weight: 500;
}

.mobile-user {
  margin-top: 16px;
  padding-top: 16px;
  border-top: 1px solid #f0f0f0;
}

.mobile-user-btn,
.mobile-login-btn {
  display: block;
  width: 100%;
  padding: 12px;
  border: none;
  background-color: #f5f5f5;
  font-size: 14px;
  cursor: pointer;
  border-radius: 4px;
  transition: all 0.3s;
}

.mobile-user-btn:hover,
.mobile-login-btn:hover {
  background-color: #e6f7ff;
}

@media (max-width: 768px) {
  .navbar-links,
  .navbar-user {
    display: none;
  }
  
  .mobile-menu-btn {
    display: block;
  }
  
  .mobile-menu {
    display: block;
  }
}
</style>