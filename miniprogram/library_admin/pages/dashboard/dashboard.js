const { StatsAPI, BorrowAPI } = require('../../utils/api.js');
Page({
  data: {
    overview: {},
    pendingBorrows: 0,
    pendingReservations: 0,
    bookRanking: []
  },
  onLoad() { this.loadData(); },
  onShow() { this.loadData(); },
  async loadData() {
    try {
      const [overview, pending, reservations, ranking] = await Promise.all([
        StatsAPI.overview(),
        BorrowAPI.getPending(),
        BorrowAPI.getReservationPending(),
        StatsAPI.bookRanking(30)
      ]);
      this.setData({
        overview: overview.data || {},
        pendingBorrows: pending.data?.list?.length || 0,
        pendingReservations: reservations.data?.list?.length || 0,
        bookRanking: ranking.data || []
      });
    } catch (err) {}
  },
  goToBookManage() { wx.switchTab({ url: '/pages/book-manage/book-manage' }); },
  goToBorrowManage() { wx.switchTab({ url: '/pages/borrow-manage/borrow-manage' }); },
  goToUserManage() { wx.navigateTo({ url: '/pages/user-manage/user-manage' }); },
  goToOverdue() { wx.navigateTo({ url: '/pages/overdue-manage/overdue-manage' }); },
  goToReservation() { wx.navigateTo({ url: '/pages/reservation-manage/reservation-manage' }); },
  goToLoss() { wx.navigateTo({ url: '/pages/loss-manage/loss-manage' }); },
  goToDrift() { wx.navigateTo({ url: '/pages/drift-manage/drift-manage' }); },
  goToFeedback() { wx.navigateTo({ url: '/pages/feedback-manage/feedback-manage' }); },
  goToAnnouncement() { wx.navigateTo({ url: '/pages/announcement-manage/announcement-manage' }); },
  goToStats() { wx.navigateTo({ url: '/pages/stats/stats' }); }
});
