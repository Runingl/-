import axios from 'axios';
import { API_BASE_URL, TIMEOUT, RESPONSE_CODE } from '@/config';
import { storage } from './storage';
import router from '@/router';

const service = axios.create({
  baseURL: API_BASE_URL,
  timeout: TIMEOUT,
  headers: {
    'Content-Type': 'application/json;charset=utf-8'
  },
  transformResponse: [function (data) {
    try {
      return JSON.parse(data);
    } catch (e) {
      return data;
    }
  }]
});

service.interceptors.request.use(
  config => {
    const token = storage.getToken();
    if (token) {
      config.headers.Authorization = `Bearer ${token}`;
    }
    return config;
  },
  error => {
    console.error('Request error:', error);
    return Promise.reject(error);
  }
);

service.interceptors.response.use(
  response => {
    const res = response.data;
    if (res.code !== RESPONSE_CODE.SUCCESS) {
      console.error('Response error:', res.message);
      return Promise.reject(new Error(res.message || 'Request failed'));
    }
    return res;
  },
  error => {
    const status = error.response?.status || RESPONSE_CODE.SERVER_ERROR;
    
    switch (status) {
      case RESPONSE_CODE.UNAUTHORIZED:
        console.error('Unauthorized, redirecting to login');
        storage.removeToken();
        storage.removeUserInfo();
        router.push('/user/login');
        break;
      case RESPONSE_CODE.FORBIDDEN:
        console.error('Forbidden access');
        break;
      case RESPONSE_CODE.NOT_FOUND:
        console.error('Resource not found');
        break;
      case RESPONSE_CODE.SERVER_ERROR:
        console.error('Server error');
        break;
      default:
        console.error('Unknown error:', error);
    }
    
    return Promise.reject(error);
  }
);

export const request = service;

export const get = (url, params = {}) => {
  return service.get(url, { params });
};

export const post = (url, data = {}) => {
  return service.post(url, data);
};

export const put = (url, data = {}) => {
  return service.put(url, data);
};

export const del = (url, params = {}) => {
  return service.delete(url, { params });
};

export default service;