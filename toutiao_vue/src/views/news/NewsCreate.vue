<script setup>
import { ref, onMounted } from 'vue';
import { useRouter } from 'vue-router';
import { getCategories } from '@/api/news';
import { useUserStore } from '@/store/user';

const router = useRouter();
const userStore = useUserStore();

const categories = ref([]);
const loading = ref(false);
const submitting = ref(false);
const error = ref('');
const success = ref('');

const form = ref({
  title: '',
  description: '',
  content: '',
  image: null,
  author: '',
  categoryId: ''
});

const imagePreview = ref('');
const uploadProgress = ref(0);

onMounted(async () => {
  if (!userStore.isLoggedIn) {
    router.push('/user/login');
    return;
  }
  await loadCategories();
});

async function loadCategories() {
  try {
    loading.value = true;
    const response = await getCategories();
    categories.value = response.data;
    if (categories.value.length > 0) {
      form.value.categoryId = categories.value[0].id;
    }
  } catch (error) {
    console.error('Failed to load categories:', error);
    error.value = '加载分类失败，请稍后重试';
  } finally {
    loading.value = false;
  }
}

async function handleSubmit() {
  if (!form.value.title || !form.value.content || !form.value.categoryId) {
    error.value = '标题、内容和分类是必填项';
    return;
  }
  
  try {
    submitting.value = true;
    error.value = '';
    success.value = '';
    
    // 上传图片（如果有）
    let imageUrl = '';
    if (form.value.image) {
      uploadProgress.value = 0;
      imageUrl = await uploadImage(form.value.image);
      uploadProgress.value = 100;
    }
    
    // 构建请求数据
    const newsData = {
      title: form.value.title,
      description: form.value.description,
      content: form.value.content,
      image: imageUrl,
      author: form.value.author,
      categoryId: form.value.categoryId
    };
    
    const token = localStorage.getItem('token');
    const response = await fetch('/api/news/create', {
      method: 'POST',
      headers: {
        'Content-Type': 'application/json',
        'Authorization': `Bearer ${token}`
      },
      body: JSON.stringify(newsData)
    });
    
    const data = await response.json();
    
    if (data.code === 200) {
      success.value = '发布新闻成功';
      setTimeout(() => {
        router.push('/');
      }, 1000);
    } else {
      error.value = data.message || '发布新闻失败，请稍后重试';
    }
  } catch (err) {
    console.error('Failed to publish news:', err);
    error.value = '发布新闻失败，请稍后重试';
  } finally {
    submitting.value = false;
    uploadProgress.value = 0;
  }
}

function cancel() {
  router.push('/');
}

async function handleImageUpload(event) {
  const file = event.target.files[0];
  if (!file) return;
  
  // 检查文件大小（限制为2MB）
  if (file.size > 2 * 1024 * 1024) {
    error.value = '图片大小不能超过2MB';
    return;
  }
  
  // 生成预览
  const reader = new FileReader();
  reader.onload = (e) => {
    imagePreview.value = e.target.result;
  };
  reader.readAsDataURL(file);
  
  form.value.image = file;
  error.value = '';
}

function removeImage() {
  form.value.image = null;
  imagePreview.value = '';
  uploadProgress.value = 0;
}

async function uploadImage(file) {
  try {
    const token = localStorage.getItem('token');
    const formData = new FormData();
    formData.append('file', file);
    
    const response = await fetch('/api/upload/image', {
      method: 'POST',
      headers: {
        'Authorization': `Bearer ${token}`
      },
      body: formData
    });
    
    const data = await response.json();
    if (data.code === 200) {
      return data.data.url;
    } else {
      throw new Error(data.message || '图片上传失败');
    }
  } catch (err) {
    console.error('Failed to upload image:', err);
    throw err;
  }
}
</script>

<template>
  <div class="news-create-container">
    <h2 class="page-title">发布新闻</h2>
    
    <div v-if="loading" class="loading">
      加载中...
    </div>
    
    <div v-else class="create-form">
      <div v-if="error" class="error-message">
        {{ error }}
      </div>
      
      <div v-if="success" class="success-message">
        {{ success }}
      </div>
      
      <form @submit.prevent="handleSubmit">
        <div class="form-group">
          <label for="title">标题 *</label>
          <input 
            type="text" 
            id="title" 
            v-model="form.title" 
            placeholder="请输入新闻标题" 
            class="form-input"
          />
        </div>
        
        <div class="form-group">
          <label for="description">描述</label>
          <textarea 
            id="description" 
            v-model="form.description" 
            placeholder="请输入新闻描述" 
            class="form-textarea"
            rows="3"
          ></textarea>
        </div>
        
        <div class="form-group">
          <label for="content">内容 *</label>
          <textarea 
            id="content" 
            v-model="form.content" 
            placeholder="请输入新闻内容" 
            class="form-textarea"
            rows="10"
          ></textarea>
        </div>
        
        <div class="form-group">
          <label for="image">封面图片</label>
          <input 
            type="file" 
            id="image" 
            accept="image/*" 
            @change="handleImageUpload" 
            class="form-input-file"
          />
          <div v-if="imagePreview" class="image-preview">
            <img :src="imagePreview" alt="预览图片" class="preview-img" />
            <button type="button" class="remove-img-btn" @click="removeImage">移除图片</button>
          </div>
          <div v-if="uploadProgress > 0 && uploadProgress < 100" class="upload-progress">
            <div class="progress-bar" :style="{ width: uploadProgress + '%' }"></div>
            <span class="progress-text">{{ uploadProgress }}%</span>
          </div>
        </div>
        
        <div class="form-group">
          <label for="author">作者</label>
          <input 
            type="text" 
            id="author" 
            v-model="form.author" 
            placeholder="请输入作者" 
            class="form-input"
          />
        </div>
        
        <div class="form-group">
          <label for="categoryId">分类 *</label>
          <select 
            id="categoryId" 
            v-model="form.categoryId" 
            class="form-select"
          >
            <option v-for="category in categories" :key="category.id" :value="category.id">
              {{ category.name }}
            </option>
          </select>
        </div>
        
        <div class="form-actions">
          <button type="button" class="cancel-btn" @click="cancel" :disabled="submitting">
            取消
          </button>
          <button type="submit" class="submit-btn" :disabled="submitting">
            <span v-if="submitting">发布中...</span>
            <span v-else>发布</span>
          </button>
        </div>
      </form>
    </div>
  </div>
