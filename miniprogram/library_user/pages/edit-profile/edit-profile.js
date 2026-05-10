const { UserAPI, AuthAPI } = require('../../utils/api.js');
const app = getApp();

Page({
  data: { realName: '', phone: '', email: '', department: '' },
  onLoad() {
    const user = app.globalData.userInfo;
    if (user) {
      this.setData({
        realName: user.real_name || '',
        phone: user.phone || '',
        email: user.email || '',
        department: user.department || ''
      });
    }
  },
  onRealNameInput(e) { this.setData({ realName: e.detail.value }); },
  onPhoneInput(e) { this.setData({ phone: e.detail.value }); },
  onEmailInput(e) { this.setData({ email: e.detail.value }); },
  onDepartmentInput(e) { this.setData({ department: e.detail.value }); },
  async handleSave() {
    try {
      const res = await UserAPI.updateProfile({
        real_name: this.data.realName,
        phone: this.data.phone,
        email: this.data.email,
        department: this.data.department
      });
      if (res.code === 200) {
        const updatedUser = { ...app.globalData.userInfo, ...res.data };
        app.globalData.userInfo = updatedUser;
        wx.setStorageSync('userInfo', updatedUser);
        wx.showToast({ title: '保存成功', icon: 'success' });
        setTimeout(() => wx.navigateBack(), 1500);
      }
    } catch (err) {}
  },
  async handleChangePassword() {
    wx.navigateTo({ url: '/pages/change-password/change-password' });
  }
});
