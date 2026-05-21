<script setup>
import { ref, onMounted } from 'vue';
import { useRouter } from 'vue-router';
import { chat, getChatHistory, clearChatHistory } from '@/api/ai';
import { useUserStore } from '@/store/user';

const router = useRouter();
const userStore = useUserStore();

const messages = ref([]);
const inputMessage = ref('');
const isSending = ref(false);
const isLoadingHistory = ref(false);

onMounted(async () => {
  if (!userStore.isLoggedIn) {
    router.push('/user/login');
    return;
  }
  
  await loadHistory();
});

async function loadHistory() {
  try {
    isLoadingHistory.value = true;
    const response = await getChatHistory();
    messages.value = response.data || [];
  } catch (error) {
    console.error('Failed to load chat history:', error);
  } finally {
    isLoadingHistory.value = false;
  }
}

async function sendMessage() {
  if (!inputMessage.value.trim() || isSending.value) return;
  
  const userMessage = {
    id: Date.now(),
    type: 'user',
    content: inputMessage.value.trim(),
    time: new Date().toLocaleTimeString('zh-CN')
  };
  
  messages.value.push(userMessage);
  inputMessage.value = '';
  isSending.value = true;
  
  try {
    const response = await chat(userMessage.content);
    
    const aiMessage = {
      id: Date.now() + 1,
      type: 'ai',
      content: response.data.response,
      time: new Date().toLocaleTimeString('zh-CN')
    };
    
    messages.value.push(aiMessage);
  } catch (error) {
    const errorMessage = {
      id: Date.now() + 1,
      type: 'ai',
      content: '抱歉，我现在无法回答您的问题，请稍后重试。',
      time: new Date().toLocaleTimeString('zh-CN')
    };
    messages.value.push(errorMessage);
    console.error('Chat error:', error);
  } finally {
    isSending.value = false;
  }
}

function handleKeyup(event) {
  if (event.key === 'Enter' && !event.shiftKey) {
    event.preventDefault();
    sendMessage();
  }
}

async function handleClearHistory() {
  if (!confirm('确定要清空聊天记录吗？')) return;
  
  try {
    await clearChatHistory();
    messages.value = [];
  } catch (error) {
    console.error('Failed to clear chat history:', error);
  }
}
</script>

<template>
  <div class="chat-container">
    <div class="chat-header">
      <h2>AI助手</h2>
      <button class="clear-btn" @click="handleClearHistory">清空记录</button>
    </div>
    
    <div v-if="isLoadingHistory" class="loading">
      加载中...
    </div>
    
    <div v-else class="chat-messages">
      <div v-if="messages.length === 0" class="empty-chat">
        <p>开始与AI助手对话吧！</p>
      </div>
      
      <div 
        v-for="message in messages" 
        :key="message.id"
        class="message"
        :class="message.type"
      >
        <div class="message-avatar">
          <el-icon v-if="message.type === 'user'"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1024 1024"><path fill="currentColor" d="M512 64a448 448 0 1 1 0 896 448 448 0 0 1 0-896zm0 140.8a307.2 307.2 0 1 0 0 614.4 307.2 307.2 0 0 0 0-614.4z" opacity=".3"></path><path fill="currentColor" d="M512 384c-70.4 0-128 57.6-128 128s57.6 128 128 128 128-57.6 128-128-57.6-128-128-128z" opacity=".3"></path><path fill="currentColor" d="M800 320H224c-17.6 0-32 14.4-32 32v544c0 17.6 14.4 32 32 32h576c17.6 0 32-14.4 32-32V352c0-17.6-14.4-32-32-32zM512 704c-70.4 0-128-57.6-128-128s57.6-128 128-128 128 57.6 128 128-57.6 128-128 128z"></path></svg></el-icon>
          <el-icon v-else><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1024 1024"><path fill="currentColor" d="M512 64a448 448 0 1 1 0 896 448 448 0 0 1 0-896zm0 140.8a307.2 307.2 0 1 0 0 614.4 307.2 307.2 0 0 0 0-614.4z" opacity=".3"></path><path fill="currentColor" d="M512 384c-70.4 0-128 57.6-128 128s57.6 128 128 128 128-57.6 128-128-57.6-128-128-128z" opacity=".3"></path><path fill="currentColor" d="M800 320H224c-17.6 0-32 14.4-32 32v544c0 17.6 14.4 32 32 32h576c17.6 0 32-14.4 32-32V352c0-17.6-14.4-32-32-32zM512 704c-70.4 0-128-57.6-128-128s57.6-128 128-128 128 57.6 128 128-57.6 128-128 128z"></path></svg></el-icon>
        </div>
        <div class="message-content">
          <p>{{ message.content }}</p>
          <span class="message-time">{{ message.time }}</span>
        </div>
      </div>
    </div>
    
    <div class="chat-input">
      <textarea 
        v-model="inputMessage" 
        placeholder="输入您的问题..."
        class="input-area"
        @keyup="handleKeyup"
        :disabled="isSending"
      ></textarea>
      <button 
        class="send-btn" 
        @click="sendMessage"
        :disabled="!inputMessage.trim() || isSending"
      >
        <el-icon><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1024 1024"><path fill="currentColor" d="M915.2 832l-224-160c-8-5.6-18.4-5.6-26.4 0l-224 160c-10.4 7.2-25.6-4-20-15.2l96-352c4.8-17.6 22.4-28.8 40-28.8h192c17.6 0 35.2 11.2 40 28.8l96 352c5.6 11.2-9.6 22.4-20 15.2z"></path></svg></el-icon>
        <span>{{ isSending ? '发送中...' : '发送' }}</span>
      </button>
    </div>
  </div>
