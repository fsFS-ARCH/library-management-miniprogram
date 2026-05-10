const { BorrowAPI } = require('../../utils/api.js');
Page({
  data: { overdueList: [] },
  onLoad() { this.loadData(); },
  async loadData() {
    try { const res = await BorrowAPI.getOverdue(); this.setData({ overdueList: res.data?.list || [] }); } catch (err) {}
  },
  async handleSetFee(e) {
    const { id } = e.currentTarget.dataset;
    wx.showModal({ title: '设置罚款', editable: true, placeholderText: '请输入罚款金额', success: async (res) => {
      if (res.confirm) { try { await BorrowAPI.setFee({ borrow_id: id, fee: parseFloat(res.content) || 0 }); wx.showToast({ title: '已设置', icon: 'success' }); this.loadData(); } catch (err) {} }
    }});
  },
  async handleReturn(e) {
    const { id } = e.currentTarget.dataset;
    wx.showModal({ title: '确认归还', content: '确认该图书已归还？', success: async (res) => {
      if (res.confirm) { try { await BorrowAPI.processReturn(id); wx.showToast({ title: '已归还', icon: 'success' }); this.loadData(); } catch (err) {} }
    }});
  }
});
