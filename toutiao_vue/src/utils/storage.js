import { STORAGE_KEYS } from '@/config';

export const storage = {
  get(key) {
    try {
      const value = localStorage.getItem(key);
      if (value === null) {
        return null;
      }
      try {
        return JSON.parse(value);
      } catch {
        return value;
      }
    } catch (error) {
      console.error('Storage get error:', error);
      return null;
    }
  },

  set(key, value) {
    try {
      const serializedValue = typeof value === 'string' ? value : JSON.stringify(value);
      localStorage.setItem(key, serializedValue);
      return true;
    } catch (error) {
      console.error('Storage set error:', error);
      return false;
    }
  },

  remove(key) {
    try {
      localStorage.removeItem(key);
      return true;
    } catch (error) {
      console.error('Storage remove error:', error);
      return false;
    }
  },

  clear() {
    try {
      localStorage.clear();
      return true;
    } catch (error) {
      console.error('Storage clear error:', error);
      return false;
    }
  },

  getToken() {
    return this.get(STORAGE_KEYS.TOKEN);
  },

  setToken(token) {
    return this.set(STORAGE_KEYS.TOKEN, token);
  },

  removeToken() {
    return this.remove(STORAGE_KEYS.TOKEN);
  },

  getUserInfo() {
    return this.get(STORAGE_KEYS.USER_INFO);
  },

  setUserInfo(userInfo) {
    return this.set(STORAGE_KEYS.USER_INFO, userInfo);
  },

  removeUserInfo() {
    return this.remove(STORAGE_KEYS.USER_INFO);
  }
};