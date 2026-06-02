const { BookAPI } = require('../../utils/api.js');

Page({
  data: {
    keyword: '',
    searchType: 'title',
    books: [],
    categories: [],
    history: [],
    isLoading: false,
    page: 1,
    hasMore: true
  },

  onLoad(e) {
    if (e.categoryId) {
      this.setData({ keyword: e.categoryName || '' });
      this.loadByCategory(e.categoryId);
    } else {
      this.loadCategories();
    }
    this.loadHistory();
  },

  onShow() {
    const app = getApp();
    const filter = app.globalData.categoryFilter;
    if (filter) {
      this.setData({ keyword: filter.categoryName || '' });
      this.loadByCategory(filter.categoryId);
      app.globalData.categoryFilter = null;
    }
  },

  loadCategories() {
    BookAPI.getCategories().then(res => {
      this.setData({ categories: res.data || [] });
    });
  },

  loadHistory() {
    const history = wx.getStorageSync('searchHistory') || [];
    this.setData({ history });
  },

  loadByCategory(categoryId) {
    BookAPI.getList({ category: categoryId, page_size: 50 }).then(res => {
      this.setData({ books: res.data?.list || [] });
    });
  },

  onSearchInput(e) {
    this.setData({ keyword: e.detail.value });
  },

  onSearchTypeChange(e) {
    this.setData({ searchType: e.detail.value });
  },

  async doSearch() {
    const { keyword, searchType, page } = this.data;
    if (!keyword) {
      wx.showToast({ title: '请输入关键词', icon: 'none' });
      return;
    }

    this.setData({ isLoading: true, page: 1 });

    try {
      const res = await BookAPI.search(keyword, searchType);
      const books = res.data || [];

      this.setData({ books, isLoading: false, hasMore: false });
      this.saveHistory(keyword);
    } catch (err) {
      this.setData({ isLoading: false });
    }
  },

  saveHistory(keyword) {
    let history = wx.getStorageSync('searchHistory') || [];
    history = history.filter(h => h !== keyword);
    history.unshift(keyword);
    history = history.slice(0, 10);
    wx.setStorageSync('searchHistory', history);
    this.setData({ history });
  },

  clearHistory() {
    wx.removeStorageSync('searchHistory');
    this.setData({ history: [] });
  },

  useHistory(e) {
    const keyword = e.currentTarget.dataset.keyword;
    this.setData({ keyword });
    this.doSearch();
  },

  goToCategory(e) {
    const { id } = e.currentTarget.dataset;
    const category = this.data.categories.find(c => c.id === id);
    this.setData({ keyword: category ? category.name : '' });
    this.loadByCategory(id);
  },

  goToDetail(e) {
    const { id } = e.currentTarget.dataset;
    wx.navigateTo({ url: `/pages/book-detail/book-detail?id=${id}` });
  },

  onReachBottom() {
    if (!this.data.hasMore) return;
  }
});
