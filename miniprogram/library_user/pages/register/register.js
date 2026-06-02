const { AuthAPI, UserAPI } = require('../../utils/api.js');
const app = getApp();

Page({
  data: {
    mode: 'register',
    username: '',
    password: '',
    confirmPassword: '',
    realName: '',
    studentId: '',
    role: 'student',
    phone: '',
    agreementChecked: false
  },

  onLoad(options) {
    if (options.mode === 'complete') {
      const userInfo = app.globalData.userInfo || {};
      this.setData({
        mode: 'complete',
        realName: userInfo.real_name || '',
        phone: userInfo.phone || ''
      });
      wx.setNavigationBarTitle({ title: '完善资料' });
    }
  },

  onUsernameInput(e) { this.setData({ username: e.detail.value }); },
  onPasswordInput(e) { this.setData({ password: e.detail.value }); },
  onConfirmPasswordInput(e) { this.setData({ confirmPassword: e.detail.value }); },
  onRealNameInput(e) { this.setData({ realName: e.detail.value }); },
  onStudentIdInput(e) { this.setData({ studentId: e.detail.value }); },
  onPhoneInput(e) { this.setData({ phone: e.detail.value }); },
  onRoleChange(e) { this.setData({ role: e.detail.value }); },
  onAgreementChange(e) { this.setData({ agreementChecked: e.detail.value.length > 0 }); },
  goToPrivacy() { wx.navigateTo({ url: '/pages/privacy/privacy' }); },
  goToAgreement() { wx.navigateTo({ url: '/pages/agreement/agreement' }); },

  async handleRegister() {
    if (!this.data.agreementChecked) {
      wx.showToast({ title: '请先同意隐私政策和用户协议', icon: 'none' });
      return;
    }

    const { username, password, confirmPassword, realName, studentId, role, phone } = this.data;

    if (!username || !password || !realName) {
      wx.showToast({ title: '请填写必填项', icon: 'none' });
      return;
    }

    if (password !== confirmPassword) {
      wx.showToast({ title: '两次密码输入不一致', icon: 'none' });
      return;
    }

    if (password.length < 6) {
      wx.showToast({ title: '密码至少6位', icon: 'none' });
      return;
    }

    try {
      const res = await AuthAPI.register({
        username, password, real_name: realName,
        student_id: studentId, role, phone
      });

      if (res.code === 200) {
        app.loginSuccess(res.data.token, res.data.user);
        wx.showToast({ title: '注册成功', icon: 'success' });
        setTimeout(() => {
          wx.switchTab({ url: '/pages/index/index' });
        }, 1500);
      }
    } catch (err) {
      console.error('注册失败', err);
    }
  },

  async handleComplete() {
    if (!this.data.agreementChecked) {
      wx.showToast({ title: '请先同意隐私政策和用户协议', icon: 'none' });
      return;
    }

    const { realName, studentId, phone } = this.data;

    if (!realName) {
      wx.showToast({ title: '请填写真实姓名', icon: 'none' });
      return;
    }

    try {
      const res = await UserAPI.updateProfile({
        real_name: realName,
        student_id: studentId,
        phone: phone
      });
      if (res.code === 200) {
        const updatedUser = { ...app.globalData.userInfo, ...res.data };
        app.globalData.userInfo = updatedUser;
        wx.setStorageSync('userInfo', updatedUser);
        wx.showToast({ title: '资料完善成功', icon: 'success' });
        setTimeout(() => {
          wx.switchTab({ url: '/pages/index/index' });
        }, 1500);
      }
    } catch (err) {
      console.error('完善资料失败', err);
    }
  }
});
