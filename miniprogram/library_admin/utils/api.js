const { request } = require('./request.js');

const AuthAPI = {
  login(username, password) { return request.post('/auth/login/', { username, password }); },
  logout() { return request.post('/auth/logout/'); }
};

const BookAPI = {
  getList(params) { return request.get('/books/', params); },
  getDetail(id) { return request.get(`/books/${id}/`); },
  create(data) { return request.post('/books/', data); },
  update(id, data) { return request.put(`/books/${id}/`, data); },
  remove(id) { return request.delete(`/books/${id}/`); },
  batchImport(data) { return request.post('/books/batch/', data); },
  getCategories() { return request.get('/books/categories/'); },
  createCategory(data) { return request.post('/books/categories/', data); },
  updateCategory(id, data) { return request.put(`/books/categories/${id}/`, data); },
  removeCategory(id) { return request.delete(`/books/categories/${id}/`); }
};

const UserAPI = {
  getList(params) { return request.get('/users/list/', params); },
  getDetail(id) { return request.get(`/users/list/${id}/`); },
  updateStatus(id, status) { return request.put(`/users/list/${id}/status/`, { status }); },
  updateRole(id, role) { return request.put(`/users/list/${id}/role/`, { role }); }
};

const BorrowAPI = {
  getPending() { return request.get('/borrow/admin/pending/'); },
  approve(id) { return request.post(`/borrow/admin/${id}/approve/`); },
  reject(id, remark) { return request.post(`/borrow/admin/${id}/reject/`, { remark }); },
  processReturn(id) { return request.post(`/borrow/admin/${id}/process_return/`); },
  getOverdue() { return request.get('/borrow/admin/overdue/'); },
  getReservationPending() { return request.get('/borrow/admin/reservation_pending/'); },
  setFee(data) { return request.post('/borrow/admin/set_fee/', data); }
};

const StatsAPI = {
  overview() { return request.get('/stats/overview/'); },
  borrowRanking() { return request.get('/stats/borrow_ranking/'); },
  bookRanking(days) { return request.get('/stats/book_ranking/', { days }); },
  overdue() { return request.get('/stats/overdue/'); },
  category() { return request.get('/stats/category/'); }
};

const LossAPI = {
  getList(params) { return request.get('/loss/admin/', params); },
  handle(id, data) { return request.post(`/loss/admin/${id}/handle/`, data); }
};

const DriftAPI = {
  getPending() { return request.get('/drift/donation/pending/'); },
  approve(id) { return request.post(`/drift/donation/${id}/approve/`); },
  reject(id, remark) { return request.post(`/drift/donation/${id}/reject/`, { remark }); }
};

const FeedbackAPI = {
  getList(params) { return request.get('/feedback/', params); },
  reply(id, reply) { return request.post(`/feedback/${id}/reply/`, { reply }); }
};

const AnnouncementAPI = {
  getList(params) { return request.get('/announcements/', params); },
  create(data) { return request.post('/announcements/', data); },
  update(id, data) { return request.put(`/announcements/${id}/`, data); },
  remove(id) { return request.delete(`/announcements/${id}/`); }
};

const NotificationAPI = {
  broadcast(data) { return request.post('/notifications/broadcast/', data); }
};

module.exports = { AuthAPI, BookAPI, UserAPI, BorrowAPI, StatsAPI, LossAPI, DriftAPI, FeedbackAPI, AnnouncementAPI, NotificationAPI };
