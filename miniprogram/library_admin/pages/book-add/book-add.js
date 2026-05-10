const { BookAPI } = require('../../utils/api.js');
Page({
  data: { title: '', author: '', isbn: '', publisher: '', publishYear: '', category: '', total: 1, description: '', coverUrl: '' },
  onTitleInput(e) { this.setData({ title: e.detail.value }); },
  onAuthorInput(e) { this.setData({ author: e.detail.value }); },
  onIsbnInput(e) { this.setData({ isbn: e.detail.value }); },
  onPublisherInput(e) { this.setData({ publisher: e.detail.value }); },
  onYearInput(e) { this.setData({ publishYear: e.detail.value }); },
  onCategoryInput(e) { this.setData({ category: e.detail.value }); },
  onTotalInput(e) { this.setData({ total: parseInt(e.detail.value) || 1 }); },
  onDescInput(e) { this.setData({ description: e.detail.value }); },
  async handleSubmit() {
    const { title, author, isbn } = this.data;
    if (!title || !author || !isbn) { wx.showToast({ title: '请填写必要信息', icon: 'none' }); return; }
    try {
      const res = await BookAPI.create(this.data);
      if (res.code === 200) { wx.showToast({ title: '添加成功', icon: 'success' }); setTimeout(() => wx.navigateBack(), 1500); }
    } catch (err) {}
  }
});
