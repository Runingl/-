import { defineStore } from 'pinia';

export const useNewsStore = defineStore('news', {
  state: () => ({
    _categories: [],
    _currentCategory: null,
    _newsList: [],
    _currentNews: null,
    _total: 0,
    _currentPage: 1,
    _pageSize: 10
  }),
  
  getters: {
    categories: (state) => state._categories,
    
    currentCategory: (state) => state._currentCategory,
    
    newsList: (state) => state._newsList,
    
    currentNews: (state) => state._currentNews,
    
    total: (state) => state._total,
    
    currentPage: (state) => state._currentPage,
    
    pageSize: (state) => state._pageSize,
    
    totalPages: (state) => Math.ceil(state._total / state._pageSize)
  },
  
  actions: {
    setCategories(categories) {
      this._categories = categories;
    },
    
    setCurrentCategory(category) {
      this._currentCategory = category;
    },
    
    setNewsList(news) {
      this._newsList = news;
    },
    
    appendNewsList(news) {
      this._newsList = [...this._newsList, ...news];
    },
    
    setCurrentNews(news) {
      this._currentNews = news;
    },
    
    updateNewsInList(newsId, updates) {
      this._newsList = this._newsList.map(news => {
        if (news.id === newsId) {
          return { ...news, ...updates };
        }
        return news;
      });
    },
    
    removeNewsFromList(newsId) {
      this._newsList = this._newsList.filter(news => news.id !== newsId);
    },
    
    setTotal(total) {
      this._total = total;
    },
    
    setCurrentPage(page) {
      this._currentPage = page;
    },
    
    setPageSize(pageSize) {
      this._pageSize = pageSize;
    },
    
    resetPagination() {
      this._currentPage = 1;
      this._total = 0;
    },
    
    clearNewsList() {
      this._newsList = [];
    },
    
    clearCurrentNews() {
      this._currentNews = null;
    }
  }
});