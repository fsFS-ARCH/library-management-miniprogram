import request from './request'

export const AuthAPI = {
  login: (username, password) => request.post('/auth/login/', { username, password }),
  logout: () => request.post('/auth/logout/'),
  changePassword: (data) => request.post('/auth/change_password/', data),
}

export const BookAPI = {
  getList: (params) => request.get('/books/', { params }),
  getDetail: (id) => request.get(`/books/${id}/`),
  create: (data) => request.post('/books/', data),
  update: (id, data) => request.put(`/books/${id}/`, data),
  remove: (id) => request.delete(`/books/${id}/`),
  batchImport: (data) => request.post('/books/batch/', data),
  importSample: () => request.post('/books/import_sample/'),
  getCategories: () => request.get('/books/categories/'),
  createCategory: (data) => request.post('/books/categories/', data),
  updateCategory: (id, data) => request.put(`/books/categories/${id}/`, data),
  removeCategory: (id) => request.delete(`/books/categories/${id}/`),
}

export const UserAPI = {
  getList: (params) => request.get('/users/list/', { params }),
  getDetail: (id) => request.get(`/users/list/${id}/`),
  updateStatus: (id, status) => request.put(`/users/list/${id}/status/`, { status }),
  updateRole: (id, role) => request.put(`/users/list/${id}/role/`, { role }),
}

export const BorrowAPI = {
  getRecords: (params) => request.get('/borrow/records/', { params }),
  getPending: () => request.get('/borrow/admin/pending/'),
  approve: (id) => request.post(`/borrow/admin/${id}/approve/`),
  reject: (id, remark) => request.post(`/borrow/admin/${id}/reject/`, { remark }),
  processReturn: (id) => request.post(`/borrow/admin/${id}/process_return/`),
  getOverdue: (params) => request.get('/borrow/admin/overdue/', { params }),
  getReservationPending: () => request.get('/borrow/admin/reservation_pending/'),
  setFee: (data) => request.post('/borrow/admin/set_fee/', data),
  getReservations: (params) => request.get('/borrow/reservation/', { params }),
  getAdminReservations: (params) => request.get('/borrow/admin/reservations/', { params }),
}

export const StatsAPI = {
  overview: () => request.get('/stats/overview/'),
  borrowRanking: () => request.get('/stats/borrow_ranking/'),
  bookRanking: (days) => request.get('/stats/book_ranking/', { params: { days } }),
  overdue: () => request.get('/stats/overdue/'),
  category: () => request.get('/stats/category/'),
}

export const LossAPI = {
  getList: (params) => request.get('/loss/admin/', { params }),
  handle: (id, data) => request.post(`/loss/admin/${id}/handle/`, data),
}

export const DriftAPI = {
  getPending: () => request.get('/drift/donation/pending/'),
  approve: (id) => request.post(`/drift/donation/${id}/approve/`),
  reject: (id, remark) => request.post(`/drift/donation/${id}/reject/`, { remark }),
}

export const FeedbackAPI = {
  getList: (params) => request.get('/feedback/', { params }),
  reply: (id, reply) => request.post(`/feedback/${id}/reply/`, { reply }),
}

export const AnnouncementAPI = {
  getList: (params) => request.get('/announcements/', { params }),
  create: (data) => request.post('/announcements/', data),
  update: (id, data) => request.put(`/announcements/${id}/`, data),
  remove: (id) => request.delete(`/announcements/${id}/`),
}

export const NotificationAPI = {
  broadcast: (data) => request.post('/notifications/broadcast/', data),
}
