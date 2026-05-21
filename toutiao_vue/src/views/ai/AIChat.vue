<script setup>
import { ref, onMounted } from 'vue';
import { chat, getChatHistory, clearChatHistory } from '@/api/ai';

const messages = ref([]);
const inputMessage = ref('');
const loading = ref(false);
const error = ref('');

onMounted(async () => {
  await loadChatHistory();
});

async function loadChatHistory() {
  try {
    const response = await getChatHistory();
    messages.value = response.data.history || [];
  } catch (err) {
    error.value = '获取聊天历史失败';
  }
}

async function sendMessage() {
  if (!inputMessage.value.trim()) return;
  
  const message = inputMessage.value.trim();
  messages.value.push({
    role: 'user',
    content: message
  });
  inputMessage.value = '';
  
  try {
    loading.value = true;
    error.value = '';
    
    const response = await chat(message);
    const aiResponse = response.data.response;
    
    messages.value.push({
      role: 'assistant',
      content: aiResponse
    });
  } catch (err) {
    error.value = '发送消息失败';
    messages.value.push({
      role: 'assistant',
      content: '抱歉，我暂时无法回答你的问题，请稍后再试。'
    });
  } finally {
    loading.value = false;
  }
}

async function handleClearHistory() {
  if (confirm('确定要清空聊天历史吗？')) {
    try {
      await clearChatHistory();
      messages.value = [];
    } catch (err) {
      error.value = '清空聊天历史失败';
    }
  }
}

function handleKeyPress(event) {
  if (event.key === 'Enter' && !event.shiftKey) {
    event.preventDefault();
    sendMessage();
  }
}
</script>

<template>
  <div class="ai-chat-container">
    <h2 class="page-title">AI 聊天</h2>
    
    <div class="action-bar">
      <button class="clear-btn" @click="handleClearHistory" v-if="messages.length > 0">
        清空历史
      </button>
    </div>
    
    <div v-if="error" class="error-message">
      {{ error }}
    </div>
    
    <div class="chat-messages">
      <div 
        v-for="(msg, index) in messages" 
        :key="index"
        class="message"
        :class="msg.role"
      >
        <div class="message-content">
          {{ msg.content }}
        </div>
      </div>
      
      <div v-if="loading" class="loading-message">
        <el-icon><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1024 1024"><path fill="currentColor" d="M512 64a448 448 0 1 1 0 896 448 448 0 0 1 0-896zm0 140.8a307.2 307.2 0 1 0 0 614.4 307.2 307.2 0 0 0 0-614.4z" opacity=".3"></path><path fill="currentColor" d="M685.44 757.44a307.2 307.2 0 0 1-435.2 0l-45.248-45.248a307.2 307.2 0 0 1 435.2-435.2l45.248 45.248a307.2 307.2 0 0 1 0 435.2z"></path></svg></el-icon>
        思考中...
      </div>
    </div>
    
    <div class="chat-input">
      <textarea 
        v-model="inputMessage"
        placeholder="输入消息..."
        class="input-area"
        @keypress="handleKeyPress"
        :disabled="loading"
      ></textarea>
      <button 
        class="send-btn" 
        @click="sendMessage"
        :disabled="loading || !inputMessage.trim()"
      >
        <el-icon><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1024 1024"><path fill="currentColor" d="M160 512a64 64 0 1 1 128 0 64 64 0 0 1-128 0zm512 0a64 64 0 1 1 128 0 64 64 0 0 1-128 0zm-448 0a64 64 0 1 1 128 0 64 64 0 0 1-128 0zm288 0a64 64 0 1 1 128 0 64 64 0 0 1-128 0z" opacity=".3"></path><path fill="currentColor" d="M480 224a32 32 0 0 0-32 32v224H224a32 32 0 0 0 0 64h224v224a32 32 0 1 0 64 0V544h224a32 32 0 1 0 0-64H544V256a32 32 0 0 0-32-32z"></path></svg></el-icon>
        发送
      </button>
    </div>
  </div>
</template>

<style scoped>
.ai-chat-container {
  max-width: 800px;
  margin: 0 auto;
  display: flex;
  flex-direction: column;
  height: 80vh;
}

.page-title {
  margin-bottom: 24px;
  font-size: 24px;
  font-weight: 600;
  color: #333;
}

.action-bar {
  margin-bottom: 20px;
  text-align: right;
}

.clear-btn {
  padding: 8px 16px;
  background-color: #ff4d4f;
  border: none;
  border-radius: 4px;
  color: white;
  font-size: 14px;
  cursor: pointer;
  transition: all 0.3s;
}

.clear-btn:hover {
  background-color: #ff7875;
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

.chat-messages {
  flex: 1;
  overflow-y: auto;
  padding: 20px;
  background-color: #f9f9f9;
  border-radius: 8px;
  margin-bottom: 20px;
  display: flex;
  flex-direction: column;
  gap: 16px;
}

.message {
  max-width: 80%;
  padding: 12px 16px;
  border-radius: 16px;
  word-wrap: break-word;
}

.message.user {
  align-self: flex-end;
  background-color: #1890ff;
  color: white;
  border-bottom-right-radius: 4px;
}

.message.assistant {
  align-self: flex-start;
  background-color: white;
  color: #333;
  border: 1px solid #e8e8e8;
  border-bottom-left-radius: 4px;
}

.loading-message {
  align-self: flex-start;
  background-color: white;
  color: #999;
  border: 1px solid #e8e8e8;
  border-radius: 16px;
  padding: 12px 16px;
  display: flex;
  align-items: center;
  gap: 8px;
  border-bottom-left-radius: 4px;
}

.chat-input {
  display: flex;
  gap: 12px;
  align-items: flex-end;
}

.input-area {
  flex: 1;
  padding: 12px;
  border: 1px solid #d9d9d9;
  border-radius: 8px;
  resize: none;
  height: 80px;
  font-size: 14px;
  transition: all 0.3s;
}

.input-area:focus {
  outline: none;
  border-color: #1890ff;
  box-shadow: 0 0 0 2px rgba(24, 144, 255, 0.2);
}

.input-area:disabled {
  background-color: #f5f5f5;
  cursor: not-allowed;
}

.send-btn {
  padding: 12px 24px;
  background-color: #1890ff;
  border: none;
  border-radius: 8px;
  color: white;
  cursor: pointer;
  transition: all 0.3s;
  display: flex;
  align-items: center;
  gap: 4px;
  height: 48px;
}

.send-btn:hover {
  background-color: #40a9ff;
}

.send-btn:disabled {
  background-color: #d9d9d9;
  cursor: not-allowed;
}

@media (max-width: 768px) {
  .ai-chat-container {
    height: 70vh;
  }
  
  .message {
    max-width: 90%;
  }
  
  .input-area {
    height: 60px;
  }
}
</style>