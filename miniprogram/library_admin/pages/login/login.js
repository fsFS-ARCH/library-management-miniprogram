const { AuthAPI } = require('../../utils/api.js');
const app = getApp();
Page({
  data: { username: '', password: '' },
  onUsernameInput(e) { this.setData({ username: e.detail.value }); },
  onPasswordInput(e) { this.setData({ password: e.detail.value }); },
  async handleLogin() {
    const { username, password } = this.data;
    if (!username || !password) { wx.showToast({ title: '请输入账号和密码', icon: 'none' }); return; }
    try {
      const res = await AuthAPI.login(username, password);
      if (res.code === 200 && res.data.user.role === 'admin') {
        app.loginSuccess(res.data.token, res.data.user);
        wx.showToast({ title: '登录成功', icon: 'success' });
        setTimeout(() => { wx.switchTab({ url: '/pages/dashboard/dashboard' }); }, 1500);
      } else {
        wx.showToast({ title: '非管理员账号', icon: 'none' });
      }
    } catch (err) {}
  }
});
