const { AuthAPI } = require('../../utils/api.js');
const app = getApp();

Page({
  data: {
    phone: '',
    password: '',
    rememberMe: false
  },

  onLoad() {
    const rememberMe = wx.getStorageSync('rememberMe') || false;
    if (rememberMe) {
      this.setData({
        phone: wx.getStorageSync('savedPhone') || '',
        rememberMe: true
      });
    }
  },

  onPhoneInput(e) {
    this.setData({ phone: e.detail.value });
  },

  onPasswordInput(e) {
    this.setData({ password: e.detail.value });
  },

  onRememberChange(e) {
    this.setData({ rememberMe: e.detail.value.length > 0 });
  },

  async handleLogin() {
    const { phone, password } = this.data;
    if (!phone || !password) {
      wx.showToast({ title: '请输入账号和密码', icon: 'none' });
      return;
    }

    try {
      const res = await AuthAPI.login(phone, password);
      if (res.code === 200) {
        if (this.data.rememberMe) {
          wx.setStorageSync('rememberMe', true);
          wx.setStorageSync('savedPhone', phone);
        } else {
          wx.removeStorageSync('rememberMe');
          wx.removeStorageSync('savedPhone');
        }
        app.loginSuccess(res.data.token, res.data.user);
        wx.showToast({ title: '登录成功', icon: 'success' });
        setTimeout(() => {
          wx.switchTab({ url: '/pages/index/index' });
        }, 1500);
      }
    } catch (err) {
      console.error('登录失败', err);
    }
  },

  handleWechatLogin() {
    wx.showLoading({ title: '正在登录...' });
    wx.login({
      success: async (res) => {
        if (res.code) {
          try {
            const result = await AuthAPI.wechatLogin(res.code);
            app.loginSuccess(result.data.token, result.data.user);
            wx.hideLoading();
            wx.showToast({ title: '登录成功', icon: 'success' });
            setTimeout(() => {
              wx.switchTab({ url: '/pages/index/index' });
            }, 1500);
          } catch (err) {
            wx.hideLoading();
            console.error('微信登录失败', err);
          }
        }
      },
      fail: () => {
        wx.hideLoading();
        wx.showToast({ title: '微信登录失败', icon: 'none' });
      }
    });
  },

  goToRegister() {
    wx.navigateTo({ url: '/pages/register/register' });
  },

  goToResetPassword() {
    wx.showToast({ title: '请联系管理员重置密码', icon: 'none' });
  }
});
