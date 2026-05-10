const { DriftAPI } = require('../../utils/api.js');
Page({
  data: { title: '', author: '', isbn: '', message: '' },
  onTitleInput(e) { this.setData({ title: e.detail.value }); },
  onAuthorInput(e) { this.setData({ author: e.detail.value }); },
  onIsbnInput(e) { this.setData({ isbn: e.detail.value }); },
  onMessageInput(e) { this.setData({ message: e.detail.value }); },
  async handleSubmit() {
    const { title, author, isbn } = this.data;
    if (!title || !author || !isbn) { wx.showToast({ title: '请填写必要信息', icon: 'none' }); return; }
    try {
      const res = await DriftAPI.donate(this.data);
      if (res.code === 200) { wx.showToast({ title: '捐赠申请已提交', icon: 'success' }); setTimeout(() => wx.navigateBack(), 1500); }
    } catch (err) {}
  }
});
