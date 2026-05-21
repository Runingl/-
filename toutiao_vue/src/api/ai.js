import { get, post, del } from '@/utils/request';

export const aiApi = {
  chat: (message) => {
    return post('/ai/chat', { message });
  },
  
  getChatHistory: () => {
    return get('/ai/history');
  },
  
  clearChatHistory: () => {
    return del('/ai/history');
  }
};

export const chat = (message) => {
  return post('/ai/chat', { message });
};

export const getChatHistory = () => {
  return get('/ai/history');
};

export const clearChatHistory = () => {
  return del('/ai/history');
};