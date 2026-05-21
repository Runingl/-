<script setup>
import { ref } from 'vue';
import { useRouter } from 'vue-router';
import { login } from '@/api/user';
import { useUserStore } from '@/store/user';

const router = useRouter();
const userStore = useUserStore();

const form = ref({
  username: '',
  password: ''
});

const errors = ref({
  username: '',
  password: '',
  general: ''
});

const isSubmitting = ref(false);

function validateForm() {
  let isValid = true;
  
  errors.value = {
    username: '',
    password: '',
    general: ''
  };
  
  if (!form.value.username.trim()) {
    errors.value.username = '请输入用户名';
    isValid = false;
  }
  
  if (!form.value.password.trim()) {
    errors.value.password = '请输入密码';
    isValid = false;
  } else if (form.value.password.length < 6) {
    errors.value.password = '密码长度不能少于6位';
    isValid = false;
  }
  
  return isValid;
}

async function handleSubmit() {
  if (!validateForm()) return;
  
  try {
    isSubmitting.value = true;
    const response = await login(form.value);
    const { token, userInfo } = response.data;
    
    userStore.login(token, userInfo);
    
    localStorage.setItem('token', token);
    localStorage.setItem('userInfo', JSON.stringify(userInfo));
    
    router.push('/news');
  } catch (error) {
    errors.value.general = '登录失败，请检查用户名和密码';
    console.error('Login failed:', error);
  } finally {
    isSubmitting.value = false;
  }
}

function goToRegister() {
  router.push('/user/register');
}
</script>

<template>
  <div class="login-container">
    <div class="login-box">
      <h2 class="login-title">登录</h2>
      
      <form class="login-form" @submit.prevent="handleSubmit">
        <div v-if="errors.general" class="general-error">{{ errors.general }}</div>
        
        <div class="form-item">
          <label class="form-label">用户名</label>
          <input 
            type="text" 
            v-model="form.username" 
            class="form-input"
            :class="{ error: errors.username }"
            placeholder="请输入用户名"
          />
          <span v-if="errors.username" class="error-message">{{ errors.username }}</span>
        </div>
        
        <div class="form-item">
          <label class="form-label">密码</label>
          <input 
            type="password" 
            v-model="form.password" 
            class="form-input"
            :class="{ error: errors.password }"
            placeholder="请输入密码"
          />
          <span v-if="errors.password" class="error-message">{{ errors.password }}</span>
        </div>
        
        <button type="submit" class="btn-submit" :disabled="isSubmitting">
          <span v-if="isSubmitting">登录中...</span>
          <span v-else>登录</span>
        </button>
        
        <div class="register-link">
          还没有账号？<a href="#" @click.prevent="goToRegister">立即注册</a>
        </div>
      </form>
    </div>
  </div>
</template>

<style scoped>
.login-container {
  display: flex;
  align-items: center;
  justify-content: center;
  min-height: 400px;
  padding: 20px;
}

.login-box {
  width: 100%;
  max-width: 400px;
  padding: 32px;
  background-color: white;
  border-radius: 8px;
  box-shadow: 0 4px 12px rgba(0, 0, 0, 0.1);
}

.login-title {
  font-size: 24px;
  font-weight: 600;
  margin: 0 0 24px 0;
  text-align: center;
  color: #333;
}

.login-form {
  display: flex;
  flex-direction: column;
  gap: 16px;
}

.general-error {
  padding: 12px;
  background-color: #fff1f0;
  color: #ff4d4f;
  border-radius: 4px;
  font-size: 14px;
  text-align: center;
}

.form-item {
  display: flex;
  flex-direction: column;
  gap: 8px;
}

.form-label {
  font-size: 14px;
  font-weight: 500;
  color: #333;
}

.form-input {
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

.form-input.error {
  border-color: #ff4d4f;
}

.error-message {
  font-size: 12px;
  color: #ff4d4f;
}

.btn-submit {
  padding: 12px;
  background-color: #1890ff;
  color: white;
  border: none;
  border-radius: 4px;
  font-size: 14px;
  font-weight: 500;
  cursor: pointer;
  transition: all 0.3s;
}

.btn-submit:hover {
  background-color: #40a9ff;
}

.btn-submit:disabled {
  background-color: #91caff;
  cursor: not-allowed;
}

.register-link {
  text-align: center;
  font-size: 14px;
  color: #666;
}

.register-link a {
  color: #1890ff;
  text-decoration: none;
}

.register-link a:hover {
  text-decoration: underline;
}

@media (max-width: 768px) {
  .login-box {
    padding: 24px;
  }
  
  .login-title {
    font-size: 20px;
  }
}
</style>