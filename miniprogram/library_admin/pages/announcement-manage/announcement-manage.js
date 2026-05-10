const { AnnouncementAPI, NotificationAPI } = require('../../utils/api.js');
Page({
  data: { announcements: [], showForm: false, formTitle: '', formContent: '', formType: 'notice', formIsTop: false, editId: null },
  onLoad() { this.loadData(); },
  async loadData() {
    try { const res = await AnnouncementAPI.getList({ page_size: 50 }); this.setData({ announcements: res.data?.list || [] }); } catch (err) {}
  },
  showAddForm() { this.setData({ showForm: true, editId: null, formTitle: '', formContent: '', formType: 'notice', formIsTop: false }); },
  hideForm() { this.setData({ showForm: false }); },
  onTitleInput(e) { this.setData({ formTitle: e.detail.value }); },
  onContentInput(e) { this.setData({ formContent: e.detail.value }); },
  onTypeChange(e) { this.setData({ formType: e.detail.value }); },
  onTopChange(e) { this.setData({ formIsTop: e.detail.value }); },
  async handleSubmit() {
    if (!this.data.formTitle || !this.data.formContent) { wx.showToast({ title: '请填写完整', icon: 'none' }); return; }
    const data = { title: this.data.formTitle, content: this.data.formContent, type: this.data.formType, is_top: this.data.formIsTop };
    try {
      if (this.data.editId) { await AnnouncementAPI.update(this.data.editId, data); } else { await AnnouncementAPI.create(data); }
      wx.showToast({ title: '保存成功', icon: 'success' }); this.hideForm(); this.loadData();
    } catch (err) {}
  },
  editAnnouncement(e) {
    const item = e.currentTarget.dataset.item;
    this.setData({ showForm: true, editId: item.id, formTitle: item.title, formContent: item.content, formType: item.type, formIsTop: item.is_top });
  },
  async deleteAnnouncement(e) {
    const { id } = e.currentTarget.dataset;
    wx.showModal({ title: '确认删除', content: '确定要删除该公告吗？', success: async (res) => {
      if (res.confirm) { try { await AnnouncementAPI.remove(id); wx.showToast({ title: '已删除', icon: 'success' }); this.loadData(); } catch (err) {} }
    }});
  }
});
