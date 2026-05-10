const app = getApp();
Page({
  data: { userInfo: null },
  onLoad() { this.setData({ userInfo: app.globalData.userInfo }); },
  onShow() { this.setData({ userInfo: app.globalData.userInfo }); },
  goToAnnouncement() { wx.navigateTo({ url: '/pages/announcement-manage/announcement-manage' }); },
  goToStats() { wx.navigateTo({ url: '/pages/stats/stats' }); },
  goToLoss() { wx.navigateTo({ url: '/pages/loss-manage/loss-manage' }); },
  goToDrift() { wx.navigateTo({ url: '/pages/drift-manage/drift-manage' }); },
  goToFeedback() { wx.navigateTo({ url: '/pages/feedback-manage/feedback-manage' }); },
  handleLogout() {
    wx.showModal({ title: '退出登录', content: '确定要退出登录吗？', success: (res) => {
      if (res.confirm) app.logout();
    }});
  }
});
