const { AuthAPI } = require('../../utils/api.js');
const app = getApp();

Page({
  data: {
    oldPassword: '',
    newPassword: '',
    confirmPassword: ''
  },

  onOldPasswordInput(e) { this.setData({ oldPassword: e.detail.value }); },
  onNewPasswordInput(e) { this.setData({ newPassword: e.detail.value }); },
  onConfirmPasswordInput(e) { this.setData({ confirmPassword: e.detail.value }); },

  async handleChangePassword() {
    const { oldPassword, newPassword, confirmPassword } = this.data;
    if (!oldPassword || !newPassword) {
      wx.showToast({ title: '请填写密码', icon: 'none' });
      return;
    }
    if (newPassword.length < 6) {
      wx.showToast({ title: '新密码至少6位', icon: 'none' });
      return;
    }
    if (newPassword !== confirmPassword) {
      wx.showToast({ title: '两次密码不一致', icon: 'none' });
      return;
    }
    try {
      const res = await AuthAPI.changePassword({
        old_password: oldPassword,
        new_password: newPassword
      });
      if (res.code === 200) {
        wx.showToast({ title: '密码修改成功，请重新登录', icon: 'none' });
        setTimeout(() => {
          app.logout();
        }, 1500);
      }
    } catch (err) {}
  }
});
