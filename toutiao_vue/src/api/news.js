import { get, post, put, del } from '@/utils/request';
import { PAGINATION } from '@/config';

export const newsApi = {
  getCategories: () => {
    return get('/news/categories');
  },
  
  getNewsList: (params) => {
    const { categoryId, page = PAGINATION.DEFAULT_PAGE, pageSize = PAGINATION.DEFAULT_PAGE_SIZE } = params;
    return get('/news/list', { categoryId, page, pageSize });
  },
  
  getNewsDetail: (newsId) => {
    return get('/news/detail', { id: newsId });
  },
  
  createNews: (params) => {
    return post('/news/create', params);
  },
  
  updateNews: (newsId, params) => {
    return put('/news/update', { news_id: newsId, ...params });
  },
  
  deleteNews: (newsId) => {
    return del('/news/delete', { news_id: newsId });
  },
  
  searchNews: (params) => {
    const { keyword, categoryId, page = PAGINATION.DEFAULT_PAGE, pageSize = PAGINATION.DEFAULT_PAGE_SIZE } = params;
    return get('/news/search', { keyword, categoryId, page, pageSize });
  }
};

export const getCategories = () => {
  return get('/news/categories');
};

export const getNewsList = (params) => {
  const { categoryId, page = PAGINATION.DEFAULT_PAGE, pageSize = PAGINATION.DEFAULT_PAGE_SIZE } = params;
  return get('/news/list', { categoryId, page, pageSize });
};

export const getNewsDetail = (newsId) => {
  return get('/news/detail', { id: newsId });
};

export const createNews = (newsData) => {
  return post('/news/create', newsData);
};

export const updateNews = (newsId, newsData) => {
  return put('/news/update', { news_id: newsId, ...newsData });
};

export const deleteNews = (newsId) => {
  return del('/news/delete', { news_id: newsId });
};

export const searchNews = (params) => {
  const { keyword, categoryId, page = PAGINATION.DEFAULT_PAGE, pageSize = PAGINATION.DEFAULT_PAGE_SIZE } = params;
  return get('/news/search', { keyword, categoryId, page, pageSize });
};