import { createRouter, createWebHistory } from 'vue-router';

const routes = [
  {
    path: '/',
    name: 'Home',
    component: () => import('@/views/news/NewsList.vue')
  },
  {
    path: '/news/detail/:id',
    name: 'NewsDetail',
    component: () => import('@/views/news/NewsDetail.vue')
  },
  {
    path: '/news/create',
    name: 'NewsCreate',
    component: () => import('@/views/news/NewsCreate.vue'),
    meta: {
      requiresAuth: true
    }
  },
  {
    path: '/user/login',
    name: 'Login',
    component: () => import('@/views/user/Login.vue')
  },
  {
    path: '/user/register',
    name: 'Register',
    component: () => import('@/views/user/Register.vue')
  },
  {
    path: '/user/profile',
    name: 'Profile',
    component: () => import('@/views/user/Profile.vue'),
    meta: {
      requiresAuth: true
    }
  },

  {
    path: '/favorite',
    name: 'Favorite',
    component: () => import('@/views/favorite/FavoriteList.vue'),
    meta: {
      requiresAuth: true
    }
  },
  {
    path: '/history',
    name: 'History',
    component: () => import('@/views/history/HistoryList.vue'),
    meta: {
      requiresAuth: true
    }
  },

  {
    path: '/ai/chat',
    name: 'AIChat',
    component: () => import('@/views/ai/AIChat.vue'),
    meta: {
      requiresAuth: true
    }
  },
  {
    path: '/error/:code',
    name: 'ErrorPage',
    component: () => import('@/views/ErrorPage.vue'),
    props: true
  },
  {
    path: '/:pathMatch(.*)*',
    redirect: '/error/404'
  }
];

const router = createRouter({
  history: createWebHistory(),
  routes
});

router.beforeEach((to, from) => {
  const requiresAuth = to.matched.some(record => record.meta.requiresAuth);
  const token = localStorage.getItem('token');
  
  if (requiresAuth && !token) {
    return { name: 'ErrorPage', params: { code: '401' } };
  }
  return true;
});

export default router;