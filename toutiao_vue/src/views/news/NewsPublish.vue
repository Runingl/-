<script setup>
import { ref, onMounted } from 'vue';
import { useRouter } from 'vue-router';
import { getCategories, publishNews } from '@/api/news';
import { getCurrentUser } from '@/api/user';
import { useUserStore } from '@/store/user';

const router = useRouter();
const userStore = useUserStore();

const categories = ref([]);
const loading = ref(false);
const isSubmitting = ref(false);

const form = ref({
  title: '',
  description: '',
  content: '',
  image: '',
  author: '',
  categoryId: 0
});

const errors = ref({
  title: '',
  description: '',
  content: '',
  categoryId: ''
});

onMounted(async () => {
  await updateUserInfo();
  await loadCategories();
  
  if (userStore.username) {
    form.value.author = userStore.username;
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

async function loadCategories() {
  try {
    loading.value = true;
    const response = await getCategories();
    categories.value = response.data;
  } catch (error) {
    categories.value = [
      { id: 1, name: '综合' },
      { id: 2, name: '科技' },
      { id: 3, name: '娱乐' },
      { id: 4, name: '体育' },
      { id: 5, name: '财经' }
    ];
  } finally {
    loading.value = false;
  }
}

function validateForm() {
  let isValid = true;
  
  errors.value = {
    title: '',
    description: '',
    content: '',
    categoryId: ''
  };
  
  if (!form.value.title.trim()) {
    errors.value.title = '请输入新闻标题';
    isValid = false;
  } else if (form.value.title.length > 100) {
    errors.value.title = '标题长度不能超过100个字符';
    isValid = false;
  }
  
  if (!form.value.description.trim()) {
    errors.value.description = '请输入新闻描述';
    isValid = false;
  } else if (form.value.description.length > 200) {
    errors.value.description = '描述长度不能超过200个字符';
    isValid = false;
  }
  
  if (!form.value.content.trim()) {
    errors.value.content = '请输入新闻内容';
    isValid = false;
  }
  
  if (!form.value.categoryId || form.value.categoryId === 0) {
    errors.value.categoryId = '请选择新闻分类';
    isValid = false;
  }
  
  return isValid;
}

async function handleSubmit() {
  if (!validateForm()) return;
  
  if (!userStore.isLoggedIn) {
    router.push('/user/login');
    return;
  }
  
  try {
    isSubmitting.value = true;
    await publishNews(form.value);
    router.push('/news');
  } catch (error) {
    console.error('Failed to publish news:', error);
  } finally {
    isSubmitting.value = false;
  }
}
</script>

<template>
  <div class="publish-container">
    <h2 class="publish-title">发布新闻</h2>
    
    <div v-if="loading" class="loading">
      加载中...
    </div>
    
    <form v-else class="publish-form" @submit.prevent="handleSubmit">
      <div class="form-item">
        <label class="form-label">新闻标题</label>
        <input 
          type="text" 
          v-model="form.title" 
          class="form-input"
          :class="{ error: errors.title }"
          placeholder="请输入新闻标题（不超过100字符）"
        />
        <span v-if="errors.title" class="error-message">{{ errors.title }}</span>
      </div>
      
      <div class="form-item">
        <label class="form-label">新闻描述</label>
        <textarea 
          v-model="form.description" 
          class="form-textarea"
          :class="{ error: errors.description }"
          placeholder="请输入新闻描述（不超过200字符）"
          rows="3"
        ></textarea>
        <span v-if="errors.description" class="error-message">{{ errors.description }}</span>
      </div>
      
      <div class="form-item">
        <label class="form-label">新闻分类</label>
        <select 
          v-model="form.categoryId" 
          class="form-select"
          :class="{ error: errors.categoryId }"
        >
          <option value="0">请选择新闻分类</option>
          <option v-for="category in categories" :key="category.id" :value="category.id">
            {{ category.name }}
          </option>
        </select>
        <span v-if="errors.categoryId" class="error-message">{{ errors.categoryId }}</span>
      </div>
      
      <div class="form-item">
        <label class="form-label">封面图片</label>
        <input 
          type="text" 
          v-model="form.image" 
          class="form-input"
          placeholder="请输入封面图片URL（可选）"
        />
      </div>
      
      <div class="form-item">
        <label class="form-label">作者</label>
        <input 
          type="text" 
          v-model="form.author" 
          class="form-input"
          placeholder="请输入作者名称"
        />
      </div>
      
      <div class="form-item">
        <label class="form-label">新闻内容</label>
        <textarea 
          v-model="form.content" 
          class="form-textarea content-textarea"
          :class="{ error: errors.content }"
          placeholder="请输入新闻内容"
          rows="15"
        ></textarea>
        <span v-if="errors.content" class="error-message">{{ errors.content }}</span>
      </div>
      
      <div class="form-actions">
        <button type="button" class="btn btn-cancel" @click="router.push('/news')">取消</button>
        <button type="submit" class="btn btn-submit" :disabled="isSubmitting">
          <span v-if="isSubmitting">发布中...</span>
          <span v-else>发布新闻</span>
        </button>
      </div>
    </form>
  </div>
</template>

<style scoped>
.publish-container {
  max-width: 700px;
  margin: 0 auto;
  padding: 20px;
}

.publish-title {
  font-size: 24px;
  font-weight: 600;
  margin-bottom: 24px;
  color: #333;
  text-align: center;
}

.loading {
  display: flex;
  align-items: center;
  justify-content: center;
  height: 200px;
  color: #999;
}

.publish-form {
  display: flex;
  flex-direction: column;
  gap: 20px;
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

.form-input,
.form-select,
.form-textarea {
  padding: 12px;
  border: 1px solid #d9d9d9;
  border-radius: 4px;
  font-size: 14px;
  transition: all 0.3s;
}

.form-input:focus,
.form-select:focus,
.form-textarea:focus {
  outline: none;
  border-color: #1890ff;
  box-shadow: 0 0 0 2px rgba(24, 144, 255, 0.2);
}

.form-input.error,
.form-select.error,
.form-textarea.error {
  border-color: #ff4d4f;
}

.error-message {
  font-size: 12px;
  color: #ff4d4f;
}

.content-textarea {
  resize: vertical;
  min-height: 200px;
}

.form-actions {
  display: flex;
  gap: 12px;
  justify-content: flex-end;
  margin-top: 24px;
}

.btn {
  padding: 10px 20px;
  border-radius: 4px;
  font-size: 14px;
  font-weight: 500;
  cursor: pointer;
  transition: all 0.3s;
  border: none;
}

.btn-cancel {
  background-color: #f5f5f5;
  color: #333;
  border: 1px solid #d9d9d9;
}

.btn-cancel:hover {
  background-color: #e6e6e6;
}

.btn-submit {
  background-color: #1890ff;
  color: white;
}

.btn-submit:hover {
  background-color: #40a9ff;
}

.btn-submit:disabled {
  background-color: #91caff;
  cursor: not-allowed;
}

@media (max-width: 768px) {
  .publish-container {
    padding: 16px;
  }
  
  .publish-title {
    font-size: 20px;
  }
  
  .form-actions {
    flex-direction: column;
  }
  
  .btn {
    width: 100%;
  }
}
</style>