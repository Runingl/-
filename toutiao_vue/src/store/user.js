import { defineStore } from 'pinia';
import { storage } from '@/utils/storage';

export const useUserStore = defineStore('user', {
  state: () => ({
    _isLoggedIn: !!storage.getToken(),
    _userInfo: storage.getUserInfo() || null
  }),
  
  getters: {
    isLoggedIn: (state) => state._isLoggedIn,
    
    userInfo: (state) => state._userInfo,
    
    userId: (state) => state._userInfo?.id,
    
    username: (state) => state._userInfo?.username,
    
    email: (state) => state._userInfo?.email,
    
    phone: (state) => state._userInfo?.phone
  },
  
  actions: {
    setUserInfo(info) {
      this._userInfo = info;
      this._isLoggedIn = true;
      storage.setUserInfo(info);
    },
    
    logout() {
      storage.removeToken();
      storage.removeUserInfo();
      this._isLoggedIn = false;
      this._userInfo = null;
    },
    
    setToken(token) {
      storage.setToken(token);
      this._isLoggedIn = true;
    },
    
    clearUserInfo() {
      this._userInfo = null;
      storage.removeUserInfo();
    },
    
    refreshUserInfo() {
      const token = storage.getToken();
      const userInfo = storage.getUserInfo();
      this._isLoggedIn = !!token;
      this._userInfo = userInfo;
    }
  }
});