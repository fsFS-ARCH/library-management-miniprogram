const API_BASE_URL = 'http://localhost:8000/api';

class Request {
  constructor() {
    this.baseURL = API_BASE_URL;
    this.timeout = 15000;
  }

  getToken() {
    return wx.getStorageSync('token') || '';
  }

  request(options) {
    const {
      url,
      method = 'GET',
      data,
      header = {},
      showLoading = true
    } = options;

    const token = this.getToken();
    if (token) {
      header['Authorization'] = `Bearer ${token}`;
    }
    header['Content-Type'] = header['Content-Type'] || 'application/json';

    return new Promise((resolve, reject) => {
      if (showLoading) {
        wx.showLoading({
          title: '加载中...',
          mask: true
        });
      }

      wx.request({
        url: this.baseURL + url,
        method,
        data,
        header,
        timeout: this.timeout,
        success: (res) => {
          if (showLoading) {
            wx.hideLoading();
          }
          if (res.data.code === 200 || res.statusCode === 200) {
            resolve(res.data);
          } else if (res.data.code === 401) {
            wx.removeStorageSync('token');
            wx.removeStorageSync('userInfo');
            wx.reLaunch({ url: '/pages/login/login' });
            reject(res.data);
          } else {
            wx.showToast({
              title: res.data.msg || '请求失败',
              icon: 'none'
            });
            reject(res.data);
          }
        },
        fail: (err) => {
          if (showLoading) {
            wx.hideLoading();
          }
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
            try {
              wx.hideLoading();
            } catch (e) {}
          }
        }
      });
    });
  }

  get(url, params) {
    let queryString = '';
    if (params) {
      queryString = '?' + Object.keys(params).map(key => `${key}=${params[key]}`).join('&');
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
