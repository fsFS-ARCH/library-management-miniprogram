const { UserAPI } = require('../../utils/api.js');
Page({
  data: { users: [], keyword: '', page: 1, total: 0 },
  onLoad() { this.loadUsers(); },
  onSearchInput(e) { this.setData({ keyword: e.detail.value }); },
  handleSearch() { this.setData({ page: 1 }); this.loadUsers(); },
  async loadUsers() {
    try {
      const params = { page: this.data.page, page_size: 20 };
      if (this.data.keyword) params.keyword = this.data.keyword;
      const res = await UserAPI.getList(params);
      this.setData({ users: res.data?.list || [], total: res.data?.total || 0 });
    } catch (err) {}
  },
  async handleToggleStatus(e) {
    const { id, status } = e.currentTarget.dataset;
    const newStatus = status === 'active' ? 'disabled' : 'active';
    try { await UserAPI.updateStatus(id, newStatus); wx.showToast({ title: '已更新', icon: 'success' }); this.loadUsers(); } catch (err) {}
  },
  async handleToggleRole(e) {
    const { id, role } = e.currentTarget.dataset;
    const newRole = role === 'student' ? 'teacher' : 'student';
    try { await UserAPI.updateRole(id, newRole); wx.showToast({ title: '已更新', icon: 'success' }); this.loadUsers(); } catch (err) {}
  }
});
