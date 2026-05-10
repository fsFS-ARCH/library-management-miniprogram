const { BorrowAPI } = require('../../utils/api.js');
Page({
  data: { activeTab: 'pending', pendingList: [], activeList: [], overdueList: [] },
  onLoad() { this.loadData(); },
  onShow() { this.loadData(); },
  onTabChange(e) { this.setData({ activeTab: e.currentTarget.dataset.tab }); },
  async loadData() {
    try {
      const [pending, active, overdue] = await Promise.all([
        BorrowAPI.getPending(),
        BorrowAPI.getActive(),
        BorrowAPI.getOverdue()
      ]);
      this.setData({
        pendingList: pending.data?.list || [],
        activeList: active.data?.list || [],
        overdueList: overdue.data?.list || []
      });
    } catch (err) {}
  },
  async handleApprove(e) {
    const { id } = e.currentTarget.dataset;
    try { await BorrowAPI.approve(id); wx.showToast({ title: '已批准', icon: 'success' }); this.loadData(); } catch (err) {}
  },
  async handleReject(e) {
    const { id } = e.currentTarget.dataset;
    wx.showModal({ title: '拒绝借阅', editable: true, placeholderText: '请输入拒绝原因', success: async (res) => {
      if (res.confirm) { try { await BorrowAPI.reject(id, res.content || ''); wx.showToast({ title: '已拒绝', icon: 'success' }); this.loadData(); } catch (err) {} }
    }});
  },
  async handleReturn(e) {
    const { id } = e.currentTarget.dataset;
    wx.showModal({ title: '确认归还', content: '确认该图书已归还？', success: async (res) => {
      if (res.confirm) { try { await BorrowAPI.processReturn(id); wx.showToast({ title: '已归还', icon: 'success' }); this.loadData(); } catch (err) {} }
    }});
  },
  async handleSetFee(e) {
    const { id } = e.currentTarget.dataset;
    wx.showModal({ title: '设置罚款', editable: true, placeholderText: '请输入罚款金额', success: async (res) => {
      if (res.confirm) { try { await BorrowAPI.setFee({ borrow_id: id, fee: parseFloat(res.content) || 0 }); wx.showToast({ title: '已设置', icon: 'success' }); this.loadData(); } catch (err) {} }
    }});
  }
});
