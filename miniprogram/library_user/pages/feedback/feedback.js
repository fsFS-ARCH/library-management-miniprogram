const { FeedbackAPI } = require('../../utils/api.js');
Page({
  data: { type: 'suggestion', content: '', images: [], myList: [] },
  onLoad() { this.loadMyFeedback(); },
  onTypeChange(e) { this.setData({ type: e.detail.value }); },
  onContentInput(e) { this.setData({ content: e.detail.value }); },
  async handleSubmit() {
    if (!this.data.content) { wx.showToast({ title: '请输入反馈内容', icon: 'none' }); return; }
    try {
      const res = await FeedbackAPI.create({ type: this.data.type, content: this.data.content });
      if (res.code === 200) { wx.showToast({ title: '提交成功', icon: 'success' }); this.setData({ content: '' }); this.loadMyFeedback(); }
    } catch (err) {}
  },
  loadMyFeedback() {
    FeedbackAPI.getMyList().then(res => { this.setData({ myList: res.data?.list || [] }); }).catch(() => {});
  }
});
