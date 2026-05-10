const { request } = require('./request.js');

const AuthAPI = {
  login(username, password) {
    return request.post('/auth/login/', { username, password });
  },

  register(data) {
    return request.post('/auth/register/', data);
  },

  wechatLogin(code) {
    return request.post('/auth/wechat_login/', { code });
  },

  sendSMS(phone) {
    return request.post('/auth/sms/send/', { phone });
  },

  verifySMS(phone, code) {
    return request.post('/auth/sms/verify/', { phone, code });
  },

  logout() {
    return request.post('/auth/logout/');
  },

  changePassword(data) {
    return request.post('/auth/change_password/', data);
  }
};

const UserAPI = {
  getProfile() {
    return request.get('/users/profile/');
  },

  updateProfile(data) {
    return request.put('/users/profile/', data);
  },

  getUserList(params) {
    return request.get('/users/list/', params);
  }
};

const BookAPI = {
  getList(params) {
    return request.get('/books/', params);
  },

  getDetail(id) {
    return request.get(`/books/${id}/`);
  },

  getHotBooks() {
    return request.get('/books/hot/');
  },

  getNewBooks() {
    return request.get('/books/new/');
  },

  search(keyword, type = 'title') {
    return request.get('/books/search/', { keyword, type });
  },

  getCategories() {
    return request.get('/books/categories/');
  }
};

const BorrowAPI = {
  getRecords(params) {
    return request.get('/borrow/records/', params);
  },

  apply(bookId) {
    return request.post('/borrow/records/apply/', { book_id: bookId });
  },

  renew(borrowId) {
    return request.post('/borrow/records/renew/', { borrow_id: borrowId });
  },

  returnBook(borrowId) {
    return request.post('/borrow/records/return_book/', { borrow_id: borrowId });
  },

  getReservations(params) {
    return request.get('/borrow/reservation/', params);
  },

  reserve(bookId) {
    return request.post('/borrow/reservation/reserve/', { book_id: bookId });
  },

  cancelReservation(id) {
    return request.post(`/borrow/reservation/${id}/cancel/`);
  }
};

const NotificationAPI = {
  getList(params) {
    return request.get('/notifications/', params);
  },

  markRead(id) {
    return request.post(`/notifications/${id}/read/`);
  },

  getUnreadCount() {
    return request.get('/notifications/unread_count/');
  },

  markAllRead() {
    return request.post('/notifications/read_all/');
  }
};

const FavoriteAPI = {
  getList() {
    return request.get('/favorites/');
  },

  add(bookId) {
    return request.post('/favorites/add/', { book_id: bookId });
  },

  remove(id) {
    return request.delete(`/favorites/${id}/remove/`);
  }
};

const AnnouncementAPI = {
  getList(params) {
    return request.get('/announcements/', params);
  },

  getDetail(id) {
    return request.get(`/announcements/${id}/`);
  }
};

const FeedbackAPI = {
  create(data) {
    return request.post('/feedback/submit/', data);
  },

  getMyList(params) {
    return request.get('/feedback/', params);
  }
};

const LossAPI = {
  report(data) {
    return request.post('/loss/my/report/', data);
  },

  getMyList(params) {
    return request.get('/loss/my/', params);
  }
};

const DriftAPI = {
  getList(params) {
    return request.get('/drift/drift/', params);
  },

  getDetail(id) {
    return request.get(`/drift/drift/${id}/`);
  },

  donate(data) {
    return request.post('/drift/drift/donate/', data);
  },

  claim(id) {
    return request.post(`/drift/drift/${id}/claim/`);
  },

  getMyDonations() {
    return request.get('/drift/drift/my_donations/');
  },

  getMyClaims() {
    return request.get('/drift/drift/my_claims/');
  }
};

const DonationAPI = {
  donate(data) {
    return request.post('/drift/donation/donate/', data);
  },

  getMyList() {
    return request.get('/drift/donation/my/');
  }
};

module.exports = {
  AuthAPI,
  UserAPI,
  BookAPI,
  BorrowAPI,
  NotificationAPI,
  FavoriteAPI,
  AnnouncementAPI,
  FeedbackAPI,
  LossAPI,
  DriftAPI,
  DonationAPI
};
