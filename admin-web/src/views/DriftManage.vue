<template>
  <div>
    <el-card>
      <template #header><span>漂流/捐赠管理</span></template>
      <el-tabs v-model="activeTab">
        <el-tab-pane label="捐赠审核" name="donation">
          <el-table :data="donations" stripe v-loading="loading">
            <el-table-column prop="id" label="ID" width="70" />
            <el-table-column label="捐赠人" width="100">
              <template #default="{ row }">{{ row.user_name || '-' }}</template>
            </el-table-column>
            <el-table-column prop="title" label="书名" min-width="140" />
            <el-table-column prop="author" label="作者" width="120" />
            <el-table-column prop="isbn" label="ISBN" width="140" />
            <el-table-column prop="quantity" label="数量" width="70" />
            <el-table-column label="状态" width="90">
              <template #default="{ row }">
                <el-tag :type="donationStatusType(row.status)" size="small">{{ donationStatusLabel(row.status) }}</el-tag>
              </template>
            </el-table-column>
            <el-table-column label="操作" width="160" fixed="right">
              <template #default="{ row }">
                <template v-if="row.status === 'pending'">
                  <el-button type="success" link size="small" @click="handleApprove(row.id)">通过</el-button>
                  <el-button type="danger" link size="small" @click="handleReject(row.id)">拒绝</el-button>
                </template>
              </template>
            </el-table-column>
          </el-table>
        </el-tab-pane>
      </el-tabs>
    </el-card>
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import { DriftAPI } from '../utils/api'
import { ElMessage, ElMessageBox } from 'element-plus'

const activeTab = ref('donation')
const donations = ref([])
const loading = ref(false)

function donationStatusLabel(s) {
  return { pending: '待审核', approved: '已通过', rejected: '已拒绝', received: '已入库' }[s] || s
}
function donationStatusType(s) {
  return { pending: 'warning', approved: 'success', rejected: 'danger', received: '' }[s] || ''
}

async function loadData() {
  loading.value = true
  try {
    const res = await DriftAPI.getPending()
    donations.value = res.data || []
  } catch {} finally {
    loading.value = false
  }
}

async function handleApprove(id) {
  try {
    await DriftAPI.approve(id)
    ElMessage.success('审核通过')
    loadData()
  } catch {}
}

async function handleReject(id) {
  try {
    const { value } = await ElMessageBox.prompt('请输入拒绝原因（可选）', '拒绝捐赠')
    await DriftAPI.reject(id, value || '')
    ElMessage.success('已拒绝')
    loadData()
  } catch {}
}

onMounted(loadData)
</script>
