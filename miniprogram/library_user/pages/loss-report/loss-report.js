const { LossAPI } = require('../../utils/api.js');
Page({
  data: { type: 'loss', bookId: '', description: '', myList: [] },
  onLoad() { this.loadMyReports(); },
  onTypeChange(e) { this.setData({ type: e.detail.value }); },
  onBookIdInput(e) { this.setData({ bookId: e.detail.value }); },
  onDescInput(e) { this.setData({ description: e.detail.value }); },
  async handleSubmit() {
    if (!this.data.bookId || !this.data.description) { wx.showToast({ title: '请填写完整', icon: 'none' }); return; }
    try {
      const res = await LossAPI.report({ book_id: this.data.bookId, type: this.data.type, description: this.data.description });
      if (res.code === 200) { wx.showToast({ title: '提交成功', icon: 'success' }); this.setData({ bookId: '', description: '' }); this.loadMyReports(); }
    } catch (err) {}
  },
  loadMyReports() {
    LossAPI.getMyList().then(res => { this.setData({ myList: res.data?.list || [] }); }).catch(() => {});
  }
});
