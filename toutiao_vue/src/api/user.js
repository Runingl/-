import { post, get, put } from '@/utils/request';

export const userApi = {
  login: (params) => {
    return post('/user/login', params);
  },
  
  register: (params) => {
    return post('/user/register', params);
  },
  
  getCurrentUser: () => {
    return get('/user/current');
  },
  
  getUserInfo: () => {
    return get('/user/info');
  },
  
  updateUserInfo: (params) => {
    return put('/user/update', params);
  },
  
  changePassword: (params) => {
    return put('/user/password', params);
  }
};

export const login = (username, password) => {
  return post('/user/login', { username, password });
};

export const register = (username, password) => {
  return post('/user/register', { username, password });
};

export const getCurrentUser = () => {
  return get('/user/current');
};

export const getUserInfo = () => {
  return get('/user/info');
};

export const updateUserInfo = (userData) => {
  return put('/user/update', userData);
};

export const changePassword = (oldPassword, newPassword) => {
  return put('/user/password', { old_password: oldPassword, new_password: newPassword });
};