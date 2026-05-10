const { BookAPI } = require('../../utils/api.js');
Page({
  data: { categories: [], newName: '' },
  onLoad() { this.loadCategories(); },
  async loadCategories() {
    try { const res = await BookAPI.getCategories(); this.setData({ categories: res.data || [] }); } catch (err) {}
  },
  onNameInput(e) { this.setData({ newName: e.detail.value }); },
  async handleAdd() {
    if (!this.data.newName) { wx.showToast({ title: '请输入分类名称', icon: 'none' }); return; }
    try { await BookAPI.createCategory({ name: this.data.newName }); wx.showToast({ title: '添加成功', icon: 'success' }); this.setData({ newName: '' }); this.loadCategories(); } catch (err) {}
  },
  async handleDelete(e) {
    const { id } = e.currentTarget.dataset;
    wx.showModal({ title: '确认删除', content: '确定要删除该分类吗？', success: async (res) => {
      if (res.confirm) { try { await BookAPI.removeCategory(id); wx.showToast({ title: '已删除', icon: 'success' }); this.loadCategories(); } catch (err) {} }
    }});
  }
});
