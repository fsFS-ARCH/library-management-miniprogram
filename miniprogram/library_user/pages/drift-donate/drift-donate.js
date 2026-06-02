const { DriftAPI } = require('../../utils/api.js');
Page({
  data: { title: '', author: '', message: '' },
  onTitleInput(e) { this.setData({ title: e.detail.value }); },
  onAuthorInput(e) { this.setData({ author: e.detail.value }); },
  onMessageInput(e) { this.setData({ message: e.detail.value }); },
  async handleSubmit() {
    const { title, author } = this.data;
    if (!title) { wx.showToast({ title: '请填写书名', icon: 'none' }); return; }
    try {
      const res = await DriftAPI.donate({
        title,
        author: author || undefined,
        donor_message: this.data.message || undefined
      });
      if (res.code === 200) { wx.showToast({ title: '捐赠成功', icon: 'success' }); setTimeout(() => wx.navigateBack(), 1500); }
    } catch (err) {}
  }
});
