const { AuthAPI } = require('../../utils/api.js');
const app = getApp();

Page({
  data: {
    username: '',
    password: '',
    confirmPassword: '',
    realName: '',
    studentId: '',
    role: 'student',
    phone: ''
  },

  onLoad() {
    const userInfo = app.globalData.userInfo;
    if (userInfo && !userInfo.student_id) {
      this.setData({
        realName: userInfo.real_name || '',
        phone: userInfo.phone || ''
      });
    }
  },

  onUsernameInput(e) { this.setData({ username: e.detail.value }); },
  onPasswordInput(e) { this.setData({ password: e.detail.value }); },
  onConfirmPasswordInput(e) { this.setData({ confirmPassword: e.detail.value }); },
  onRealNameInput(e) { this.setData({ realName: e.detail.value }); },
  onStudentIdInput(e) { this.setData({ studentId: e.detail.value }); },
  onPhoneInput(e) { this.setData({ phone: e.detail.value }); },
  onRoleChange(e) { this.setData({ role: e.detail.value }); },

  async handleRegister() {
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
  }
});
