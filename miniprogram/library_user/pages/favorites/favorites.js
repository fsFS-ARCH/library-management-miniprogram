const { FavoriteAPI } = require('../../utils/api.js');
Page({
  data: { favorites: [] },
  onLoad() { this.loadFavorites(); },
  onShow() { this.loadFavorites(); },
  loadFavorites() {
    FavoriteAPI.getList().then(res => {
      this.setData({ favorites: res.data || [] });
    }).catch(() => {});
  },
  async handleRemove(e) {
    const { id } = e.currentTarget.dataset;
    try {
      await FavoriteAPI.remove(id);
      wx.showToast({ title: '已取消', icon: 'success' });
      this.loadFavorites();
    } catch (err) {}
  },
  goToDetail(e) {
    const { id } = e.currentTarget.dataset;
    wx.navigateTo({ url: `/pages/book-detail/book-detail?id=${id}` });
  }
});
