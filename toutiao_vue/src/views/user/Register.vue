<script setup>
import { ref } from 'vue';
import { useRouter } from 'vue-router';
import { register } from '@/api/user';

const router = useRouter();

const form = ref({
  username: '',
  password: '',
  confirmPassword: '',
  email: ''
});

const errors = ref({
  username: '',
  password: '',
  confirmPassword: '',
  email: '',
  general: ''
});

const isSubmitting = ref(false);

function validateForm() {
  let isValid = true;
  
  errors.value = {
    username: '',
    password: '',
    confirmPassword: '',
    email: '',
    general: ''
  };
  
  if (!form.value.username.trim()) {
    errors.value.username = '请输入用户名';
    isValid = false;
  } else if (form.value.username.length < 3) {
    errors.value.username = '用户名长度不能少于3位';
    isValid = false;
  }
  
  if (!form.value.password.trim()) {
    errors.value.password = '请输入密码';
    isValid = false;
  } else if (form.value.password.length < 6) {
    errors.value.password = '密码长度不能少于6位';
    isValid = false;
  }
  
  if (!form.value.confirmPassword.trim()) {
    errors.value.confirmPassword = '请确认密码';
    isValid = false;
  } else if (form.value.password !== form.value.confirmPassword) {
    errors.value.confirmPassword = '两次输入的密码不一致';
    isValid = false;
  }
  
  if (!form.value.email.trim()) {
    errors.value.email = '请输入邮箱';
    isValid = false;
  } else if (!/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(form.value.email)) {
    errors.value.email = '请输入有效的邮箱地址';
    isValid = false;
  }
  
  return isValid;
}

async function handleSubmit() {
  if (!validateForm()) return;
  
  try {
    isSubmitting.value = true;
    await register(form.value);
    router.push('/user/login');
  } catch (error) {
    errors.value.general = '注册失败，请稍后重试';
    console.error('Registration failed:', error);
  } finally {
    isSubmitting.value = false;
  }
}

function goToLogin() {
  router.push('/user/login');
}
</script>

<template>
  <div class="register-container">
    <div class="register-box">
      <h2 class="register-title">注册</h2>
      
      <form class="register-form" @submit.prevent="handleSubmit">
        <div v-if="errors.general" class="general-error">{{ errors.general }}</div>
        
        <div class="form-item">
          <label class="form-label">用户名</label>
          <input 
            type="text" 
            v-model="form.username" 
            class="form-input"
            :class="{ error: errors.username }"
            placeholder="请输入用户名（至少3位）"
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
            placeholder="请输入密码（至少6位）"
          />
          <span v-if="errors.password" class="error-message">{{ errors.password }}</span>
        </div>
        
        <div class="form-item">
          <label class="form-label">确认密码</label>
          <input 
            type="password" 
            v-model="form.confirmPassword" 
            class="form-input"
            :class="{ error: errors.confirmPassword }"
            placeholder="请再次输入密码"
          />
          <span v-if="errors.confirmPassword" class="error-message">{{ errors.confirmPassword }}</span>
        </div>
        
        <div class="form-item">
          <label class="form-label">邮箱</label>
          <input 
            type="email" 
            v-model="form.email" 
            class="form-input"
            :class="{ error: errors.email }"
            placeholder="请输入邮箱地址"
          />
          <span v-if="errors.email" class="error-message">{{ errors.email }}</span>
        </div>
        
        <button type="submit" class="btn-submit" :disabled="isSubmitting">
          <span v-if="isSubmitting">注册中...</span>
          <span v-else>注册</span>
        </button>
        
        <div class="login-link">
          已有账号？<a href="#" @click.prevent="goToLogin">立即登录</a>
        </div>
      </form>
    </div>
  </div>
</template>

<style scoped>
.register-container {
  display: flex;
  align-items: center;
  justify-content: center;
  min-height: 400px;
  padding: 20px;
}

.register-box {
  width: 100%;
  max-width: 400px;
  padding: 32px;
  background-color: white;
  border-radius: 8px;
  box-shadow: 0 4px 12px rgba(0, 0, 0, 0.1);
}

.register-title {
  font-size: 24px;
  font-weight: 600;
  margin: 0 0 24px 0;
  text-align: center;
  color: #333;
}

.register-form {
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

.login-link {
  text-align: center;
  font-size: 14px;
  color: #666;
}

.login-link a {
  color: #1890ff;
  text-decoration: none;
}

.login-link a:hover {
  text-decoration: underline;
}

@media (max-width: 768px) {
  .register-box {
    padding: 24px;
  }
  
  .register-title {
    font-size: 20px;
  }
}
</style>