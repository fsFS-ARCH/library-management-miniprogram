<template>
  <div>
    <el-card>
      <template #header>
        <div class="card-header">
          <span>用户管理</span>
          <el-select v-model="roleFilter" placeholder="筛选角色" clearable style="width: 140px" @change="loadUsers">
            <el-option label="学生" value="student" />
            <el-option label="教师" value="teacher" />
            <el-option label="管理员" value="admin" />
          </el-select>
        </div>
      </template>
      <el-table :data="users" stripe v-loading="loading">
        <el-table-column prop="id" label="ID" width="70" />
        <el-table-column prop="username" label="用户名" width="120" />
        <el-table-column prop="real_name" label="姓名" width="100" />
        <el-table-column prop="student_id" label="学号/工号" width="120" />
        <el-table-column prop="phone" label="手机号" width="130" />
        <el-table-column prop="department" label="院系/部门" min-width="120" show-overflow-tooltip />
        <el-table-column label="角色" width="100">
          <template #default="{ row }">
            <el-tag :type="roleTagType(row.role)" size="small">{{ roleLabel(row.role) }}</el-tag>
          </template>
        </el-table-column>
        <el-table-column label="状态" width="80">
          <template #default="{ row }">
            <el-tag :type="row.status === 1 ? 'success' : 'danger'" size="small">
              {{ row.status === 1 ? '正常' : '禁用' }}
            </el-tag>
          </template>
        </el-table-column>
        <el-table-column label="操作" width="200" fixed="right">
          <template #default="{ row }">
            <el-button
              :type="row.status === 1 ? 'danger' : 'success'"
              link
              size="small"
              @click="toggleStatus(row)"
            >
              {{ row.status === 1 ? '禁用' : '启用' }}
            </el-button>
            <el-dropdown trigger="click" @command="(cmd) => handleChangeRole(row, cmd)">
              <el-button type="primary" link size="small">
                修改角色 <el-icon><ArrowDown /></el-icon>
              </el-button>
              <template #dropdown>
                <el-dropdown-menu>
                  <el-dropdown-item command="student">学生</el-dropdown-item>
                  <el-dropdown-item command="teacher">教师</el-dropdown-item>
                  <el-dropdown-item command="admin">管理员</el-dropdown-item>
                </el-dropdown-menu>
              </template>
            </el-dropdown>
          </template>
        </el-table-column>
      </el-table>
    </el-card>
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import { UserAPI } from '../utils/api'
import { ElMessage, ElMessageBox } from 'element-plus'

const users = ref([])
const loading = ref(false)
const roleFilter = ref('')

function roleLabel(role) {
  return { student: '学生', teacher: '教师', admin: '管理员' }[role] || role
}
function roleTagType(role) {
  return { student: '', teacher: 'warning', admin: 'danger' }[role] || ''
}

async function loadUsers() {
  loading.value = true
  try {
    const params = {}
    if (roleFilter.value) params.role = roleFilter.value
    const res = await UserAPI.getList(params)
    users.value = res.data || []
  } catch {} finally {
    loading.value = false
  }
}

async function toggleStatus(user) {
  const newStatus = user.status === 1 ? 0 : 1
  const action = newStatus === 1 ? '启用' : '禁用'
  try {
    await ElMessageBox.confirm(`确定${action}用户「${user.real_name}」？`, '提示', { type: 'warning' })
    await UserAPI.updateStatus(user.id, newStatus)
    ElMessage.success(`${action}成功`)
    loadUsers()
  } catch {}
}

async function handleChangeRole(user, role) {
  try {
    await ElMessageBox.confirm(`确定将「${user.real_name}」的角色修改为${roleLabel(role)}？`, '修改角色', { type: 'warning' })
    await UserAPI.updateRole(user.id, role)
    ElMessage.success('修改成功')
    loadUsers()
  } catch {}
}

onMounted(loadUsers)
</script>

<style scoped>
.card-header {
  display: flex;
  align-items: center;
  justify-content: space-between;
}
</style>
