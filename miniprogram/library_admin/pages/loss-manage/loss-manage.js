const { LossAPI } = require('../../utils/api.js');
Page({
  data: { activeTab: 'pending', pendingList: [], allList: [] },
  onLoad() { this.loadData(); },
  onTabChange(e) { this.setData({ activeTab: e.currentTarget.dataset.tab }); },
  async loadData() {
    try {
      const [pending, all] = await Promise.all([LossAPI.getList({ status: 'pending' }), LossAPI.getList({})]);
      this.setData({ pendingList: pending.data?.list || [], allList: all.data?.list || [] });
    } catch (err) {}
  },
  async handleApprove(e) {
    const { id } = e.currentTarget.dataset;
    wx.showModal({ title: '确认丢损', editable: true, placeholderText: '请输入赔偿金额', success: async (res) => {
      if (res.confirm) { try { await LossAPI.handle(id, { status: 'approved', compensation_fee: parseFloat(res.content) || 0 }); wx.showToast({ title: '已确认', icon: 'success' }); this.loadData(); } catch (err) {} }
    }});
  },
  async handleReject(e) {
    const { id } = e.currentTarget.dataset;
    try { await LossAPI.handle(id, { status: 'rejected' }); wx.showToast({ title: '已拒绝', icon: 'success' }); this.loadData(); } catch (err) {}
  },
  async handlePaid(e) {
    const { id } = e.currentTarget.dataset;
    try { await LossAPI.handle(id, { status: 'paid' }); wx.showToast({ title: '已标记赔偿', icon: 'success' }); this.loadData(); } catch (err) {}
  }
});
