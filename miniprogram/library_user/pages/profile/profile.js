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

  loadCounts() {
    Promise.all([
      NotificationAPI.getUnreadCount(),
      BorrowAPI.getRecords({ status: 'approved' }),
      BorrowAPI.getRecords({ status: 'overdue' })
    ]).then(([notifRes, borrowRes, overdueRes]) => {
      this.setData({
        unreadCount: notifRes.data?.count || 0,
        borrowingCount: borrowRes.data?.list?.length || 0,
        overdueCount: overdueRes.data?.list?.length || 0
      });
    }).catch(() => {});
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
