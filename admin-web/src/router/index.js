import { createRouter, createWebHistory } from 'vue-router'
import { useUserStore } from '../store/user'

const routes = [
  {
    path: '/login',
    name: 'Login',
    component: () => import('../views/Login.vue'),
    meta: { title: '登录', noAuth: true },
  },
  {
    path: '/privacy',
    name: 'PrivacyPolicy',
    component: () => import('../views/PrivacyPolicy.vue'),
    meta: { title: '隐私政策', noAuth: true },
  },
  {
    path: '/agreement',
    name: 'UserAgreement',
    component: () => import('../views/UserAgreement.vue'),
    meta: { title: '用户协议', noAuth: true },
  },
  {
    path: '/',
    component: () => import('../layout/AdminLayout.vue'),
    redirect: '/dashboard',
    children: [
      { path: 'dashboard', name: 'Dashboard', component: () => import('../views/Dashboard.vue'), meta: { title: '工作台' } },
      { path: 'books', name: 'BookManage', component: () => import('../views/BookManage.vue'), meta: { title: '图书管理' } },
      { path: 'books/add', name: 'BookAdd', component: () => import('../views/BookEdit.vue'), meta: { title: '添加图书' } },
      { path: 'books/edit/:id', name: 'BookEdit', component: () => import('../views/BookEdit.vue'), meta: { title: '编辑图书' } },
      { path: 'categories', name: 'CategoryManage', component: () => import('../views/CategoryManage.vue'), meta: { title: '分类管理' } },
      { path: 'users', name: 'UserManage', component: () => import('../views/UserManage.vue'), meta: { title: '用户管理' } },
      { path: 'borrow', name: 'BorrowManage', component: () => import('../views/BorrowManage.vue'), meta: { title: '借阅管理' } },
      { path: 'reservation', name: 'ReservationManage', component: () => import('../views/ReservationManage.vue'), meta: { title: '预约管理' } },
      { path: 'overdue', name: 'OverdueManage', component: () => import('../views/OverdueManage.vue'), meta: { title: '逾期管理' } },
      { path: 'loss', name: 'LossManage', component: () => import('../views/LossManage.vue'), meta: { title: '丢损管理' } },
      { path: 'drift', name: 'DriftManage', component: () => import('../views/DriftManage.vue'), meta: { title: '漂流管理' } },
      { path: 'feedback', name: 'FeedbackManage', component: () => import('../views/FeedbackManage.vue'), meta: { title: '反馈管理' } },
      { path: 'announcements', name: 'AnnouncementManage', component: () => import('../views/AnnouncementManage.vue'), meta: { title: '公告管理' } },
      { path: 'stats', name: 'Stats', component: () => import('../views/Stats.vue'), meta: { title: '数据统计' } },
      { path: 'profile', name: 'Profile', component: () => import('../views/Profile.vue'), meta: { title: '个人中心' } },
    ],
  },
]

const router = createRouter({
  history: createWebHistory(),
  routes,
})

router.beforeEach((to, from, next) => {
  document.title = `${to.meta.title || '图书馆管理后台'} - 图书馆管理后台`
  const userStore = useUserStore()
  if (!to.meta.noAuth && !userStore.isLoggedIn) {
    next('/login')
  } else {
    next()
  }
})

export default router
