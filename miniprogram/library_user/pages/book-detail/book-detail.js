const { BookAPI, BorrowAPI, FavoriteAPI } = require('../../utils/api.js');
const app = getApp();

Page({
  data: {
    book: null,
    isFavorite: false,
    favoriteId: null,
    userInfo: null,
    coverError: false
  },

  onLoad(e) {
    const id = e.id;
    if (!id) {
      wx.showToast({ title: '参数错误', icon: 'none' });
      wx.navigateBack();
      return;
    }
    this.setData({ userInfo: app.globalData.userInfo });
    this.bookId = id;
    this.loadBook(id);
    this.checkFavorite(id);
  },

  loadBook(id) {
    BookAPI.getDetail(id).then(res => {
      this.setData({ book: res.data, coverError: false });
    }).catch(err => {
      wx.showToast({ title: '加载失败', icon: 'none' });
    });
  },

  checkFavorite(bookId) {
    if (!app.globalData.token) return;
    FavoriteAPI.getList().then(res => {
      const favorites = res.data || [];
      const numId = Number(bookId);
      const fav = favorites.find(f => f.book && (f.book.id === numId || f.book.id === bookId));
      this.setData({ isFavorite: !!fav, favoriteId: fav ? fav.id : null });
    }).catch(() => {});
  },

  onCoverError() {
    this.setData({ coverError: true });
  },

  async handleBorrow() {
    if (!app.checkLogin()) return;
    const bookId = this.data.book.id;
    try {
      const res = await BorrowAPI.apply(bookId);
      if (res.code === 200) {
        wx.showModal({
          title: '借阅成功',
          content: `《${this.data.book.title}》借阅成功！`,
          showCancel: false
        });
        this.loadBook(bookId);
      }
    } catch (err) {}
  },

  async handleReserve() {
    if (!app.checkLogin()) return;
    const bookId = this.data.book.id;
    try {
      const res = await BorrowAPI.reserve(bookId);
      if (res.code === 200) {
        wx.showModal({
          title: '预约成功',
          content: '预约成功，请等待通知取书！',
          showCancel: false
        });
      }
    } catch (err) {}
  },

  async handleFavorite() {
    if (!app.checkLogin()) return;
    try {
      if (this.data.isFavorite && this.data.favoriteId) {
        await FavoriteAPI.remove(this.data.favoriteId);
        this.setData({ isFavorite: false, favoriteId: null });
        wx.showToast({ title: '已取消收藏', icon: 'success' });
      } else {
        const res = await FavoriteAPI.add(this.data.book.id);
        this.setData({ isFavorite: true });
        if (res.data) {
          this.setData({ favoriteId: res.data.id });
        }
        wx.showToast({ title: '已添加收藏', icon: 'success' });
      }
    } catch (err) {}
  }
});
