import { get, post, del } from '@/utils/request';
import { PAGINATION } from '@/config';

export const favoriteApi = {
  checkFavorite: (newsId) => {
    return get('/favorite/check', { newsId });
  },
  
  addFavorite: (newsId) => {
    return post('/favorite/add', { news_id: newsId });
  },
  
  removeFavorite: (newsId) => {
    return del('/favorite/remove', { newsId });
  },
  
  getFavoriteList: (params) => {
    const { page = PAGINATION.DEFAULT_PAGE, pageSize = PAGINATION.DEFAULT_PAGE_SIZE } = params;
    return get('/favorite/list', { page, pageSize });
  },
  
  clearFavorite: () => {
    return del('/favorite/clear');
  }
};

export const checkFavorite = (newsId) => {
  return get('/favorite/check', { newsId });
};

export const addFavorite = (newsId) => {
  return post('/favorite/add', { news_id: newsId });
};

export const removeFavorite = (newsId) => {
  return del('/favorite/remove', { newsId });
};

export const getFavoriteList = (page = PAGINATION.DEFAULT_PAGE, pageSize = PAGINATION.DEFAULT_PAGE_SIZE) => {
  return get('/favorite/list', { page, pageSize });
};

export const clearFavorite = () => {
  return del('/favorite/clear');
};