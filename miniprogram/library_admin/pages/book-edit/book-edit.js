const { BookAPI } = require('../../utils/api.js');
Page({
  data: { id: '', title: '', author: '', isbn: '', publisher: '', publishYear: '', category: '', total: 1, description: '' },
  onLoad(e) {
    if (!e.id) { wx.navigateBack(); return; }
    this.setData({ id: e.id });
    BookAPI.getDetail(e.id).then(res => {
      const d = res.data;
      this.setData({ title: d.title, author: d.author, isbn: d.isbn, publisher: d.publisher || '', publishYear: d.publish_year || '', category: d.category || '', total: d.total || 1, description: d.description || '' });
    }).catch(() => {});
  },
  onTitleInput(e) { this.setData({ title: e.detail.value }); },
  onAuthorInput(e) { this.setData({ author: e.detail.value }); },
  onIsbnInput(e) { this.setData({ isbn: e.detail.value }); },
  onPublisherInput(e) { this.setData({ publisher: e.detail.value }); },
  onYearInput(e) { this.setData({ publishYear: e.detail.value }); },
  onCategoryInput(e) { this.setData({ category: e.detail.value }); },
  onTotalInput(e) { this.setData({ total: parseInt(e.detail.value) || 1 }); },
  onDescInput(e) { this.setData({ description: e.detail.value }); },
  async handleSubmit() {
    try {
      const res = await BookAPI.update(this.data.id, this.data);
      if (res.code === 200) { wx.showToast({ title: '更新成功', icon: 'success' }); setTimeout(() => wx.navigateBack(), 1500); }
    } catch (err) {}
  }
});
