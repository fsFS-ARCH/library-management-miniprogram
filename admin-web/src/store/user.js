import { defineStore } from 'pinia'
import { ref, computed } from 'vue'

export const useUserStore = defineStore('user', () => {
  const token = ref(localStorage.getItem('admin_token') || '')
  const userInfo = ref(JSON.parse(localStorage.getItem('admin_userInfo') || 'null'))

  const isLoggedIn = computed(() => !!token.value)
  const isAdmin = computed(() => userInfo.value?.role === 'admin')

  function loginSuccess(newToken, newUserInfo) {
    token.value = newToken
    userInfo.value = newUserInfo
    localStorage.setItem('admin_token', newToken)
    localStorage.setItem('admin_userInfo', JSON.stringify(newUserInfo))
  }

  function logout() {
    token.value = ''
    userInfo.value = null
    localStorage.removeItem('admin_token')
    localStorage.removeItem('admin_userInfo')
  }

  return { token, userInfo, isLoggedIn, isAdmin, loginSuccess, logout }
})