</template>

<style scoped>
.news-create-container {
  max-width: 800px;
  margin: 0 auto;
  padding: 20px;
}

.page-title {
  font-size: 24px;
  font-weight: 600;
  margin-bottom: 30px;
  color: #333;
}

.loading {
  display: flex;
  align-items: center;
  justify-content: center;
  height: 400px;
  color: #999;
}

.create-form {
  background-color: white;
  border-radius: 8px;
  box-shadow: 0 2px 8px rgba(0, 0, 0, 0.09);
  padding: 30px;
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

.form-textarea {
  width: 100%;
  padding: 12px;
  border: 1px solid #d9d9d9;
  border-radius: 4px;
  font-size: 14px;
  transition: all 0.3s;
  resize: vertical;
}

.form-textarea:focus {
  outline: none;
  border-color: #1890ff;
  box-shadow: 0 0 0 2px rgba(24, 144, 255, 0.2);
}

.form-select {
  width: 100%;
  padding: 12px;
  border: 1px solid #d9d9d9;
  border-radius: 4px;
  font-size: 14px;
  transition: all 0.3s;
}

.form-select:focus {
  outline: none;
  border-color: #1890ff;
  box-shadow: 0 0 0 2px rgba(24, 144, 255, 0.2);
}

.form-actions {
  display: flex;
  gap: 16px;
  margin-top: 30px;
}

.cancel-btn {
  padding: 10px 20px;
  border: 1px solid #d9d9d9;
  border-radius: 4px;
  background-color: white;
  color: #333;
  font-size: 14px;
  cursor: pointer;
  transition: all 0.3s;
}

.cancel-btn:hover {
  border-color: #1890ff;
  color: #1890ff;
}

.cancel-btn:disabled {
  border-color: #d9d9d9;
  color: #d9d9d9;
  cursor: not-allowed;
}

.submit-btn {
  padding: 10px 20px;
  border: none;
  border-radius: 4px;
  background-color: #1890ff;
  color: white;
  font-size: 14px;
  cursor: pointer;
  transition: all 0.3s;
}

.submit-btn:hover {
  background-color: #40a9ff;
}

.submit-btn:disabled {
  background-color: #d9d9d9;
  cursor: not-allowed;
}

@media (max-width: 768px) {
  .news-create-container {
    padding: 10px;
  }
  
  .create-form {
    padding: 20px;
  }
  
  .form-actions {
    flex-direction: column;
  }
  
  .cancel-btn,
  .submit-btn {
    width: 100%;
  }
}

.form-input-file {
  width: 100%;
  padding: 10px;
  border: 1px solid #d9d9d9;
  border-radius: 4px;
  font-size: 14px;
  transition: all 0.3s;
  background-color: white;
}

.form-input-file:focus {
  outline: none;
  border-color: #1890ff;
  box-shadow: 0 0 0 2px rgba(24, 144, 255, 0.2);
}

.image-preview {
  margin-top: 12px;
  position: relative;
  display: inline-block;
}

.preview-img {
  max-width: 200px;
  max-height: 200px;
  border-radius: 4px;
  border: 1px solid #d9d9d9;
}

.remove-img-btn {
  position: absolute;
  top: -10px;
  right: -10px;
  width: 24px;
  height: 24px;
  border-radius: 50%;
  background-color: #ff4d4f;
  color: white;
  border: none;
  cursor: pointer;
  font-size: 16px;
  display: flex;
  align-items: center;
  justify-content: center;
  transition: all 0.3s;
}

.remove-img-btn:hover {
  background-color: #ff7875;
}

.upload-progress {
  margin-top: 12px;
  position: relative;
  height: 20px;
  background-color: #f5f5f5;
  border-radius: 10px;
  overflow: hidden;
}

.progress-bar {
  height: 100%;
  background-color: #1890ff;
  border-radius: 10px;
  transition: width 0.3s;
}

.progress-text {
  position: absolute;
  top: 0;
  left: 0;
  width: 100%;
  height: 100%;
  display: flex;
  align-items: center;
  justify-content: center;
  font-size: 12px;
  color: #333;
}
</style>