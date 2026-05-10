const { DriftAPI } = require('../../utils/api.js');
Page({
  data: { pendingList: [], allList: [], activeTab: 'pending' },
  onLoad() { this.loadData(); },
  onTabChange(e) { this.setData({ activeTab: e.currentTarget.dataset.tab }); },
  async loadData() {
    try {
      const [pending, all] = await Promise.all([DriftAPI.getPending(), DriftAPI.getAll()]);
      this.setData({ pendingList: pending.data?.list || [], allList: all.data?.list || [] });
    } catch (err) {}
  },
  async handleApprove(e) {
    const { id } = e.currentTarget.dataset;
    try { await DriftAPI.approve(id); wx.showToast({ title: '已通过', icon: 'success' }); this.loadData(); } catch (err) {}
  },
  async handleReject(e) {
    const { id } = e.currentTarget.dataset;
    wx.showModal({ title: '拒绝捐赠', editable: true, placeholderText: '请输入拒绝原因', success: async (res) => {
      if (res.confirm) { try { await DriftAPI.reject(id, res.content || ''); wx.showToast({ title: '已拒绝', icon: 'success' }); this.loadData(); } catch (err) {} }
    }});
  }
});
