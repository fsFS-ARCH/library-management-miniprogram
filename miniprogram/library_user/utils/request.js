const API_BASE_URL = 'http://localhost:8000/api';

let loadingCount = 0;
let isRefreshing = false;
let refreshSubscribers = [];

function onTokenRefreshed(newToken) {
  refreshSubscribers.forEach(cb => cb(newToken));
  refreshSubscribers = [];
}

function addRefreshSubscriber(callback) {
  refreshSubscribers.push(callback);
}

class Request {
  constructor() {
    this.baseURL = API_BASE_URL;
    this.timeout = 15000;
  }

  getToken() {
    return wx.getStorageSync('token') || '';
  }

  setToken(token) {
    wx.setStorageSync('token', token);
  }

  refreshToken() {
    if (isRefreshing) {
      return new Promise(resolve => {
        addRefreshSubscriber(newToken => {
          resolve(newToken);
        });
      });
    }

    isRefreshing = true;
    const oldToken = this.getToken();

    return new Promise((resolve, reject) => {
      wx.request({
        url: this.baseURL + '/auth/refresh_token/',
        method: 'POST',
        data: { token: oldToken },
        header: { 'Content-Type': 'application/json' },
        success: (res) => {
          if (res.data.code === 200 && res.data.data && res.data.data.token) {
            const newToken = res.data.data.token;
            this.setToken(newToken);
            onTokenRefreshed(newToken);
            resolve(newToken);
          } else {
            this.handleTokenExpired();
            reject(res.data);
          }
        },
        fail: () => {
          this.handleTokenExpired();
          reject(new Error('Token刷新请求失败'));
        },
        complete: () => {
          isRefreshing = false;
        }
      });
    });
  }

  handleTokenExpired() {
    wx.removeStorageSync('token');
    wx.removeStorageSync('userInfo');
    wx.showToast({ title: '登录已过期，请重新登录', icon: 'none' });
    setTimeout(() => {
      wx.reLaunch({ url: '/pages/login/login' });
    }, 1500);
  }

  _isTokenError(resData) {
    if (resData.code === 401) return true;
    if (resData.code === 403) {
      const tokenErrors = ['Token已过期', 'Token无效', '用户不存在', '用户已被禁用'];
      return tokenErrors.some(e => resData.errors === e);
    }
    return false;
  }

  request(options) {
    const {
      url,
      method = 'GET',
      data,
      header = {},
      showLoading = true,
      _isRetry = false
    } = options;

    const token = this.getToken();
    if (token) {
      header['Authorization'] = `Bearer ${token}`;
    }
    header['Content-Type'] = header['Content-Type'] || 'application/json';

    return new Promise((resolve, reject) => {
      if (showLoading) {
        if (loadingCount === 0) {
          wx.showLoading({
            title: '加载中...',
            mask: true
          });
        }
        loadingCount++;
      }

      wx.request({
        url: this.baseURL + url,
        method,
        data,
        header,
        timeout: this.timeout,
        success: (res) => {
          const resData = res.data;
          if (resData.code === 200) {
            resolve(resData);
          } else if (this._isTokenError(resData) && !_isRetry) {
            this.refreshToken().then(() => {
              const retryOptions = { ...options, _isRetry: true };
              this.request(retryOptions).then(resolve).catch(reject);
            }).catch(() => {
              this.handleTokenExpired();
              reject(resData);
            });
          } else if (this._isTokenError(resData)) {
            this.handleTokenExpired();
            reject(resData);
          } else {
            wx.showToast({
              title: resData.msg || '请求失败',
              icon: 'none'
            });
            reject(resData);
          }
        },
        fail: (err) => {
          let errorMsg = '网络请求失败';
          if (err.errMsg && err.errMsg.includes('timeout')) {
            errorMsg = '请求超时，请检查服务器是否运行';
          } else if (err.errMsg && err.errMsg.includes('connect')) {
            errorMsg = '无法连接到服务器';
          }
          wx.showToast({
            title: errorMsg,
            icon: 'none',
            duration: 2000
          });
          reject(err);
        },
        complete: () => {
          if (showLoading) {
            loadingCount--;
            if (loadingCount === 0) {
              wx.hideLoading();
            }
          }
        }
      });
    });
  }

  get(url, params) {
    let queryString = '';
    if (params) {
      queryString = '?' + Object.keys(params).map(key =>
        `${key}=${encodeURIComponent(params[key])}`
      ).join('&');
    }
    return this.request({
      url: url + queryString,
      method: 'GET'
    });
  }

  post(url, data) {
    return this.request({
      url,
      method: 'POST',
      data
    });
  }

  put(url, data) {
    return this.request({
      url,
      method: 'PUT',
      data
    });
  }

  delete(url) {
    return this.request({
      url,
      method: 'DELETE'
    });
  }
}

const request = new Request();

module.exports = {
  API_BASE_URL,
  request
};
