<script setup>
import { computed, onMounted } from 'vue';
import { useRoute, useRouter } from 'vue-router';

const route = useRoute();
const router = useRouter();

const errorCode = computed(() => route.params.code || '404');
const errorMessage = computed(() => {
  const messages = {
    '404': '页面不存在',
    '401': '请先登录',
    '403': '没有权限访问',
    '500': '服务器内部错误',
    'default': '发生了一些错误'
  };
  return route.params.message || messages[errorCode.value] || messages.default;
});

const errorDescription = computed(() => {
  const descriptions = {
    '404': '抱歉，您访问的页面不存在或已被移除。',
    '401': '您需要登录才能访问此页面。',
    '403': '抱歉，您没有权限访问此页面。',
    '500': '抱歉，服务器内部出现错误，请稍后重试。',
    'default': '抱歉，发生了一些错误，请稍后重试。'
  };
  return descriptions[errorCode.value] || descriptions.default;
});

function goHome() {
  router.push('/');
}

function goBack() {
  router.back();
}

onMounted(() => {
  // 添加页面加载动画
  const container = document.querySelector('.error-container');
  if (container) {
    container.classList.add('animate-in');
  }
});
</script>

<template>
  <div class="error-page">
    <div class="error-container">
      <div class="error-animation">
        <div class="circle"></div>
        <div class="circle"></div>
        <div class="circle"></div>
      </div>
      <div class="error-message">{{ errorMessage }}</div>
      <div class="error-description">{{ errorDescription }}</div>
      <div class="error-buttons">
        <button class="back-btn" @click="goBack">返回上一页</button>
        <button class="home-btn" @click="goHome">返回首页</button>
      </div>
    </div>
  </div>
</template>

<style scoped>
.error-page {
  min-height: 100vh;
  display: flex;
  align-items: center;
  justify-content: center;
  background-color: #f8f9fa;
  padding: 20px;
}

.error-container {
  text-align: center;
  background-color: white;
  padding: 60px 40px;
  border-radius: 12px;
  box-shadow: 0 4px 12px rgba(0, 0, 0, 0.08);
  max-width: 500px;
  width: 100%;
  transform: translateY(20px);
  opacity: 0;
  transition: all 0.6s cubic-bezier(0.175, 0.885, 0.32, 1.275);
}

.error-container.animate-in {
  transform: translateY(0);
  opacity: 1;
}

.error-animation {
  display: flex;
  justify-content: center;
  gap: 12px;
  margin-bottom: 32px;
}

.circle {
  width: 24px;
  height: 24px;
  background-color: #ff6b6b;
  border-radius: 50%;
  animation: bounce 1.4s infinite ease-in-out both;
}

.circle:nth-child(1) {
  animation-delay: -0.32s;
}

.circle:nth-child(2) {
  animation-delay: -0.16s;
}

.error-message {
  font-size: 20px;
  font-weight: 600;
  color: #333;
  margin-bottom: 16px;
}

.error-description {
  font-size: 14px;
  color: #666;
  margin-bottom: 40px;
  line-height: 1.5;
}

.error-buttons {
  display: flex;
  gap: 12px;
  justify-content: center;
  flex-wrap: wrap;
}

.back-btn,
.home-btn {
  padding: 10px 24px;
  border: none;
  border-radius: 6px;
  font-size: 14px;
  font-weight: 500;
  cursor: pointer;
  transition: all 0.3s ease;
  min-width: 100px;
}

.back-btn {
  background-color: #f5f5f5;
  color: #333;
  border: 1px solid #e0e0e0;
}

.back-btn:hover {
  background-color: #e0e0e0;
  transform: translateY(-2px);
  box-shadow: 0 4px 8px rgba(0, 0, 0, 0.1);
}

.home-btn {
  background-color: #ff6b6b;
  color: white;
}

.home-btn:hover {
  background-color: #ff5252;
  transform: translateY(-2px);
  box-shadow: 0 4px 8px rgba(255, 107, 107, 0.3);
}

@keyframes bounce {
  0%, 80%, 100% {
    transform: scale(0);
  }
  40% {
    transform: scale(1);
  }
}

@media (max-width: 768px) {
  .error-container {
    padding: 40px 24px;
  }
  
  .error-message {
    font-size: 18px;
  }
  
  .error-description {
    font-size: 13px;
  }
  
  .error-buttons {
    flex-direction: column;
    align-items: center;
  }
  
  .back-btn,
  .home-btn {
    width: 100%;
    max-width: 180px;
  }
}

@media (max-width: 480px) {
  .error-container {
    padding: 30px 16px;
  }
  
  .error-animation {
    gap: 8px;
  }
  
  .circle {
    width: 20px;
    height: 20px;
  }
}
</style>