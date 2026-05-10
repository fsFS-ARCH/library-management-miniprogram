App({
  globalData: { userInfo: null, token: null, isLogin: false },
  onLaunch() {
    const token = wx.getStorageSync('admin_token');
    const userInfo = wx.getStorageSync('admin_userInfo');
    if (token && userInfo) {
      this.globalData.token = token;
      this.globalData.userInfo = userInfo;
      this.globalData.isLogin = true;
    }
  },
  checkLogin() {
    if (!this.globalData.token) {
      wx.redirectTo({ url: '/pages/login/login' });
      return false;
    }
    return true;
  },
  loginSuccess(token, userInfo) {
    this.globalData.token = token;
    this.globalData.userInfo = userInfo;
    this.globalData.isLogin = true;
    wx.setStorageSync('admin_token', token);
    wx.setStorageSync('admin_userInfo', userInfo);
  },
  logout() {
    this.globalData.token = null;
    this.globalData.userInfo = null;
    this.globalData.isLogin = false;
    wx.removeStorageSync('admin_token');
    wx.removeStorageSync('admin_userInfo');
    wx.redirectTo({ url: '/pages/login/login' });
  }
});
