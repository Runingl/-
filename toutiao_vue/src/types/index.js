export const UserRole = {
  ADMIN: 'admin',
  USER: 'user'
};

export const NewsStatus = {
  DRAFT: 'draft',
  PUBLISHED: 'published',
  DELETED: 'deleted'
};

export const CategoryNames = {
  GENERAL: '综合',
  TECHNOLOGY: '科技',
  ENTERTAINMENT: '娱乐',
  SPORTS: '体育',
  FINANCE: '财经'
};

export const User = {
  id: null,
  username: '',
  email: '',
  phone: '',
  role: UserRole.USER,
  created_at: '',
  updated_at: ''
};

export const News = {
  id: null,
  title: '',
  description: '',
  content: '',
  image: '',
  author: '',
  category_id: null,
  category_name: '',
  status: NewsStatus.PUBLISHED,
  views: 0,
  publish_time: '',
  created_at: '',
  updated_at: ''
};

export const Category = {
  id: null,
  name: '',
  description: '',
  created_at: ''
};

export const HistoryRecord = {
  id: null,
  news_id: null,
  news_title: '',
  user_id: null,
  view_time: ''
};

export const FavoriteRecord = {
  id: null,
  news_id: null,
  news_title: '',
  user_id: null,
  favorite_time: ''
};

export const ChatMessage = {
  role: '',
  content: ''
};

export const ApiResponse = {
  code: 200,
  message: '',
  data: null
};

export const PaginatedResponse = {
  list: [],
  total: 0,
  page: 1,
  page_size: 10,
  has_more: false
};