const { BookAPI, AnnouncementAPI, BorrowAPI } = require('../../utils/api.js');

Page({
  data: {
    categories: [],
    hotBooks: [],
    newBooks: [],
    announcements: [],
    userInfo: null
  },

  onLoad() {
    const app = getApp();
    this.setData({ userInfo: app.globalData.userInfo });
    this.loadData();
  },

  onShow() {
    const app = getApp();
    this.setData({ userInfo: app.globalData.userInfo });
    this.checkUnreadNotifications();
  },

  async loadData() {
    try {
      const [categories, hotBooks, newBooks, announcements] = await Promise.all([
        BookAPI.getCategories(),
        BookAPI.getHotBooks(),
        BookAPI.getNewBooks(),
        AnnouncementAPI.getList({ page_size: 5 })
      ]);

      this.setData({
        categories: categories.data || [],
        hotBooks: hotBooks.data || [],
        newBooks: newBooks.data || [],
        announcements: announcements.data?.list || []
      });
    } catch (err) {
      console.error('加载数据失败', err);
    }
  },

  async checkUnreadNotifications() {
    try {
      const res = await require('../../utils/api.js').NotificationAPI.getUnreadCount();
      const count = res.data?.count || 0;
      if (count > 0) {
        wx.setTabBarBadge({
          index: 3,
          text: String(count > 99 ? '99+' : count)
        });
      } else {
        wx.removeTabBarBadge({ index: 3 });
      }
    } catch (err) {
      console.error('检查未读消息失败', err);
    }
  },

  goToSearch() {
    wx.switchTab({ url: '/pages/search/search' });
  },

  goToCategory(e) {
    const { id, name } = e.currentTarget.dataset;
    const app = getApp();
    app.globalData.categoryFilter = { categoryId: id, categoryName: name };
    wx.switchTab({
      url: '/pages/search/search'
    });
  },

  goToBookDetail(e) {
    const { id } = e.currentTarget.dataset;
    wx.navigateTo({
      url: `/pages/book-detail/book-detail?id=${id}`
    });
  },

  goToAnnouncement(e) {
    const { id } = e.currentTarget.dataset;
    wx.navigateTo({
      url: `/pages/announcement-detail/announcement-detail?id=${id}`
    });
  },

  goToAnnouncements() {
    wx.navigateTo({
      url: '/pages/announcements/announcements'
    });
  },

  goToRules() {
    wx.navigateTo({
      url: '/pages/rules/rules'
    });
  }
});
