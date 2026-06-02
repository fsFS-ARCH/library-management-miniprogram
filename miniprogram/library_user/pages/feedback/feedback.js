const { FeedbackAPI } = require('../../utils/api.js');

Page({
  data: {
    type: 'suggestion',
    content: '',
    contact: '',
    myList: []
  },

  onLoad() {
    this.loadMyList();
  },

  onTypeChange(e) { this.setData({ type: e.detail.value }); },
  onContentInput(e) { this.setData({ content: e.detail.value }); },
  onContactInput(e) { this.setData({ contact: e.detail.value }); },

  async handleSubmit() {
    const { type, content, contact } = this.data;
    if (!content) { wx.showToast({ title: '请输入反馈内容', icon: 'none' }); return; }
    try {
      const res = await FeedbackAPI.submit({
        type: type,
        content: content,
        contact: contact || undefined
      });
      if (res.code === 200) {
        wx.showToast({ title: '提交成功', icon: 'success' });
        this.setData({ type: 'suggestion', content: '', contact: '' });
        this.loadMyList();
      }
    } catch (err) {}
  },

  loadMyList() {
    FeedbackAPI.getMyList().then(res => {
      this.setData({ myList: res.data?.list || [] });
    }).catch(() => {});
  }
});
