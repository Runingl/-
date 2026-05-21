export const API_BASE_URL = import.meta.env.VITE_API_BASE_URL || '/api';

export const TIMEOUT = 10000;

export const STORAGE_KEYS = {
  TOKEN: 'token',
  USER_INFO: 'userInfo'
};

export const RESPONSE_CODE = {
  SUCCESS: 200,
  UNAUTHORIZED: 401,
  FORBIDDEN: 403,
  NOT_FOUND: 404,
  SERVER_ERROR: 500
};

export const PAGINATION = {
  DEFAULT_PAGE: 1,
  DEFAULT_PAGE_SIZE: 10,
  MAX_PAGE_SIZE: 100
};