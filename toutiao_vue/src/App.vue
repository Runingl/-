<script setup>
import { computed } from 'vue';
import { useRouter } from 'vue-router';
import { useUserStore } from './store/user';

const router = useRouter();
const userStore = useUserStore();

const isLoggedIn = computed(() => userStore.isLoggedIn);

function logout() {
  userStore.logout();
  router.push('/user/login');
}
</script>

<template>
  <div class="app-container">
    <header class="app-header">
      <div class="logo" @click="router.push('/')">头条新闻</div>
      <nav class="app-nav">
        <router-link to="/" class="nav-item">首页</router-link>
        <template v-if="isLoggedIn">
          <router-link to="/news/create" class="nav-item">发布新闻</router-link>
          <router-link to="/favorite" class="nav-item">收藏</router-link>
          <router-link to="/history" class="nav-item">历史</router-link>
          <router-link to="/ai/chat" class="nav-item">AI 聊天</router-link>
          <router-link to="/user/profile" class="nav-item">个人中心</router-link>
          <span class="nav-item logout" @click="logout">退出</span>
        </template>
        <template v-else>
          <router-link to="/user/login" class="nav-item">登录</router-link>
          <router-link to="/user/register" class="nav-item">注册</router-link>
        </template>
      </nav>
    </header>
    <main class="app-main">
      <router-view />
    </main>
  </div>
</template>

<style>
* {
  margin: 0;
  padding: 0;
  box-sizing: border-box;
}

body {
  font-family: Arial, sans-serif;
  line-height: 1.6;
  color: #333;
}

.app-container {
  min-height: 100vh;
  display: flex;
  flex-direction: column;
}

.app-header {
  background-color: #fff;
  box-shadow: 0 2px 4px rgba(0, 0, 0, 0.1);
  padding: 0 20px;
  height: 60px;
  display: flex;
  align-items: center;
  justify-content: space-between;
  position: sticky;
  top: 0;
  z-index: 100;
}

.logo {
  font-size: 24px;
  font-weight: bold;
  color: #ff4d4f;
  cursor: pointer;
}

.app-nav {
  display: flex;
  gap: 20px;
}

.nav-item {
  text-decoration: none;
  color: #333;
  font-size: 16px;
  padding: 8px 12px;
  border-radius: 4px;
  transition: all 0.3s;
}

.nav-item:hover {
  color: #ff4d4f;
  background-color: #f5f5f5;
}

.logout {
  cursor: pointer;
}

.app-main {
  flex: 1;
  padding: 20px;
  max-width: 1200px;
  margin: 0 auto;
  width: 100%;
}

@media (max-width: 768px) {
  .app-header {
    padding: 0 10px;
  }
  
  .app-nav {
    gap: 10px;
  }
  
  .nav-item {
    font-size: 14px;
    padding: 6px 10px;
  }
  
  .app-main {
    padding: 10px;
  }
}
</style>
