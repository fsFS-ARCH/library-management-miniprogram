const { AuthAPI, UserAPI, NotificationAPI, BorrowAPI } = require('../../utils/api.js');
const app = getApp();

Page({
  data: {
    userInfo: null,
    unreadCount: 0,
    borrowingCount: 0,
    overdueCount: 0
  },

  onLoad() {
    this.setData({ userInfo: app.globalData.userInfo });
  },

  onShow() {
    this.setData({ userInfo: app.globalData.userInfo });
    this.loadCounts();
  },

  async loadCounts() {
    try {
      const [notifRes, borrowRes] = await Promise.all([
        NotificationAPI.getUnreadCount(),
        BorrowAPI.getRecords({ status: 'approved', page_size: 100 })
      ]);
      const borrowList = borrowRes.data?.list || [];
      const now = new Date();
      now.setHours(0, 0, 0, 0);
      let overdueCount = 0;
      borrowList.forEach(r => {
        if (r.due_date) {
          const due = new Date(r.due_date);
          due.setHours(0, 0, 0, 0);
          if (due < now) overdueCount++;
        }
      });
      this.setData({
        unreadCount: notifRes.data?.count || 0,
        borrowingCount: borrowList.length,
        overdueCount: overdueCount
      });
    } catch (err) {}
  },

  goToEditProfile() {
    wx.navigateTo({ url: '/pages/edit-profile/edit-profile' });
  },

  goToFavorites() {
    wx.navigateTo({ url: '/pages/favorites/favorites' });
  },

  goToNotifications() {
    wx.navigateTo({ url: '/pages/notifications/notifications' });
  },

  goToAnnouncements() {
    wx.navigateTo({ url: '/pages/announcements/announcements' });
  },

  goToFeedback() {
    wx.navigateTo({ url: '/pages/feedback/feedback' });
  },

  goToLossReport() {
    wx.navigateTo({ url: '/pages/loss-report/loss-report' });
  },

  goToDrift() {
    wx.navigateTo({ url: '/pages/drift/drift' });
  },

  goToRules() {
    wx.navigateTo({ url: '/pages/rules/rules' });
  },

  handleChangePassword() {
    wx.navigateTo({ url: '/pages/change-password/change-password' });
  },

  handleLogout() {
    wx.showModal({
      title: '确认退出',
      content: '确定要退出登录吗？',
      success: (res) => {
        if (res.confirm) {
          AuthAPI.logout().then(() => {
            app.logout();
          }).catch(() => {
            app.logout();
          });
        }
      }
    });
  }
});