</template>

<style scoped>
.chat-container {
  display: flex;
  flex-direction: column;
  height: calc(100vh - 128px);
  max-width: 800px;
  margin: 0 auto;
  background-color: white;
  border-radius: 8px;
  box-shadow: 0 2px 8px rgba(0, 0, 0, 0.09);
  overflow: hidden;
}

.chat-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  padding: 16px 20px;
  background-color: #1890ff;
  color: white;
}

.chat-header h2 {
  margin: 0;
  font-size: 18px;
  font-weight: 600;
}

.clear-btn {
  padding: 6px 12px;
  border: 1px solid rgba(255, 255, 255, 0.5);
  background-color: transparent;
  color: white;
  font-size: 12px;
  cursor: pointer;
  border-radius: 4px;
  transition: all 0.3s;
}

.clear-btn:hover {
  background-color: rgba(255, 255, 255, 0.2);
}

.loading {
  display: flex;
  align-items: center;
  justify-content: center;
  height: 200px;
  color: #999;
}

.chat-messages {
  flex: 1;
  overflow-y: auto;
  padding: 20px;
  display: flex;
  flex-direction: column;
  gap: 16px;
}

.empty-chat {
  display: flex;
  align-items: center;
  justify-content: center;
  height: 200px;
  color: #999;
}

.message {
  display: flex;
  gap: 12px;
  max-width: 80%;
}

.message.user {
  align-self: flex-end;
}

.message.ai {
  align-self: flex-start;
}

.message-avatar {
  width: 40px;
  height: 40px;
  border-radius: 50%;
  background-color: #f5f5f5;
  display: flex;
  align-items: center;
  justify-content: center;
  flex-shrink: 0;
}

.message.user .message-avatar {
  background-color: #1890ff;
  color: white;
}

.message-content {
  background-color: #f5f5f5;
  padding: 12px 16px;
  border-radius: 8px;
  font-size: 14px;
  line-height: 1.5;
}

.message.user .message-content {
  background-color: #1890ff;
  color: white;
}

.message-content p {
  margin: 0 0 8px 0;
}

.message-time {
  font-size: 12px;
  color: #999;
}

.message.user .message-time {
  color: rgba(255, 255, 255, 0.7);
}

.chat-input {
  display: flex;
  gap: 12px;
  padding: 16px 20px;
  border-top: 1px solid #f0f0f0;
  background-color: #fafafa;
}

.input-area {
  flex: 1;
  padding: 12px;
  border: 1px solid #d9d9d9;
  border-radius: 4px;
  font-size: 14px;
  resize: none;
  min-height: 48px;
  max-height: 120px;
  overflow-y: auto;
  transition: all 0.3s;
}

.input-area:focus {
  outline: none;
  border-color: #1890ff;
  box-shadow: 0 0 0 2px rgba(24, 144, 255, 0.2);
}

.input-area:disabled {
  background-color: #f5f5f5;
  opacity: 0.6;
}

.send-btn {
  display: flex;
  align-items: center;
  gap: 8px;
  padding: 12px 20px;
  background-color: #1890ff;
  color: white;
  border: none;
  border-radius: 4px;
  font-size: 14px;
  cursor: pointer;
  transition: all 0.3s;
  white-space: nowrap;
}

.send-btn:hover {
  background-color: #40a9ff;
}

.send-btn:disabled {
  background-color: #91caff;
  cursor: not-allowed;
}

@media (max-width: 768px) {
  .chat-container {
    height: calc(100vh - 100px);
    border-radius: 0;
    box-shadow: none;
  }
  
  .message {
    max-width: 95%;
  }
  
  .chat-input {
    padding: 12px 16px;
  }
  
  .send-btn {
    padding: 10px 16px;
  }
}
</style>