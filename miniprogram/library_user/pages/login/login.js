const { AuthAPI } = require('../../utils/api.js');
const app = getApp();

Page({
  data: {
    loginType: 'student_id',
    username: '',
    password: '',
    phone: '',
    smsCode: '',
    smsCountdown: 0,
    rememberMe: false,
    agreementChecked: false
  },

  onLoad() {
    const rememberMe = wx.getStorageSync('rememberMe') || false;
    if (rememberMe) {
      this.setData({
        username: wx.getStorageSync('savedUsername') || '',
        rememberMe: true
      });
    }
  },

  onTypeChange(e) {
    this.setData({ loginType: e.currentTarget.dataset.type });
  },

  onUsernameInput(e) { this.setData({ username: e.detail.value }); },
  onPasswordInput(e) { this.setData({ password: e.detail.value }); },
  onPhoneInput(e) { this.setData({ phone: e.detail.value }); },
  onSmsCodeInput(e) { this.setData({ smsCode: e.detail.value }); },
  onRememberChange(e) { this.setData({ rememberMe: e.detail.value.length > 0 }); },
  onAgreementChange(e) { this.setData({ agreementChecked: e.detail.value.length > 0 }); },

  async handleSendSms() {
    const { phone, smsCountdown } = this.data;
    if (smsCountdown > 0) return;
    if (!phone || phone.length !== 11) {
      wx.showToast({ title: '请输入正确的手机号', icon: 'none' });
      return;
    }
    try {
      const res = await AuthAPI.sendSMS(phone);
      if (res.code === 200) {
        if (res.data && res.data.code_preview) {
          this.setData({ smsCode: res.data.code_preview });
          wx.showToast({ title: '验证码: ' + res.data.code_preview, icon: 'none', duration: 3000 });
        } else {
          wx.showToast({ title: '验证码已发送', icon: 'success' });
        }
        this.startCountdown();
      }
    } catch (err) {}
  },

  startCountdown() {
    this.setData({ smsCountdown: 60 });
    this._timer = setInterval(() => {
      if (this.data.smsCountdown <= 1) {
        clearInterval(this._timer);
        this.setData({ smsCountdown: 0 });
      } else {
        this.setData({ smsCountdown: this.data.smsCountdown - 1 });
      }
    }, 1000);
  },

  onUnload() {
    if (this._timer) clearInterval(this._timer);
  },

  async handleStudentLogin() {
    if (!this.data.agreementChecked) {
      wx.showToast({ title: '请先同意隐私政策和用户协议', icon: 'none' });
      return;
    }
    const { username, password, rememberMe } = this.data;
    if (!username || !password) {
      wx.showToast({ title: '请输入学号/工号和密码', icon: 'none' });
      return;
    }
    try {
      const res = await AuthAPI.login(username, password);
      if (res.code === 200) {
        this._onLoginSuccess(res.data, rememberMe);
      }
    } catch (err) {}
  },

  async handleSmsLogin() {
    if (!this.data.agreementChecked) {
      wx.showToast({ title: '请先同意隐私政策和用户协议', icon: 'none' });
      return;
    }
    const { phone, smsCode } = this.data;
    if (!phone || phone.length !== 11) {
      wx.showToast({ title: '请输入正确的手机号', icon: 'none' });
      return;
    }
    if (!smsCode || smsCode.length < 4) {
      wx.showToast({ title: '请输入验证码', icon: 'none' });
      return;
    }
    try {
      const res = await AuthAPI.smsLogin(phone, smsCode);
      if (res.code === 200) {
        this._onLoginSuccess(res.data, false);
        if (res.data.is_new_user) {
          setTimeout(() => {
            wx.navigateTo({ url: '/pages/register/register?mode=complete' });
          }, 1500);
        }
      }
    } catch (err) {}
  },

  handleWechatLogin() {
    wx.login({
      success: async (res) => {
        if (res.code) {
          if (!this.data.agreementChecked) {
            wx.showToast({ title: '请先同意隐私政策和用户协议', icon: 'none' });
            return;
          }
          try {
            const result = await AuthAPI.wechatLogin(res.code);
            this._onLoginSuccess(result.data, false);
            if (result.data.is_new_user) {
              setTimeout(() => {
                wx.navigateTo({ url: '/pages/register/register?mode=complete' });
              }, 1500);
            }
          } catch (err) {
            console.error('微信登录失败', err);
          }
        }
      },
      fail: () => {
        wx.showToast({ title: '微信登录失败', icon: 'none' });
      }
    });
  },

  _onLoginSuccess(data, rememberMe) {
    const { token, user } = data;
    if (rememberMe) {
      wx.setStorageSync('rememberMe', true);
      wx.setStorageSync('savedUsername', this.data.username);
    } else {
      wx.removeStorageSync('rememberMe');
      wx.removeStorageSync('savedUsername');
    }
    app.loginSuccess(token, user);
    wx.showToast({ title: '登录成功', icon: 'success' });
    setTimeout(() => {
      wx.switchTab({ url: '/pages/index/index' });
    }, 1500);
  },

  goToRegister() {
    wx.navigateTo({ url: '/pages/register/register' });
  },

  goToResetPassword() {
    wx.showToast({ title: '请联系管理员重置密码', icon: 'none' });
  },
  goToPrivacy() { wx.navigateTo({ url: '/pages/privacy/privacy' }); },
  goToAgreement() { wx.navigateTo({ url: '/pages/agreement/agreement' }); }
});
