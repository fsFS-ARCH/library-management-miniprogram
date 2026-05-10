const { BookAPI } = require('../../utils/api.js');
Page({
  data: { books: [], keyword: '', page: 1, total: 0, category: '' },
  onLoad() { this.loadBooks(); },
  onShow() { this.loadBooks(); },
  onSearchInput(e) { this.setData({ keyword: e.detail.value }); },
  handleSearch() { this.setData({ page: 1 }); this.loadBooks(); },
  async loadBooks() {
    try {
      const params = { page: this.data.page, page_size: 20 };
      if (this.data.keyword) params.keyword = this.data.keyword;
      if (this.data.category) params.category = this.data.category;
      const res = await BookAPI.getList(params);
      this.setData({ books: res.data?.list || [], total: res.data?.total || 0 });
    } catch (err) {}
  },
  goToAdd() { wx.navigateTo({ url: '/pages/book-add/book-add' }); },
  goToEdit(e) { const { id } = e.currentTarget.dataset; wx.navigateTo({ url: `/pages/book-edit/book-edit?id=${id}` }); },
  async handleDelete(e) {
    const { id } = e.currentTarget.dataset;
    wx.showModal({ title: '确认删除', content: '确定要删除该图书吗？', success: async (res) => {
      if (res.confirm) { try { await BookAPI.remove(id); wx.showToast({ title: '已删除', icon: 'success' }); this.loadBooks(); } catch (err) {} }
    }});
  },
  goToCategory() { wx.navigateTo({ url: '/pages/category-manage/category-manage' }); },
  loadMore() {
    if (this.data.books.length >= this.data.total) return;
    this.setData({ page: this.data.page + 1 });
    this.loadBooks();
  }
});
