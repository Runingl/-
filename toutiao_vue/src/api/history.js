import { get, post, del } from '@/utils/request';
import { PAGINATION } from '@/config';

export const historyApi = {
  addHistory: (newsId) => {
    return post('/history/add', { news_id: newsId });
  },
  
  getHistoryList: (params) => {
    const { page = PAGINATION.DEFAULT_PAGE, pageSize = PAGINATION.DEFAULT_PAGE_SIZE } = params;
    return get('/history/list', { page, pageSize });
  },
  
  deleteHistory: (historyId) => {
    return del(`/history/delete/${historyId}`);
  },
  
  clearHistory: () => {
    return del('/history/clear');
  }
};

export const addHistory = (newsId) => {
  return post('/history/add', { news_id: newsId });
};

export const getHistoryList = (page = PAGINATION.DEFAULT_PAGE, pageSize = PAGINATION.DEFAULT_PAGE_SIZE) => {
  return get('/history/list', { page, pageSize });
};

export const deleteHistory = (historyId) => {
  return del(`/history/delete/${historyId}`);
};

export const clearHistory = () => {
  return del('/history/clear');
};