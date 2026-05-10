const API_BASE_URL = 'http://localhost:8000/api';

class Request {
  constructor() { this.baseURL = API_BASE_URL; }
  getToken() { return wx.getStorageSync('admin_token') || ''; }
  request(options) {
    const { url, method = 'GET', data, header = {} } = options;
    const token = this.getToken();
    if (token) header['Authorization'] = `Bearer ${token}`;
    header['Content-Type'] = header['Content-Type'] || 'application/json';
    return new Promise((resolve, reject) => {
      wx.showLoading({ title: '加载中...', mask: true });
      wx.request({
        url: this.baseURL + url, method, data, header,
        success: (res) => {
          wx.hideLoading();
          if (res.data.code === 200 || res.statusCode === 200) resolve(res.data);
          else if (res.data.code === 401) { wx.removeStorageSync('admin_token'); wx.redirectTo({ url: '/pages/login/login' }); reject(res.data); }
          else { wx.showToast({ title: res.data.msg || '请求失败', icon: 'none' }); reject(res.data); }
        },
        fail: (err) => { wx.hideLoading(); wx.showToast({ title: '网络请求失败', icon: 'none' }); reject(err); }
      });
    });
  }
  get(url, params) {
    let qs = params ? '?' + Object.keys(params).map(k => `${k}=${params[k]}`).join('&') : '';
    return this.request({ url: url + qs, method: 'GET' });
  }
  post(url, data) { return this.request({ url, method: 'POST', data }); }
  put(url, data) { return this.request({ url, method: 'PUT', data }); }
  delete(url) { return this.request({ url, method: 'DELETE' }); }
}

const request = new Request();
module.exports = { API_BASE_URL, request };
