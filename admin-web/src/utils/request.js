import axios from 'axios'
import { ElMessage } from 'element-plus'
import router from '../router'

const request = axios.create({
  baseURL: '/api',
  timeout: 15000,
})

let isRefreshing = false
let refreshSubscribers = []

function onTokenRefreshed(newToken) {
  refreshSubscribers.forEach((cb) => cb(newToken))
  refreshSubscribers = []
}

function addRefreshSubscriber(callback) {
  refreshSubscribers.push(callback)
}

request.interceptors.request.use((config) => {
  const token = localStorage.getItem('admin_token')
  if (token) {
    config.headers.Authorization = `Bearer ${token}`
  }
  return config
})

request.interceptors.response.use(
  (response) => {
    const res = response.data
    if (res.code === 200) {
      return res
    }
    if (res.code === 401 || (res.code === 403 && res.errors === 'Token已过期')) {
      const originalRequest = response.config
      if (!originalRequest._isRetry) {
        if (isRefreshing) {
          return new Promise((resolve) => {
            addRefreshSubscriber((newToken) => {
              originalRequest.headers.Authorization = `Bearer ${newToken}`
              originalRequest._isRetry = true
              resolve(request(originalRequest))
            })
          })
        }
        isRefreshing = true
        return refreshToken()
          .then((newToken) => {
            onTokenRefreshed(newToken)
            originalRequest.headers.Authorization = `Bearer ${newToken}`
            originalRequest._isRetry = true
            return request(originalRequest)
          })
          .catch(() => {
            handleTokenExpired()
            return Promise.reject(res)
          })
          .finally(() => {
            isRefreshing = false
          })
      }
      handleTokenExpired()
      return Promise.reject(res)
    }
    ElMessage.error(res.msg || '请求失败')
    return Promise.reject(res)
  },
  (error) => {
    if (error.code === 'ECONNABORTED') {
      ElMessage.error('请求超时，请检查服务器是否运行')
    } else if (!error.response) {
      ElMessage.error('无法连接到服务器')
    } else {
      ElMessage.error(error.response.data?.msg || '服务器错误')
    }
    return Promise.reject(error)
  }
)

function refreshToken() {
  const oldToken = localStorage.getItem('admin_token')
  return axios
    .post('/api/auth/refresh_token/', { token: oldToken })
    .then((res) => {
      if (res.data.code === 200 && res.data.data?.token) {
        const newToken = res.data.data.token
        localStorage.setItem('admin_token', newToken)
        return newToken
      }
      return Promise.reject()
    })
}

function handleTokenExpired() {
  localStorage.removeItem('admin_token')
  localStorage.removeItem('admin_userInfo')
  ElMessage.warning('登录已过期，请重新登录')
  router.push('/login')
}

export default request
