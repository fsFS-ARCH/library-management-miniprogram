const { BorrowAPI } = require('../../utils/api.js');
Page({
  data: { reservations: [] },
  onLoad() { this.loadData(); },
  async loadData() {
    try { const res = await BorrowAPI.getReservationPending(); this.setData({ reservations: res.data?.list || [] }); } catch (err) {}
  },
  async handleApprove(e) {
    const { id } = e.currentTarget.dataset;
    try { await BorrowAPI.approve(id); wx.showToast({ title: '已确认', icon: 'success' }); this.loadData(); } catch (err) {}
  },
  async handleCancel(e) {
    const { id } = e.currentTarget.dataset;
    try { await BorrowAPI.reject(id, '管理员取消'); wx.showToast({ title: '已取消', icon: 'success' }); this.loadData(); } catch (err) {}
  }
});
