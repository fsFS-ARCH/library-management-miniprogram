const { FeedbackAPI } = require('../../utils/api.js');
Page({
  data: { feedbacks: [], activeTab: 'pending' },
  onLoad() { this.loadData(); },
  onTabChange(e) { this.setData({ activeTab: e.currentTarget.dataset.tab }); },
  async loadData() {
    try { const res = await FeedbackAPI.getList({}); this.setData({ feedbacks: res.data?.list || [] }); } catch (err) {}
  },
  async handleReply(e) {
    const { id } = e.currentTarget.dataset;
    wx.showModal({ title: '回复反馈', editable: true, placeholderText: '请输入回复内容', success: async (res) => {
      if (res.confirm) { try { await FeedbackAPI.reply(id, res.content || ''); wx.showToast({ title: '已回复', icon: 'success' }); this.loadData(); } catch (err) {} }
    }});
  }
});
